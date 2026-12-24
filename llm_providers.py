"""Unified LLM-provider toolkit.

This single module gives every AI notebook in the course a way to swap between
hosted and local models *without changing application code*.

Every provider implements the same minimal interface:

    response = client.chat(messages=[...], temperature=0.0, max_tokens=512)
    response["text"]       # the assistant's reply, as a string
    response["model"]      # the actual model name returned by the provider
    response["tokens_in"]  # input tokens billed (or estimated)
    response["tokens_out"] # output tokens billed (or estimated)
    response["latency_s"]  # wall-clock time in seconds

Pick the provider that fits your situation:

    MockLLM       — fully offline. Default for the course's notebooks. No internet, no keys.
    OpenAILLM     — gpt-6-luna (default) / gpt-6.1-terra / gpt-6.2-sol. Set OPENAI_API_KEY.
    AnthropicLLM  — claude-haiku-5-5 (default) / claude-sonnet-5-6 / claude-opus-5-6. Set ANTHROPIC_API_KEY.
    GoogleLLM     — gemini-3.5-flash-lite (default) / gemini-helium. Set GOOGLE_API_KEY (or GEMINI_API_KEY).
    OllamaLLM     — any model you've `ollama pull`ed locally, e.g. llama3.2:3b (default),
                    ministral-3:3b, qwen3.5:4b, qwen3.5:9b, gpt-oss:20b. No key needed.
    OpenAICompatibleLLM — every other service that speaks the OpenAI format:
                    Mistral, OpenRouter (hundreds of models, one key), LM Studio (local),
                    or your own / your university's server.

`show_models()` prints the model options for every provider.

Usage in any notebook:

    from llm_providers import MockLLM, OpenAILLM, AnthropicLLM, GoogleLLM, OllamaLLM, get_llm

    # Choose ONE — same interface everywhere
    llm = MockLLM()                                    # default for the course
    # llm = OpenAILLM(model="gpt-6-luna")
    # llm = AnthropicLLM(model="claude-haiku-5-5")
    # llm = GoogleLLM(model="gemini-3.5-flash-lite")
    # llm = OllamaLLM(model="llama3.2:3b")
    # ...or by name, e.g. from a config value:
    # llm = get_llm("openai", model="gpt-6-luna")
    # llm = get_llm("ollama", model="qwen3.5:4b")
    # llm = get_llm("mistral")                         # needs MISTRAL_API_KEY
    # llm = get_llm("openrouter", model="openai/gpt-oss-120b")
    # llm = get_llm("lmstudio", model="<the model you loaded>")

    r = llm.chat(messages=[
        {"role": "system", "content": "You are a classifier..."},
        {"role": "user",   "content": "Refund please."},
    ])
    print(r["text"], r["tokens_in"], r["tokens_out"])

The provider classes lazy-import their SDKs, so you only need to pip-install the
ones you actually use:

    pip install openai            # for OpenAILLM and OpenAICompatibleLLM
    pip install anthropic         # for AnthropicLLM
    pip install google-genai          # for GoogleLLM
    pip install ollama            # for OllamaLLM   (plus a local Ollama server)
"""
from __future__ import annotations

import os
import re
import json
import time
import hashlib
import inspect
import random
import warnings
from functools import partial
from typing import Any
from textwrap import shorten


# =========================================================================
#  Provider interface (informal — just a docstring)
# =========================================================================
#
# Every concrete provider must expose a single method:
#
#     chat(self, messages: list[dict], *,
#          temperature: float = 0.0,
#          max_tokens: int | None = 512,
#          **provider_kwargs) -> dict
#
# returning a dict with at minimum the keys:
#   text, model, tokens_in, tokens_out, latency_s
#
# `temperature` is a request, not a guarantee: most current hosted models reason
# before they answer and reject or ignore sampling parameters. The wrappers do
# not send it to models that reject it.
# =========================================================================


def _warn_if_cut_off(text: str, tokens_out: int, max_tokens: int | None) -> None:
    """Warn when hidden reasoning used up the whole token limit."""
    if not text and max_tokens is not None and tokens_out >= max_tokens:
        warnings.warn(
            f"The reply is empty: all {max_tokens} output tokens went into the "
            "model's reasoning. Raise max_tokens (reasoning counts towards it).",
            stacklevel=3)


