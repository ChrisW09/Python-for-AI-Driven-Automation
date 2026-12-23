"""Request-shape tests for ``OllamaLLM`` — offline, against a fake ``ollama`` module.

Run from the repo root:  python -m pytest tests/
"""
import inspect
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # repo-root llm_providers.py

from llm_providers import OllamaLLM  # noqa: E402

MESSAGES = [{"role": "user", "content": "Hi"}]


@pytest.fixture
def fake_ollama(monkeypatch):
    state = SimpleNamespace(calls=[], text="hello", tokens_out=2)

    class FakeClient:
        def __init__(self, host=None):
            pass

        def chat(self, **kwargs):
            state.calls.append(kwargs)
            return {"message": {"content": state.text},
                    "prompt_eval_count": 7, "eval_count": state.tokens_out}

    monkeypatch.setitem(sys.modules, "ollama", SimpleNamespace(Client=FakeClient))
    return state


def test_defaults_keep_the_shared_contract(fake_ollama):
    r = OllamaLLM().chat(MESSAGES, top_p=0.9)
    assert fake_ollama.calls[-1] == {
        "model": "llama3.2:3b", "messages": MESSAGES,
        "options": {"temperature": 0.0, "num_predict": 512, "top_p": 0.9}}
    assert r["text"] == "hello" and (r["tokens_in"], r["tokens_out"]) == (7, 2)
    assert set(r) == {"text", "model", "tokens_in", "tokens_out", "latency_s"}


def test_think_is_a_request_field_not_a_model_option(fake_ollama):
    OllamaLLM(model="qwen3.5:4b").chat(MESSAGES, think=False)
    sent = fake_ollama.calls[-1]
    assert sent["think"] is False and "think" not in sent["options"]


def test_empty_reply_at_the_token_limit_warns(fake_ollama):
    fake_ollama.text, fake_ollama.tokens_out = "", 64
    with pytest.warns(UserWarning, match="Raise max_tokens"):
        OllamaLLM(model="qwen3.5:4b").chat(MESSAGES, max_tokens=64)


def test_installed_client_accepts_think():
    ollama = pytest.importorskip("ollama")
    assert "think" in inspect.signature(ollama.Client.chat).parameters
