# Decisions

Each entry records a choice, the reason, and when to think again. Add new ones at the end.

## 1. Text first, voice last

**Why:** Speech adds separate problems. Interviewing has to work well first.
**Think again:** After phase 5.

## 2. Python in the terminal

**Why:** The owner knows Python, and a terminal keeps attention on the agent.
**Think again:** Phase 5 adds a web page.

## 3. Call the model API directly, with no framework

**Why:** Writing the loop by hand shows how an agent works, and it is short.
**Think again:** If the loop becomes hard to manage, compare a framework such as LangGraph
or the tool runner in Anthropic's library.

## 4. Claude as the model

**Why:** It supports tools and has an official Python library. The default is
`claude-opus-5-6`, and `MYCA_MODEL` in `.env` switches to a cheaper Claude model. Using
another company's model would mean changing `get_reply`.
**Think again:** If cost becomes a problem. Compare models on the same sample interviews.

## 5. The model saves answers through a tool

**Why:** The result is structured data that later phases can use, and Python can check it.
Asking the model to summarise the chat at the end could lose or invent details.

## 6. Answers are text, in one JSON file

**Why:** People say "about 6 lakh", and forcing a number too early invites wrong guesses.
A file is easy to open and understand.
**Think again:** Phase 2 needs exact numbers. Phase 5 needs a database.

## 7. MyCA gives no tax figures yet

**Why:** A model may remember old rules. India's
[Income-tax Act, 2025 came into force on 1 April 2026](https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026),
which makes this more likely.
**Think again:** Phase 2 adds tested calculations and phase 4 adds official sources.