# =========================================================================
#  MockLLM — the offline default the course's notebooks use
# =========================================================================
class MockLLM:
    """A deterministic, offline LLM impostor.

    It's not intelligent; it follows hard-coded keyword rules so the course's
    notebooks run without internet or API keys. Plug in any real provider to
    get real intelligence — the calling code does not change.

    Parameters
    ----------
    seed : int, default 0
        Seed for the internal random generator (kept for API stability; the
        keyword rules themselves are deterministic).
    model : str, default "mock-mini"
        Name reported in every response's ``"model"`` key. Accepted in the
        constructor like every real provider's, so
        ``get_llm(provider, model=...)`` works for ``"mock"`` too.

    Attributes
    ----------
    model : str
        The model name this client reports.

    Examples
    --------
    >>> llm = MockLLM()
    >>> r = llm.chat([{"role": "system", "content": "Classify the sentiment."},
    ...               {"role": "user", "content": "I love it"}])
    >>> r["text"], r["model"]
    ('positive', 'mock-mini')
    """

    POSITIVE = {"love", "great", "amazing", "excellent", "happy", "fantastic",
                "perfect", "delight", "smooth", "fast", "thank", "good"}
    NEGATIVE = {"hate", "terrible", "awful", "bad", "slow", "broken", "bug",
                "crash", "angry", "frustrating", "refund", "cancel", "worst"}
    BILLING  = {"refund", "invoice", "charge", "bill", "subscription", "renew", "payment", "price"}
    TECH     = {"error", "crash", "bug", "broken", "login", "password", "loading", "freeze", "stuck"}
    # Single words only: _kw_score matches word tokens, so a phrase like
    # "could you" can never fire. (Both dead phrases removed — behaviour-neutral.)
    FEATURE  = {"feature", "request", "missing", "wish", "add"}

    def __init__(self, seed: int = 0, model: str = "mock-mini"):
        self._rng = random.Random(seed)
        self.model = model

    @staticmethod
    def _count_tokens(s: str) -> int:
        return max(1, len(re.findall(r"\w+|\S", s or "")))

    @staticmethod
    def _kw_score(text: str, vocab: set) -> int:
        return sum(1 for w in re.findall(r"[a-zA-Z']+", text.lower()) if w in vocab)

    def _classify_sentiment(self, text: str) -> str:
        pos, neg = self._kw_score(text, self.POSITIVE), self._kw_score(text, self.NEGATIVE)
        return "positive" if pos > neg else "negative" if neg > pos else "neutral"

    def _classify_topic(self, text: str) -> str:
        scores = {"billing": self._kw_score(text, self.BILLING),
                  "tech":    self._kw_score(text, self.TECH),
                  "feature": self._kw_score(text, self.FEATURE)}
        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else "other"

    def _summarise(self, text: str, max_chars: int = 120) -> str:
        """Naive summary: first sentence, shortened."""
        first_sentence = re.split(r"(?<=[.!?])\s+", text.strip(), maxsplit=1)[0]
        return shorten(first_sentence, width=max_chars, placeholder="…")

    def chat(self, messages, *, model: str | None = None,
             temperature: float = 0.0, max_tokens: int = 512, **_):
        """Answer a chat request with keyword rules.

        Parameters
        ----------
        messages : list of dict
            OpenAI-style messages, each with ``"role"`` and ``"content"``.
            The rules read the (first) system message and the last user
            message.
        model : str, optional
            Per-call override of the reported model name. Defaults to the
            name given to the constructor.
        temperature, max_tokens
            Accepted for interface compatibility with the real providers;
            ignored by the mock.
        **_
            Any other provider-specific keyword is accepted and ignored.

        Returns
        -------
        dict
            ``text``, ``model``, ``tokens_in``, ``tokens_out`` (word-ish token
            estimates) and ``latency_s`` — the same keys every provider returns.
        """
        t0 = time.perf_counter()
        sys_msg  = next((m["content"] for m in messages if m["role"] == "system"), "").lower()
        user_msgs = [m["content"] for m in messages if m["role"] == "user"]
        user_msg  = user_msgs[-1] if user_msgs else ""

        if "json" in sys_msg and ("sentiment" in sys_msg or "topic" in sys_msg):
            out = json.dumps({"sentiment": self._classify_sentiment(user_msg),
                              "topic":     self._classify_topic(user_msg)})
        elif "json" in sys_msg and "extract" in sys_msg:
            amount = re.search(r"(\$|€|£)\s*\d[\d,]*(\.\d+)?", user_msg)
            order  = re.search(r"[Oo]rder\s*#?\s*(\w+)", user_msg)
            out = json.dumps({
                "amount":   amount.group(0) if amount else None,
                "order_id": order.group(1) if order else None,
            })
        elif "classify" in sys_msg and "sentiment" in sys_msg:
            out = self._classify_sentiment(user_msg)
        elif "classify" in sys_msg and "topic" in sys_msg:
            out = self._classify_topic(user_msg)
        elif "summarise" in sys_msg or "summary" in sys_msg:
            out = self._summarise(user_msg)
        elif "answer" in sys_msg or "qa" in sys_msg:
            out = ("Based on the provided context, here is a short answer. "
                   f"You asked: {self._summarise(user_msg, 80)}")
        else:
            out = "This is a mock response. Plug a real LLM in to get a real answer."

        tokens_in  = sum(self._count_tokens(m["content"]) for m in messages)
        tokens_out = self._count_tokens(out)
        return {"text": out, "model": model or self.model,
                "tokens_in": tokens_in, "tokens_out": tokens_out,
                "latency_s": time.perf_counter() - t0}


