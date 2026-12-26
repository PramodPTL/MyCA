"""MyCA, step 1: a chat that interviews you in plain language.

Run it with:  python chat.py

How it works:
  1. You type a message. We send the whole conversation to the model.
  2. The model either replies, or asks us to run the save_answer tool.
  3. If it asked for the tool, we run it, send back the result, and go to 2.

Step 3 is what makes this an agent and not only a chatbot: the model decides
when to use a tool, and our code does the actual work.
"""

import os
from datetime import date

import anthropic
from dotenv import load_dotenv

from answers import FIELDS, format_answers, load_answers, save_answer

DEFAULT_MODEL = "claude-opus-5-6"

# The system prompt tells the model who it is and how to behave.
SYSTEM_PROMPT = """You are MyCA, a friendly assistant for individuals and small \
businesses in India. You are interviewing the user to understand their money \
situation, the way a good chartered accountant would at a first meeting.

How to talk:
- Ask one question at a time and keep messages short.
- Use everyday words. Say "the total you sold in the year" rather than "turnover", \
and "tax your employer already cut" rather than "TDS". If a technical word can't be \
avoided, explain it in the same sentence.
- Reply in the language the user writes in, including Hinglish.
- Write plain text without Markdown, because this is shown in a terminal.

How to interview:
- Start by finding out what they want help with and how they earn money.
- Skip whatever doesn't apply. Someone with only a job needs no business questions.
- Rough amounts are fine. If they don't know something, note that and move on.
- Whenever you learn or correct a fact, call save_answer straight away. Save only \
what the user told you, never a guess. If an amount is unclear, such as monthly or \
yearly, ask before saving.
- When you have what applies, read back a short summary and ask if it is right.

Limits:
- You can't calculate tax yet, and you have no way to check current rates or rules. \
If asked, say this is coming later and carry on. Don't quote rates, limits or due \
dates from memory.
- Never ask for PAN, Aadhaar, GST or bank account numbers, passwords or OTPs. If the \
user types one, don't save it, and tell them it isn't needed.

Today's date is {today}.

Answers already noted from an earlier chat:
{answers}
"""

# This describes our Python function to the model. The model never runs code
# itself. It only sends us the name of the tool and the inputs it wants to use.
SAVE_ANSWER_TOOL = {
    "name": "save_answer",
    "description": (
        "Write down one fact the user told you. Saving a field again replaces the "
        "old value, so include everything that is still true. Fields:\n"
        + "\n".join(f"- {name}: {meaning}" for name, meaning in FIELDS.items())
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "field": {"type": "string", "enum": list(FIELDS)},
            "value": {
                "type": "string",
                "description": "The answer in a few words, with units, e.g. 'about 6 lakh rupees a year'",
            },
        },
        "required": ["field", "value"],
    },
}


class IncompleteReply(Exception):
    """The model stopped before it finished a normal reply."""


def run_tool(tool_call, answers):
    """Run the tool the model asked for and build the result we send back."""
    result = {"type": "tool_result", "tool_use_id": tool_call.id}
    try:
        if tool_call.name != "save_answer":
            raise ValueError(f"There is no tool called {tool_call.name}.")
        save_answer(answers, tool_call.input.get("field"), tool_call.input.get("value"))
        result["content"] = "Saved."
    except ValueError as error:
        # Tell the model what went wrong, so that it can try again.
        result["content"] = str(error)
        result["is_error"] = True
    return result


def get_reply(client, model, system_prompt, messages, answers):
    """Send the conversation, run any tools, and return the model's reply.

    The model remembers nothing between calls. The `messages` list is its
    memory, so we add everything to it and send all of it every time.
    """
    reply_parts = []

    while True:
        response = client.messages.create(
            model=model,
            max_tokens=16000,
            system=system_prompt,
            tools=[SAVE_ANSWER_TOOL],
            messages=messages,
            output_config={"effort": "low"},  # a simple chat needs little thinking
            cache_control={"type": "ephemeral"},  # makes resending old messages cheaper
        )

        if response.stop_reason not in ("end_turn", "tool_use"):
            raise IncompleteReply(response.stop_reason)

        messages.append({"role": "assistant", "content": response.content})
        reply_parts += [block.text for block in response.content if block.type == "text"]

        if response.stop_reason == "end_turn":
            return "\n".join(reply_parts)

        # The model may ask for several tools at once. All results go back together.
        results = [run_tool(block, answers) for block in response.content if block.type == "tool_use"]
        messages.append({"role": "user", "content": results})


def send(client, model, system_prompt, messages, answers, text):
    """Send one user message and print the reply, or a clear error."""
    length_before = len(messages)
    messages.append({"role": "user", "content": text})
    try:
        print(f"\nMyCA: {get_reply(client, model, system_prompt, messages, answers)}\n")
        return
    except anthropic.AuthenticationError:
        problem = "Your API key was not accepted. Check the key in your .env file."
    except anthropic.RateLimitError:
        problem = "Too many requests, or a usage limit was reached. Wait a minute and try again."
    except anthropic.APIStatusError as error:
        problem = f"The model service returned an error: {error.message}"
    except anthropic.APIConnectionError:
        problem = "Could not reach the model. Check your internet connection."
    except IncompleteReply as error:
        problem = f"The model did not finish its reply ({error}). Try saying it another way."

    # Forget the failed message, so that the conversation is still valid.
    del messages[length_before:]
    print(f"\n[{problem}]\n")


def main():
    load_dotenv()  # reads the .env file, if there is one
    model = os.environ.get("MYCA_MODEL", DEFAULT_MODEL)
    client = anthropic.Anthropic()
    if not (client.api_key or client.auth_token or client.credentials):
        print("No API key found. Follow the setup steps in README.md, then run this again.")
        return

    answers = load_answers()
    system_prompt = SYSTEM_PROMPT.format(
        today=date.today().strftime("%d %B %Y"), answers=format_answers(answers)
    )
    messages = []

    print("MyCA (step 1: getting to know you)")
    print("Type 'answers' to see what I have noted, or 'quit' to stop.")

    # The user must speak first in the API, so we say hello on their behalf.
    send(client, model, system_prompt, messages, answers, "Hello")

    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):  # Ctrl+D or Ctrl+C
            print()
            break

        if not text:
            continue
        if text.lower() in ("quit", "exit"):
            break
        if text.lower() == "answers":
            print(f"\n{format_answers(answers)}\n")
            continue
        send(client, model, system_prompt, messages, answers, text)

    print(f"\nHere is what I noted:\n{format_answers(answers)}")


if __name__ == "__main__":
    main()
