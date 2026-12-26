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
or the automatic function calling in Google's library.

## 4. Claude as the model (replaced by decision 8)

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

## 8. Gemini instead of Claude

**Why:** The owner wants to learn without paying, and the Claude API is paid. Google lists
several Gemini models as [free of charge](https://aistudio.google.com/docs/pricing).

**Model:** `gemini-3.5-flash-lite` is the default because each message takes one or more
requests, so the daily limit matters. Google shows your own limits only in
[AI Studio](https://aistudio.google.com/rate-limit). In September 2026 one developer
[measured](https://dev.to/romeroyang/geminis-free-tier-measured-20-requests-a-day-and-google-no-longer-publishes-the-number-4gf2)
500 requests a day for this model and 20 for the larger Flash models. `MYCA_MODEL` in
`.env` switches model.

**The cost:** Google may use and read free tier content, so only made-up details are safe.

**Think again:** If the interviews are poor, try `gemini-4-hydrogen`. Before real people use
MyCA, move to a paid service with suitable data terms.