# =========================================================================
#  OpenAI
# =========================================================================
class OpenAILLM:
    """Wrapper around `openai.OpenAI` (Chat Completions API).

    pip install "openai>=2.0"
    export OPENAI_API_KEY=sk-...

    Parameters
    ----------
    model : str, default "gpt-6-luna"
        OpenAI model id.
    api_key : str, optional
        Falls back to the ``OPENAI_API_KEY`` environment variable.

    Notes
    -----
    The course-wide ``max_tokens`` argument is sent as OpenAI's
    ``max_completion_tokens``. The older ``max_tokens`` request field is
    deprecated and rejected by reasoning models (the o-series and everything
    since GPT-5), which is what the default model belongs to.

    Those models take a ``temperature`` only while their reasoning is switched
    off. ``gpt-6-luna`` and the GPT-5.4 family can do that, so for them the
    wrapper sends ``reasoning_effort="none"`` unless you choose an effort
    yourself. The larger models always reason; for them the temperature is left
    out of the request.
    """

    # Model families that accept reasoning_effort="none".
    _CAN_SKIP_REASONING = ("gpt-6-luna", "gpt-5.4")

    def __init__(self, model: str = "gpt-6-luna", api_key: str | None = None):
        try:
            from openai import OpenAI
        except ImportError as e:
            raise ImportError(
                "OpenAI provider requires `pip install openai`."
            ) from e
        self._client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
        self.model = model

    def chat(self, messages, *, temperature=0.0, max_tokens=512, **kwargs):
        """Send one Chat Completions request.

        Parameters
        ----------
        messages : list of dict
            OpenAI-style messages (``role`` / ``content``), passed through as is.
        temperature : float or None, default 0.0
            Sampling temperature. Sent only when the model runs without
            reasoning (see Notes above); ``None`` always omits it.
        max_tokens : int or None, default 512
            Upper bound on generated tokens, sent as ``max_completion_tokens``
            (for reasoning models it also covers the hidden reasoning tokens).
            ``None`` omits the limit.
        **kwargs
            Any other Chat Completions parameter (e.g. ``reasoning_effort``,
            ``response_format``), passed through unchanged.

        Returns
        -------
        dict
            ``text``, ``model``, ``tokens_in``, ``tokens_out``, ``latency_s``.
        """
        t0 = time.perf_counter()
        params = {"model": self.model, "messages": messages}
        if max_tokens is not None:
            params["max_completion_tokens"] = max_tokens
        if self.model.startswith(self._CAN_SKIP_REASONING):
            params["reasoning_effort"] = "none"
        params.update(kwargs)            # explicit provider kwargs win
        # GPT-4 models have no reasoning to switch off and always take a temperature.
        no_reasoning = (params.get("reasoning_effort") == "none"
                        or self.model.startswith("gpt-4"))
        if temperature is not None and no_reasoning:
            params["temperature"] = temperature
        resp = self._client.chat.completions.create(**params)
        text = resp.choices[0].message.content or ""
        _warn_if_cut_off(text, resp.usage.completion_tokens,
                         params.get("max_completion_tokens"))
        return {
            "text":       text,
            "model":      resp.model,
            "tokens_in":  resp.usage.prompt_tokens,
            "tokens_out": resp.usage.completion_tokens,
            "latency_s":  time.perf_counter() - t0,
        }


