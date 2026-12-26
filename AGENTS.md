# Instructions for AI coding agents

MyCA is a chartered accountant agent for individuals and small businesses in India.
The user should never need to know tax jargon. The project is also how its owner, a
computer science student who knows Python and Java, is learning agentic AI.

`CLAUDE.md` only imports this file, so edit instructions here.

## Read first

- `docs/phases/README.md`: which phase is current. Build only that phase.
- `docs/intent/`: what MyCA is for and what it must not do.
- `docs/architecture/`: how it works and why it was built that way.

## Commands

```bash
pip install -r requirements-dev.txt   # everything, including pytest
python chat.py                        # run the chat (needs a Gemini API key, uses the free daily limit)
python -m pytest                      # run the tests (free, no API key)
```

## Code rules

- Write for someone new to agents. Prefer plain functions, and comment on why, not what.
- Call the model API directly. Don't add an agent framework or a new dependency
  without asking the owner.
- Gemini calls go through `client.interactions` (the Interactions API). Google calls the
  older `generate_content` legacy, so don't mix the two.
- Tests use a fake model. They must never call the real API.

## Product rules

- The model talks and Python calculates. Never let the model do tax arithmetic.
- Don't write a tax rate, limit, form number or due date from memory. Take it from an
  official source, and record the link and the year it applies to beside it.
- Text shown to users has no unexplained jargon. See `docs/glossary.md`.
- Never ask for or store PAN, Aadhaar, GST or bank account numbers, passwords or OTPs.
- The Gemini free tier is for made-up data only. See `docs/architecture/data-and-privacy.md`.

## Safety

- This repository is public. Never commit `.env`, API keys, `my_answers.json`, or a
  real person's documents. Use made-up data in tests and examples.

## When you finish a change

- Update the status and checkboxes in `docs/phases/` if they changed.
- Add an entry to `docs/architecture/decisions.md` for any choice that is hard to undo.
