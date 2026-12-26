"""Tests that use a fake model, so they are free and need no API key."""

from types import SimpleNamespace

import pytest
from google.genai.interactions import FunctionCallStep, Interaction, ModelOutputStep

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
    return ModelOutputStep(content=[{"type": "text", "text": words}])


def tool_call(id, field, value):
    return FunctionCallStep(id=id, name="save_answer", arguments={"field": field, "value": value})


def fake_client(*responses):
    """A client that gives back these (status, steps) pairs, or raises an error, in order."""
    replies = iter(responses)

    def create(**request):
        reply = next(replies)
        if isinstance(reply, Exception):
            raise reply
        status, steps = reply
        return Interaction(status=status, steps=steps)

    return SimpleNamespace(interactions=SimpleNamespace(create=create))


class ServiceError(Exception):
    """Looks like an error from the Gemini library."""

    def __init__(self, status_code):
        self.status_code = status_code


def test_saves_answers_then_replies(answers_file):
    client = fake_client(
        ("requires_action", [tool_call("1", "salary", "9 lakh"), tool_call("2", "age_group", "Under 60")]),
        ("completed", [text("Do you pay rent?")]),
    )
    messages, answers = [chat.user_message("I earn 9 lakh, I'm 25")], {}

    assert chat.get_reply(client, "model", "system", messages, answers) == "Do you pay rent?"
    assert answers == {"salary": "9 lakh", "age_group": "Under 60"}
    assert notebook.load_answers(answers_file) == answers
    # The model's calls stay in the conversation, then our results, matched by id.
    assert [m["type"] for m in messages[1:]] == [
        "function_call", "function_call", "function_result", "function_result", "model_output"
    ]
    assert [m["call_id"] for m in messages[3:5]] == ["1", "2"]


@pytest.mark.parametrize("field, value", [("shoe_size", "9"), ("salary", ""), ("salary", None)])
def test_bad_tool_input_is_reported_to_the_model(field, value):
    answers = {}
    result = chat.run_tool(tool_call("1", field, value), answers)
    assert result["is_error"] is True
    assert answers == {}


def test_failed_turn_is_removed_from_the_conversation(capsys):
    messages = [chat.user_message("Hello")]
    client = fake_client(("requires_action", [tool_call("1", "salary", "9 lakh")]), ("incomplete", []))

    chat.send(client, "model", "system", messages, {}, "I earn 9 lakh")

    assert len(messages) == 1
    assert "did not finish" in capsys.readouterr().out


def test_no_saved_file_means_no_answers(tmp_path):
    assert notebook.load_answers(tmp_path / "missing.json") == {}


@pytest.mark.parametrize("code, hint", [(429, "usage limit"), (503, "busy"), (400, "Check the key"), (None, "internet")])
def test_service_errors_are_explained(code, hint, capsys):
    messages = []
    chat.send(fake_client(ServiceError(code)), "model", "system", messages, {}, "Hello")
    assert messages == []
    assert hint in capsys.readouterr().out


def test_bugs_in_our_code_are_not_hidden():
    with pytest.raises(KeyError):
        chat.send(fake_client(KeyError("oops")), "model", "system", [], {}, "Hello")