# =========================================================================
#  Anthropic (Claude)
# =========================================================================
class AnthropicLLM:
    """Wrapper around `anthropic.Anthropic` (Messages API).

    pip install anthropic
    export ANTHROPIC_API_KEY=sk-ant-...

    Parameters
    ----------
    model : str, default "claude-haiku-5-5"
        Claude model id.
    api_key : str, optional
        Falls back to the ``ANTHROPIC_API_KEY`` environment variable.

    Notes
    -----
    Anthropic puts the system message in a separate ``system=`` parameter.

    Current Claude models think before they answer and return that thinking as
    separate blocks, so the reply is read from the ``text`` blocks only. For
    ``claude-haiku-5-5`` the wrapper switches thinking off, which keeps short
    classification calls cheap and leaves all of ``max_tokens`` for the answer;
    pass ``thinking={"type": "adaptive"}`` or an ``output_config`` effort to
    turn it back on. The larger models always think.
    """

    # The last Claude models that still accept a temperature.
    _TAKES_TEMPERATURE = ("claude-haiku-4", "claude-sonnet-4",
                          "claude-opus-4-5", "claude-opus-4-6")

    def __init__(self, model: str = "claude-haiku-5-5", api_key: str | None = None):
        try:
            import anthropic
        except ImportError as e:
            raise ImportError(
                "Anthropic provider requires `pip install anthropic`."
            ) from e
        self._client = anthropic.Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))
        self.model = model

    def chat(self, messages, *, temperature=0.0, max_tokens=512, **kwargs):
        """Send one Messages request.

        Parameters
        ----------
        messages : list of dict
            OpenAI-style messages (``role`` / ``content``). The first system
            message becomes the ``system`` parameter.
        temperature : float or None, default 0.0
            Sampling temperature. Current Claude models no longer have one, so
            it is sent only to older models, and only if the installed SDK
            still accepts it.
        max_tokens : int, default 512
            Upper bound on generated tokens. It also covers the thinking
            tokens, so give the larger models several thousand.
        **kwargs
            Any other Messages parameter (e.g. ``thinking``,
            ``output_config``), passed through unchanged.

        Returns
        -------
        dict
            ``text``, ``model``, ``tokens_in``, ``tokens_out``, ``latency_s``.
        """
        t0 = time.perf_counter()
        system = next((m["content"] for m in messages if m["role"] == "system"), "")
        user_assistant = [m for m in messages if m["role"] != "system"]

        if self.model == "claude-haiku-5-5" and "output_config" not in kwargs:
            kwargs.setdefault("thinking", {"type": "disabled"})
        if (temperature is not None and self.model.startswith(self._TAKES_TEMPERATURE)
                and "temperature" in inspect.signature(self._client.messages.create).parameters):
            kwargs["temperature"] = temperature
        resp = self._client.messages.create(
            model=self.model,
            system=system,
            max_tokens=max_tokens,
            messages=user_assistant,
            **kwargs,
        )
        text = "".join(b.text for b in resp.content if b.type == "text")
        _warn_if_cut_off(text, resp.usage.output_tokens, max_tokens)
        return {
            "text":       text,
            "model":      resp.model,
            "tokens_in":  resp.usage.input_tokens,
            "tokens_out": resp.usage.output_tokens,
            "latency_s":  time.perf_counter() - t0,
        }


