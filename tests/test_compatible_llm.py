"""Tests for ``OpenAICompatibleLLM`` and the model list — offline, against a fake ``openai`` module.

Run from the repo root:  python -m pytest tests/
"""
import inspect
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # repo-root llm_providers.py

import llm_providers as lp  # noqa: E402
from llm_providers import OpenAICompatibleLLM, get_llm, show_models  # noqa: E402

MESSAGES = [{"role": "user", "content": "Hi"}]
ENV = ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL", "OPENAI_API_KEY",
       "MISTRAL_API_KEY", "OPENROUTER_API_KEY")


@pytest.fixture
def fake_openai(monkeypatch):
    state = SimpleNamespace(calls=[], client=None, text="hello", usage=(7, 2))

    class FakeOpenAI:
        def __init__(self, **kwargs):
            state.client = kwargs
            self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

        def _create(self, **kwargs):
            state.calls.append(kwargs)
            usage = state.usage and SimpleNamespace(
                prompt_tokens=state.usage[0], completion_tokens=state.usage[1])
            message = SimpleNamespace(content=state.text)
            return SimpleNamespace(choices=[SimpleNamespace(message=message)],
                                   model=kwargs["model"], usage=usage)

    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=FakeOpenAI))
    for name in ENV:
        monkeypatch.delenv(name, raising=False)
    return state


def test_request_and_result_keep_the_shared_contract(fake_openai, monkeypatch):
    monkeypatch.setenv("MISTRAL_API_KEY", "m-key")
    r = get_llm("mistral").chat(MESSAGES, top_p=0.9)
    assert fake_openai.client == {"base_url": "https://api.mistral.ai/v1", "api_key": "m-key"}
    assert fake_openai.calls[-1] == {
        "model": "mistral-small-latest", "messages": MESSAGES,
        "temperature": 0.0, "max_tokens": 512, "top_p": 0.9}
    assert r["text"] == "hello" and (r["tokens_in"], r["tokens_out"]) == (7, 2)
    assert set(r) == {"text", "model", "tokens_in", "tokens_out", "latency_s"}


def test_none_leaves_temperature_and_limit_out(fake_openai):
    OpenAICompatibleLLM(model="m", base_url="http://localhost:8000/v1").chat(
        MESSAGES, temperature=None, max_tokens=None)
    assert fake_openai.calls[-1] == {"model": "m", "messages": MESSAGES}


def test_course_variables_are_read_without_arguments(fake_openai, monkeypatch):
    monkeypatch.setenv("LLM_BASE_URL", "https://llm.example.edu/v1")
    monkeypatch.setenv("LLM_API_KEY", "course-key")
    monkeypatch.setenv("LLM_MODEL", "course-model")
    llm = get_llm("compatible")
    assert llm.model == "course-model"
    assert fake_openai.client == {"base_url": "https://llm.example.edu/v1", "api_key": "course-key"}


def test_keys_are_never_sent_to_another_address(fake_openai, monkeypatch):
    for name in ("OPENAI_API_KEY", "LLM_API_KEY", "MISTRAL_API_KEY"):
        monkeypatch.setenv(name, "secret")
    OpenAICompatibleLLM(model="m", base_url="http://localhost:8000/v1")
    assert fake_openai.client["api_key"] == "not-needed"
    get_llm("lmstudio", model="m")
    assert fake_openai.client["api_key"] == "not-needed"
    with pytest.raises(RuntimeError, match="OPENROUTER_API_KEY"):
        get_llm("openrouter")
    with pytest.raises(ValueError, match="not both"):
        get_llm("mistral", base_url="http://localhost:8000/v1")


def test_missing_settings_give_clear_errors(fake_openai):
    with pytest.raises(ValueError, match="LLM_BASE_URL"):
        OpenAICompatibleLLM()
    with pytest.raises(ValueError, match="Pass model="):
        get_llm("lmstudio")
    with pytest.raises(ValueError, match="unknown service"):
        OpenAICompatibleLLM(service="nope")


def test_missing_usage_and_empty_reply(fake_openai):
    llm = OpenAICompatibleLLM(model="m", base_url="http://localhost:8000/v1")
    fake_openai.usage = None
    assert llm.chat(MESSAGES)["tokens_out"] == 0
    fake_openai.text, fake_openai.usage = "", (7, 64)
    with pytest.warns(UserWarning, match="Raise max_tokens"):
        llm.chat(MESSAGES, max_tokens=64)


def test_thinking_parts_are_not_part_of_the_answer(fake_openai):
    # Mistral sends a list of parts instead of a string when the model thinks first.
    fake_openai.text = [{"type": "thinking", "thinking": [{"type": "text", "text": "hmm"}]},
                        {"type": "text", "text": "42"}]
    llm = OpenAICompatibleLLM(model="m", base_url="http://localhost:8000/v1")
    assert llm.chat(MESSAGES)["text"] == "42"


def test_model_list_starts_with_the_real_defaults(capsys):
    for name, options in lp.MODEL_OPTIONS.items():
        cls = lp.PROVIDERS[name]
        if name in lp.COMPATIBLE_SERVICES:
            default = lp.COMPATIBLE_SERVICES[name][2]
        else:
            default = inspect.signature(cls.__init__).parameters["model"].default
        assert default is None or next(iter(options)) == default, name
    show_models()
    out = capsys.readouterr().out
    assert all(m in out for options in lp.MODEL_OPTIONS.values() for m in options)
    with pytest.raises(ValueError, match="no model list"):
        show_models("nope")
