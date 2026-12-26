# Data and privacy

Money details are personal, and this repository is public.

## What is held today

| Information | Where it is | Leaves your computer? |
|---|---|---|
| Saved answers | `my_answers.json`, as plain unencrypted text | Yes, sent to the model with each message |
| The conversation | In memory, gone when you quit | Yes, sent to the model with each message |
| API key | `.env` | Only to Google, to identify your account |

Delete `my_answers.json` to erase your saved answers from your computer.

## The free tier is for made-up details only

On the free tier, [Google's terms](https://ai.google.dev/gemini-api/terms) say that it uses
what you send to improve its products, that human reviewers may read it, and that you should
not submit "sensitive, confidential, or personal information". Someone's income is personal,
so practise with invented people. `chat.py` prints a reminder each time it starts.

`store=False` in `chat.py` asks Google not to keep the conversation for later use through
the API. It does not change the terms above.

## Rules

- Never ask for PAN, Aadhaar, GST or bank account numbers, passwords or OTPs. The prompt
  tells the model not to save them, but a prompt is not a guarantee, so don't type them.
- `.env` and `my_answers.json` are in `.gitignore`. Check `git status` before each commit.
- If an API key is ever committed, revoke it in Google AI Studio. Deleting the file is
  not enough, because git keeps the history.
- Tests and examples use made-up people and documents.

## To solve before other people use MyCA (phase 5)

- A paid model service whose terms suit personal financial information
- Sign-in, so that people see only their own information
- Encryption, backups, and a way for users to delete everything
- Consent, and the duties under India's Digital Personal Data Protection Act
- Tax documents contain a PAN, so phase 3 must decide how to remove or protect it