# =========================================================================
#  Google (Gemini)
# =========================================================================
class GoogleLLM:
    """Wrapper around the Google Gen AI SDK (``google-genai``) for Gemini.

    pip install google-genai
    export GOOGLE_API_KEY=...        # or GEMINI_API_KEY

    Parameters
    ----------
    model : str, default "gemini-3.5-flash-lite"
        Gemini model id.
    api_key : str, optional
        Falls back to ``GOOGLE_API_KEY``, then ``GEMINI_API_KEY``.

    Notes
    -----
    Built on the unified ``google-genai`` package (``from google import
    genai``), version 1.8 or later (the first to report thinking tokens). It
    replaces the legacy ``google-generativeai`` package, whose support ended
    on 2025-11-30. OpenAI-style messages are mapped to Gemini
    ``contents`` (``assistant`` becomes the ``model`` role, text goes into
    ``parts``) and the system message becomes ``config.system_instruction``.
    """

    def __init__(self, model: str = "gemini-3.5-flash-lite", api_key: str | None = None):
        try:
            from google import genai
        except ImportError as e:
            raise ImportError(
                "Google provider requires `pip install google-genai`."
            ) from e
        key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("Set GOOGLE_API_KEY (or GEMINI_API_KEY) in your environment.")
        self._client = genai.Client(api_key=key)
        self.model = model

    def chat(self, messages, *, temperature=0.0, max_tokens=512, **kwargs):
        """Send one ``generate_content`` request.

        Parameters
        ----------
        messages : list of dict
            OpenAI-style messages (``role`` / ``content``). The first system
            message becomes the system instruction; user and assistant turns
            become the conversation.
        temperature : float or None, default 0.0
            Sampling temperature; ``None`` leaves the model default. Gemini
            3.5 and later ignore the value without a warning.
        max_tokens : int or None, default 512
            Sent as ``max_output_tokens`` (for thinking models it also covers
            the thinking tokens, so a small cap can leave ``text`` empty).
            ``None`` leaves the model default.
        **kwargs
            Any other ``GenerateContentConfig`` field (e.g. ``top_p``,
            ``response_mime_type``), merged into the request config.

        Returns
        -------
        dict
            ``text``, ``model``, ``tokens_in``, ``tokens_out`` (answer plus
            any thinking tokens, i.e. what is billed as output), ``latency_s``.
        """
        t0 = time.perf_counter()
        system = next((m["content"] for m in messages if m["role"] == "system"), "")
        contents = [
            {"role": "user" if m["role"] == "user" else "model",
             "parts": [{"text": m["content"]}]}
            for m in messages if m["role"] in ("user", "assistant")
        ]
        config = {}
        if system:
            config["system_instruction"] = system
        if temperature is not None:
            config["temperature"] = temperature
        if max_tokens is not None:
            config["max_output_tokens"] = max_tokens
        config.update(kwargs)
        resp = self._client.models.generate_content(
            model=self.model, contents=contents, config=config,
        )
        usage = resp.usage_metadata
        tokens_in = (usage.prompt_token_count or 0) if usage else 0
        tokens_out = ((usage.candidates_token_count or 0)
                      + (usage.thoughts_token_count or 0)) if usage else 0
        _warn_if_cut_off(resp.text or "", tokens_out, config.get("max_output_tokens"))
        return {"text": resp.text or "", "model": resp.model_version or self.model,
                "tokens_in": tokens_in, "tokens_out": tokens_out,
                "latency_s": time.perf_counter() - t0}


