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

**2. Add a free Gemini API key**

Create a key in [Google AI Studio](https://aistudio.google.com/apikey). You don't need to add
a payment method for the free tier. Google's terms require you to be 18 or older.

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

**Use made-up details.** On the free tier, Google may use and read what you type. See
[data and privacy](docs/architecture/data-and-privacy.md).

**Limits:** the free tier allows a limited number of requests a day, and each message uses one
or more. See yours in [AI Studio](https://aistudio.google.com/rate-limit). To try a more
capable model, turn on the `MYCA_MODEL` line in `.env`.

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
