# MyCA

An AI agent that guides individuals and small businesses in India through accounting, tax,
GST and compliance, without expecting them to know any jargon.

**Current phase: 1 of 6.** MyCA chats in the terminal, asks simple questions about your work
and income, and notes the answers. It can't calculate tax yet. See [the phases](docs/phases/README.md).

> This is a student learning project, not professional advice.

## Run it

You need Python 3.10 or newer.

**1. Download the code and install what it needs**

```bash
git clone https://github.com/PramodPTL/MyCA.git
cd MyCA
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

If `python` isn't found on Mac or Linux, use `python3` for the `venv` line.

**2. Add an API key**

Create a key at <https://platform.claude.com/keys/api-keys>. The API is paid for separately
from a claude.ai subscription, so the account needs credit.

```bash
cp .env.example .env             # on Windows: copy .env.example .env
```

Open `.env` and replace `paste-your-key-here` with your key. Git ignores this file. Never
paste the key into code or a chat.

**3. Start chatting**

```bash
python chat.py
```

Type `answers` to see what MyCA has noted, or `quit` to stop. It remembers your answers next
time. To start fresh, delete `my_answers.json`.

Please don't type real PAN, Aadhaar or bank details. What you type is sent to the model.

**Cost:** every message uses paid tokens. To spend less while experimenting, turn on the
`MYCA_MODEL` line in `.env`.

## How it works

The model decides what to ask. When it learns something, it asks our Python code to run
`save_answer`, and the code saves it. That loop is what makes it an agent. Start reading at
`get_reply` in [chat.py](chat.py), beside the [architecture page](docs/architecture/overview.md).

## Tests

These use a fake model, so they are free and need no key.

```bash
pip install -r requirements-dev.txt
python -m pytest
```