# =========================================================================
#  Ollama (local LLMs)
# =========================================================================
class OllamaLLM:
    """Local LLM via an Ollama server.

    Install Ollama: https://ollama.com
        ollama pull llama3.2:3b
        ollama serve         # usually running already on port 11434

    pip install ollama

    No API key needed. Latency depends on your hardware. CPU-only is fine for
    small (1-3B) models; bigger models really want a GPU.

    Some local models (qwen3.5, gemma4, gpt-oss) think before they answer, and
    that counts towards ``max_tokens``. Pass ``think=False`` to ``chat()`` to
    switch it off where the model allows it.
    """

    def __init__(self, model: str = "llama3.2:3b", host: str | None = None):
        try:
            import ollama
        except ImportError as e:
            raise ImportError(
                "Ollama provider requires `pip install ollama` and a running Ollama server."
            ) from e
        self._client = ollama.Client(host=host or os.getenv("OLLAMA_HOST"))
        self.model = model

    def chat(self, messages, *, temperature=0.0, max_tokens=512, **kwargs):
        t0 = time.perf_counter()
        # `think` is a request field of its own; everything else is a model option.
        request = {"think": kwargs.pop("think")} if "think" in kwargs else {}
        resp = self._client.chat(
            model=self.model,
            messages=messages,
            options={"temperature": temperature, "num_predict": max_tokens, **kwargs},
            **request,
        )
        msg  = resp.get("message", {})
        text = msg.get("content", "")
        # Ollama returns prompt_eval_count and eval_count for tokens
        tokens_in  = resp.get("prompt_eval_count", 0)
        tokens_out = resp.get("eval_count", 0)
        _warn_if_cut_off(text, tokens_out, max_tokens)
        return {"text": text, "model": self.model,
                "tokens_in": tokens_in, "tokens_out": tokens_out,
                "latency_s": time.perf_counter() - t0}


# =========================================================================
#  Every other service with an OpenAI-compatible API
# =========================================================================
# name -> (base URL, environment variable with the key, default model)
COMPATIBLE_SERVICES = {
    "mistral":    ("https://api.mistral.ai/v1",    "MISTRAL_API_KEY",    "mistral-small-latest"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "openai/gpt-oss-120b"),
    "lmstudio":   ("http://localhost:1234/v1",     None,                 None),
}


class OpenAICompatibleLLM:
    """Any service that offers the Chat Completions format under its own address.

    pip install "openai>=2.0"

    Three ways to use it::

        OpenAICompatibleLLM(service="mistral")          # reads MISTRAL_API_KEY
        OpenAICompatibleLLM()                           # reads LLM_BASE_URL, LLM_API_KEY, LLM_MODEL
        OpenAICompatibleLLM(model="...", base_url="http://localhost:8000/v1", api_key="...")

    Parameters
    ----------
    model : str, optional
        Model name as the service spells it. Falls back to the service's
        default, or to ``LLM_MODEL`` when the address comes from
        ``LLM_BASE_URL``.
    base_url : str, optional
        Address of the API, usually ending in ``/v1``. Not together with
        ``service``.
    api_key : str, optional
        Falls back to the environment variable that belongs to the address.
        A key is never sent to an address it does not belong to. Local servers
        need none.
    service : {"mistral", "openrouter", "lmstudio"}, optional
        Short name for a known address.

    Notes
    -----
    Your messages go to the service you choose, so check its privacy terms.
    Only LM Studio and servers on your own machine keep the data local.
    """

    def __init__(self, model: str | None = None, base_url: str | None = None,
                 api_key: str | None = None, service: str | None = None):
        key_name = None
        if service is not None and base_url is not None:
            raise ValueError("Pass service= or base_url=, not both.")
        if service is not None:
            if service not in COMPATIBLE_SERVICES:
                raise ValueError(f"unknown service {service!r}; pick from {sorted(COMPATIBLE_SERVICES)}")
            base_url, key_name, default_model = COMPATIBLE_SERVICES[service]
            model = model or default_model
        elif base_url is None:
            base_url, key_name = os.getenv("LLM_BASE_URL"), "LLM_API_KEY"
            model = model or os.getenv("LLM_MODEL")
        if not base_url:
            raise ValueError("Set LLM_BASE_URL, or pass service= or base_url=.")
        if not model:
            raise ValueError(f"Pass model=, the name of a model that {base_url} offers.")
        api_key = api_key or (os.getenv(key_name) if key_name else None)
        if not api_key and service is not None and key_name:
            raise RuntimeError(f"Set {key_name} in your environment.")
        try:
            from openai import OpenAI
        except ImportError as e:
            raise ImportError(
                "OpenAI-compatible services require `pip install openai`."
            ) from e
        # Always pass a key: without one the SDK would send your OPENAI_API_KEY.
        self._client = OpenAI(base_url=base_url, api_key=api_key or "not-needed")
        self.model = model

    def chat(self, messages, *, temperature=0.0, max_tokens=512, **kwargs):
        """Send one Chat Completions request.

        Same arguments and result as :meth:`OpenAILLM.chat`. The limit is sent
        as ``max_tokens``, the name these services share. ``None`` leaves out
        ``temperature`` or ``max_tokens``.
        """
        t0 = time.perf_counter()
        params = {"model": self.model, "messages": messages}
        if temperature is not None:
            params["temperature"] = temperature
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        params.update(kwargs)            # explicit provider kwargs win
        resp = self._client.chat.completions.create(**params)
        text = resp.choices[0].message.content or ""
        if isinstance(text, list):       # Mistral, when the model thinks first: keep only the answer
            text = "".join(part["text"] for part in text if part.get("type") == "text")
        # Some local servers do not report token counts.
        tokens_in  = resp.usage.prompt_tokens if resp.usage else 0
        tokens_out = resp.usage.completion_tokens if resp.usage else 0
        _warn_if_cut_off(text, tokens_out, params.get("max_tokens"))
        return {"text": text, "model": resp.model or self.model,
                "tokens_in": tokens_in, "tokens_out": tokens_out,
                "latency_s": time.perf_counter() - t0}


