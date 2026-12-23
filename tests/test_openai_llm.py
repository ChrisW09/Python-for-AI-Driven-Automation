"""Request-shape tests for ``OpenAILLM`` — offline, against a fake ``openai`` module.

Run from the repo root:  python -m pytest tests/
"""
import inspect
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # repo-root llm_providers.py

from llm_providers import OpenAILLM  # noqa: E402

MESSAGES = [{"role": "system", "content": "Be brief."},
            {"role": "user", "content": "Hi"}]


class _FakeCompletions:
    def __init__(self):
        self.calls = []
        self.reply, self.completion_tokens = "hello", 2

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(
            model=kwargs["model"] + "-2026-01-01",
            choices=[SimpleNamespace(message=SimpleNamespace(content=self.reply))],
            usage=SimpleNamespace(prompt_tokens=7, completion_tokens=self.completion_tokens),
        )


@pytest.fixture
def fake_openai(monkeypatch):
    completions = _FakeCompletions()

    class FakeOpenAI:
        def __init__(self, api_key=None):
            self.chat = SimpleNamespace(completions=completions)

    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=FakeOpenAI))
    return completions


def test_sends_max_completion_tokens_not_deprecated_max_tokens(fake_openai):
    OpenAILLM().chat(MESSAGES, max_tokens=64)
    sent = fake_openai.calls[-1]
    assert sent["max_completion_tokens"] == 64
    assert "max_tokens" not in sent  # rejected by o-series / GPT-5 reasoning models


def test_defaults_keep_the_shared_contract(fake_openai):
    r = OpenAILLM().chat(MESSAGES)
    assert fake_openai.calls[-1] == {
        "model": "gpt-6-luna", "messages": MESSAGES, "max_completion_tokens": 512,
        "reasoning_effort": "none", "temperature": 0.0}
    assert r["text"] == "hello" and r["model"] == "gpt-6-luna-2026-01-01"
    assert (r["tokens_in"], r["tokens_out"]) == (7, 2)
    assert set(r) == {"text", "model", "tokens_in", "tokens_out", "latency_s"}


def test_none_omits_temperature_and_limit(fake_openai):
    OpenAILLM().chat(MESSAGES, temperature=None, max_tokens=None)
    sent = fake_openai.calls[-1]
    assert "temperature" not in sent and "max_completion_tokens" not in sent


@pytest.mark.parametrize("model", ["gpt-5.5", "gpt-6.1-terra", "gpt-6.2-sol", "gpt-7-new"])
def test_models_that_always_reason_get_no_temperature(fake_openai, model):
    OpenAILLM(model=model).chat(MESSAGES, temperature=0.0)
    sent = fake_openai.calls[-1]  # they answer a temperature or effort "none" with a 400
    assert "temperature" not in sent and "reasoning_effort" not in sent


def test_choosing_an_effort_drops_the_temperature(fake_openai):
    OpenAILLM().chat(MESSAGES, temperature=0.0, reasoning_effort="low")
    sent = fake_openai.calls[-1]
    assert sent["reasoning_effort"] == "low" and "temperature" not in sent


def test_models_without_reasoning_keep_the_temperature(fake_openai):
    OpenAILLM(model="gpt-4.1-mini").chat(MESSAGES, temperature=0.3)
    sent = fake_openai.calls[-1]
    assert sent["temperature"] == 0.3 and "reasoning_effort" not in sent


def test_empty_reply_at_the_token_limit_warns(fake_openai, recwarn):
    OpenAILLM(model="gpt-6.2-sol").chat(MESSAGES, max_tokens=64)
    assert not recwarn.list  # a normal reply stays quiet
    fake_openai.reply, fake_openai.completion_tokens = None, 64
    with pytest.warns(UserWarning, match="Raise max_tokens"):
        r = OpenAILLM(model="gpt-6.2-sol").chat(MESSAGES, max_tokens=64)
    assert r["text"] == ""


def test_provider_kwargs_pass_through_and_win(fake_openai):
    OpenAILLM().chat(MESSAGES, reasoning_effort="low", max_completion_tokens=99)
    sent = fake_openai.calls[-1]
    assert sent["reasoning_effort"] == "low" and sent["max_completion_tokens"] == 99


def test_installed_sdk_accepts_what_the_wrapper_sends():
    openai = pytest.importorskip("openai")
    from openai.resources.chat.completions import Completions

    params = inspect.signature(Completions.create).parameters
    assert {"max_completion_tokens", "reasoning_effort"} <= set(params), (
        f"openai {openai.__version__} is too old; the shim needs openai>=2.0")
