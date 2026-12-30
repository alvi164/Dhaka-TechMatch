"""AI prompt/client tests using fakes only; no network calls."""

from types import SimpleNamespace

import pytest

from ai_report import build_ai_prompt, generate_ai_report, get_client


def test_build_ai_prompt_contains_inputs_and_sections():
    prompt = build_ai_prompt(
        "Backend Engineer",
        "Junior Developer (1-2 years)",
        "Fintech Startups (bKash, Nagad, Upay)",
        "Python and Docker projects",
        64,
        ["redis", "kubernetes"],
    )
    assert "Backend Engineer" in prompt
    assert "Python and Docker projects" in prompt
    assert "64%" in prompt
    assert "redis, kubernetes" in prompt
    assert "### Executive Hiring Verdict" in prompt


def test_build_ai_prompt_no_missing_skills():
    prompt = build_ai_prompt("QA", "Student / Fresh Graduate", "Remote", "text", 100, [])
    assert "No major gaps detected" in prompt


def test_get_client_without_token_returns_none():
    assert get_client(None) is None
    assert get_client("") is None


class _FakeCompletions:
    def __init__(self, content):
        self._content = content
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        message = SimpleNamespace(content=self._content)
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])


def _fake_client(content):
    completions = _FakeCompletions(content)
    client = SimpleNamespace(chat=SimpleNamespace(completions=completions))
    return client, completions


def test_generate_ai_report_strips_content():
    client, completions = _fake_client("  report body  ")
    assert generate_ai_report(client, "some/model", "prompt") == "report body"
    assert completions.calls[0]["model"] == "some/model"
    assert completions.calls[0]["messages"] == [{"role": "user", "content": "prompt"}]


def test_generate_ai_report_empty_content_raises():
    client, _ = _fake_client("   ")
    with pytest.raises(ValueError):
        generate_ai_report(client, "some/model", "prompt")