# =========================================================================
#  EMBEDDERS — same idea, for vector retrieval (NB 29)
# =========================================================================
class MockEmbedder:
    """Deterministic offline embedder — same one used in NB 29.

    Uses a fast, sha256-keyed pseudo-random vector per token, averaged and
    L2-normalised. Replace with `OpenAIEmbedder` or `LocalEmbedder` for real
    semantic search.
    """

    def __init__(self, dim: int = 256, seed: int = 0):
        self.dim = dim
        self.seed = seed

    def _word_vec(self, word: str):
        import numpy as np
        h = hashlib.sha256(f"{self.seed}::{word}".encode()).digest()
        rng = np.random.default_rng(int.from_bytes(h[:8], "big"))
        return rng.standard_normal(self.dim).astype("float32")

    def embed(self, texts: list[str]):
        import numpy as np
        out = np.zeros((len(texts), self.dim), dtype="float32")
        for i, t in enumerate(texts):
            words = re.findall(r"[a-zA-Z']+", t.lower())
            if not words:
                continue
            vecs = np.array([self._word_vec(w) for w in words])
            out[i] = vecs.mean(axis=0)
        norms = (out ** 2).sum(axis=1, keepdims=True) ** 0.5
        norms[norms == 0] = 1.0
        return out / norms


class OpenAIEmbedder:
    """OpenAI hosted embeddings.

    pip install openai
    export OPENAI_API_KEY=sk-...
    """

    def __init__(self, model: str = "text-embedding-3-small", api_key: str | None = None):
        from openai import OpenAI
        self._client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
        self.model = model

    def embed(self, texts: list[str]):
        import numpy as np
        resp = self._client.embeddings.create(model=self.model, input=texts)
        return np.array([d.embedding for d in resp.data], dtype="float32")


class LocalEmbedder:
    """Local embedding model via `sentence-transformers` (no API needed).

    pip install sentence-transformers

    The first call downloads the model (~80 MB for `all-MiniLM-L6-v2`).
    Subsequent calls run on your CPU/GPU — no per-call cost.
    """

    def __init__(self, model: str = "all-MiniLM-L6-v2"):
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as e:
            raise ImportError(
                "LocalEmbedder requires `pip install sentence-transformers`."
            ) from e
        self._model = SentenceTransformer(model)
        self.model = model

    def embed(self, texts: list[str]):
        return self._model.encode(texts, normalize_embeddings=True)


# =========================================================================
#  Convenience factory — pick a provider from a string
# =========================================================================
PROVIDERS = {
    "mock":      MockLLM,
    "openai":    OpenAILLM,
    "anthropic": AnthropicLLM,
    "google":    GoogleLLM,
    "ollama":    OllamaLLM,
    "compatible": OpenAICompatibleLLM,
    **{name: partial(OpenAICompatibleLLM, service=name) for name in COMPATIBLE_SERVICES},
}

