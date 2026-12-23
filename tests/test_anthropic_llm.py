"""Request-shape tests for ``AnthropicLLM`` — offline, against a fake ``anthropic`` module.

Run from the repo root:  python -m pytest tests/
"""
import inspect
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # repo-root llm_providers.py

from llm_providers import AnthropicLLM  # noqa: E402

MESSAGES = [{"role": "system", "content": "Be brief."},
            {"role": "user", "content": "Hi"}]


def _text(s):
    return SimpleNamespace(type="text", text=s)


# Like the SDK's ThinkingBlock: it has no ``text`` attribute.
THINKING = SimpleNamespace(type="thinking", thinking="", signature="sig")


class _FakeMessages:
    def __init__(self):
        self.calls = []
        self.content, self.output_tokens = [_text("hello")], 2

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(
            model=kwargs["model"] + "-20260101",
            content=self.content,
            usage=SimpleNamespace(input_tokens=7, output_tokens=self.output_tokens),
        )


class _FakeOldMessages(_FakeMessages):
    """anthropic<1.0, where ``messages.create()`` still has ``temperature``."""

    def create(self, *, temperature=None, **kwargs):
        if temperature is not None:
            kwargs["temperature"] = temperature
        return super().create(**kwargs)


def _install(monkeypatch, messages):
    class FakeAnthropic:
        def __init__(self, api_key=None):
            self.messages = messages

    monkeypatch.setitem(sys.modules, "anthropic", SimpleNamespace(Anthropic=FakeAnthropic))
    return messages


@pytest.fixture
def fake_anthropic(monkeypatch):
    return _install(monkeypatch, _FakeMessages())


@pytest.fixture
def fake_old_anthropic(monkeypatch):
    return _install(monkeypatch, _FakeOldMessages())


def test_temperature_is_not_sent_to_current_sdks(fake_anthropic):
    AnthropicLLM().chat(MESSAGES, temperature=0.0)
    assert "temperature" not in fake_anthropic.calls[-1]  # TypeError in anthropic>=1.0


def test_older_sdks_still_get_temperature_for_older_models(fake_old_anthropic):
    AnthropicLLM(model="claude-haiku-4-5").chat(MESSAGES)
    assert fake_old_anthropic.calls[-1]["temperature"] == 0.0
    AnthropicLLM(model="claude-haiku-4-5").chat(MESSAGES, temperature=None)
    assert "temperature" not in fake_old_anthropic.calls[-1]
    AnthropicLLM(model="claude-sonnet-5-6").chat(MESSAGES)  # rejects any temperature
    assert "temperature" not in fake_old_anthropic.calls[-1]


def test_reply_is_read_from_the_text_blocks(fake_anthropic):
    fake_anthropic.content = [THINKING, _text("hel"), _text("lo")]
    assert AnthropicLLM(model="claude-sonnet-5-6").chat(MESSAGES)["text"] == "hello"


def test_empty_reply_at_the_token_limit_warns(fake_anthropic):
    fake_anthropic.content, fake_anthropic.output_tokens = [THINKING], 64
    with pytest.warns(UserWarning, match="Raise max_tokens"):
        r = AnthropicLLM(model="claude-sonnet-5-6").chat(MESSAGES, max_tokens=64)
    assert r["text"] == ""


def test_thinking_is_off_only_for_the_default_model_and_can_be_turned_on(fake_anthropic):
    AnthropicLLM().chat(MESSAGES)
    assert fake_anthropic.calls[-1]["thinking"] == {"type": "disabled"}
    AnthropicLLM().chat(MESSAGES, thinking={"type": "adaptive"})
    assert fake_anthropic.calls[-1]["thinking"] == {"type": "adaptive"}
    AnthropicLLM().chat(MESSAGES, output_config={"effort": "xhigh"})
    assert "thinking" not in fake_anthropic.calls[-1]
    AnthropicLLM(model="claude-opus-5-6").chat(MESSAGES)  # rejects "disabled"
    assert "thinking" not in fake_anthropic.calls[-1]


def test_defaults_keep_the_shared_contract(fake_anthropic):
    r = AnthropicLLM(model="claude-haiku-4-5").chat(MESSAGES)
    sent = fake_anthropic.calls[-1]
    assert sent == {"model": "claude-haiku-4-5", "system": "Be brief.", "max_tokens": 512,
                    "messages": [{"role": "user", "content": "Hi"}]}
    assert r["text"] == "hello" and r["model"] == "claude-haiku-4-5-20260101"
    assert (r["tokens_in"], r["tokens_out"]) == (7, 2)
    assert set(r) == {"text", "model", "tokens_in", "tokens_out", "latency_s"}


def test_provider_kwargs_pass_through(fake_anthropic):
    AnthropicLLM().chat(MESSAGES, stop_sequences=["\n"])
    assert fake_anthropic.calls[-1]["stop_sequences"] == ["\n"]


def test_installed_sdk_accepts_every_argument_the_wrapper_sends(fake_anthropic, monkeypatch):
    fake_anthropic_module = sys.modules.pop("anthropic")  # look at the real SDK, if installed
    try:
        anthropic = pytest.importorskip("anthropic")
        from anthropic.resources.messages import Messages
    finally:
        sys.modules["anthropic"] = fake_anthropic_module

    signature = inspect.signature(Messages.create)
    monkeypatch.setattr(_FakeMessages.create, "__signature__", signature,
                        raising=False)  # the fake now looks like the installed SDK
    AnthropicLLM().chat(MESSAGES)
    sent = set(fake_anthropic.calls[-1])
    params = set(signature.parameters)
    assert sent <= params, (
        f"anthropic {anthropic.__version__} does not accept {sorted(sent - params)}")
