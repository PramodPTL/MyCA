"""Tests that use a fake model, so they are free and need no API key."""

from types import SimpleNamespace

import pytest

import answers as notebook
import chat


@pytest.fixture(autouse=True)
def answers_file(tmp_path, monkeypatch):
    """Save into a temporary file, never the real my_answers.json."""
    path = tmp_path / "answers.json"
    monkeypatch.setattr(
        chat, "save_answer", lambda *args: notebook.save_answer(*args, path=path)
    )
    return path


def text(words):
    return SimpleNamespace(type="text", text=words)


def tool_call(id, field, value):
    return SimpleNamespace(
        type="tool_use", id=id, name="save_answer", input={"field": field, "value": value}
    )


def fake_client(*responses):
    """A client that gives back these (stop_reason, content) pairs in order."""
    replies = iter(responses)

    def create(**request):
        stop_reason, content = next(replies)
        return SimpleNamespace(stop_reason=stop_reason, content=content)

    return SimpleNamespace(messages=SimpleNamespace(create=create))


def test_saves_answers_then_replies(answers_file):
    client = fake_client(
        ("tool_use", [tool_call("1", "salary", "9 lakh"), tool_call("2", "age_group", "Under 60")]),
        ("end_turn", [text("Do you pay rent?")]),
    )
    messages, answers = [{"role": "user", "content": "I earn 9 lakh, I'm 25"}], {}

    assert chat.get_reply(client, "model", "system", messages, answers) == "Do you pay rent?"
    assert answers == {"salary": "9 lakh", "age_group": "Under 60"}
    assert notebook.load_answers(answers_file) == answers
    # Both results go back in one message, matched to the calls by id.
    assert [r["tool_use_id"] for r in messages[2]["content"]] == ["1", "2"]


@pytest.mark.parametrize("field, value", [("shoe_size", "9"), ("salary", ""), ("salary", None)])
def test_bad_tool_input_is_reported_to_the_model(field, value):
    answers = {}
    result = chat.run_tool(tool_call("1", field, value), answers)
    assert result["is_error"] is True
    assert answers == {}


def test_failed_turn_is_removed_from_the_conversation(capsys):
    messages = [{"role": "user", "content": "Hello"}, {"role": "assistant", "content": "Hi"}]
    client = fake_client(("tool_use", [tool_call("1", "salary", "9 lakh")]), ("refusal", []))

    chat.send(client, "model", "system", messages, {}, "I earn 9 lakh")

    assert len(messages) == 2
    assert "did not finish" in capsys.readouterr().out


def test_no_saved_file_means_no_answers(tmp_path):
    assert notebook.load_answers(tmp_path / "missing.json") == {}