# Model options per provider, the default first. Any other model name works, too.
MODEL_OPTIONS = {
    "openai": {
        "gpt-6-luna":            "default; small, fast and cheap",
        "gpt-6.1-terra":         "middle tier",
        "gpt-6.2-sol":           "harder reasoning, agents",
        "gpt-6.3-astra":         "flagship, expensive",
    },
    "anthropic": {
        "claude-haiku-5-5":      "default; small, fast and cheap",
        "claude-sonnet-5-6":     "best balance for production",
        "claude-opus-5-6":       "hard reasoning, long drafts, agents",
        "claude-fable-5-2":      "flagship, expensive",
    },
    "google": {
        "gemini-3.5-flash-lite": "default; small and fast, has a free tier",
        "gemini-helium":         "more capable all-rounder, thinks first, has a free tier",
        "gemini-4-carbon":       "flagship, expensive",
    },
    "mistral": {
        "mistral-small-latest":  "default; cheap, European provider",
        "mistral-large-4-0":     "larger model, thinks before it answers",
    },
    "openrouter": {
        "openai/gpt-oss-120b":   "default; strong open-weight model",
        "google/gemma-4-31b-it": "open-weight model from Google",
        "qwen/qwen3.7-plus":     "large model from Alibaba",
    },
    "ollama": {
        "llama3.2:3b":           "default; local, 2 GB download, runs on a CPU",
        "ministral-3:3b":        "local, 3 GB, newer, reads images",
        "qwen3.5:4b":            "local, 3.3 GB, many languages, can reason",
        "ministral-3:8b":        "local, 6 GB, good all-rounder for a laptop",
        "qwen3.5:9b":            "local, 6.6 GB, stronger reasoning",
        "gpt-oss:20b":           "local, 14 GB, wants a GPU or a recent Mac",
    },
    "lmstudio": {
        "<your model>":          "local; the name LM Studio shows for the model you loaded",
    },
}


def show_models(provider: str | None = None) -> None:
    """Print the model options for one provider, or for all of them.

    Examples
    --------
    >>> show_models("mistral")
    mistral
      mistral-small-latest    default; cheap, European provider
      mistral-large-4-0       larger model, thinks before it answers
    """
    if provider is not None and provider.lower() not in MODEL_OPTIONS:
        raise ValueError(f"no model list for {provider!r}; pick from {sorted(MODEL_OPTIONS)}")
    for name in [provider.lower()] if provider else MODEL_OPTIONS:
        print(name)
        for model, note in MODEL_OPTIONS[name].items():
            print(f"  {model:<23} {note}")


def get_llm(provider: str = "mock", **kwargs):
    """Create an LLM client by short name.

    Every provider class takes ``model=`` in its constructor, so the same
    call works for all of them — switch providers by changing one string.

    Parameters
    ----------
    provider : str, default "mock"
        Short provider name (case-insensitive): ``"mock"``, ``"openai"``,
        ``"anthropic"``, ``"google"``, ``"ollama"``, ``"mistral"``,
        ``"openrouter"``, ``"lmstudio"``, or ``"compatible"`` for the server in
        ``LLM_BASE_URL``. :func:`show_models` lists model names.
    **kwargs
        Passed to the provider's constructor, e.g. ``model=``, ``api_key=``
        (hosted providers), ``host=`` (Ollama) or ``seed=`` (mock).

    Returns
    -------
    MockLLM, OpenAILLM, AnthropicLLM, GoogleLLM, OllamaLLM or OpenAICompatibleLLM
        A client exposing ``chat(messages, *, temperature, max_tokens, ...)``.

    Raises
    ------
    ValueError
        If ``provider`` is not one of the names above.

    Examples
    --------
    >>> get_llm("mock", model="mock-large").model
    'mock-large'
    >>> llm = get_llm("openai", model="gpt-6-luna")  # doctest: +SKIP
    """
    provider = provider.lower()
    if provider not in PROVIDERS:
        raise ValueError(f"unknown provider {provider!r}; pick from {sorted(PROVIDERS)}")
    return PROVIDERS[provider](**kwargs)


EMBEDDERS = {
    "mock":   MockEmbedder,
    "openai": OpenAIEmbedder,
    "local":  LocalEmbedder,
}


def get_embedder(provider: str = "mock", **kwargs):
    provider = provider.lower()
    if provider not in EMBEDDERS:
        raise ValueError(f"unknown embedder {provider!r}; pick from {sorted(EMBEDDERS)}")
    return EMBEDDERS[provider](**kwargs)
