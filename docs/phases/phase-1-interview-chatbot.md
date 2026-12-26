# Phase 1: Interview chatbot

**Goal:** MyCA interviews someone in plain language and keeps track of the answers.

## Included

- [x] Chat in the terminal
- [x] Plain-language system prompt, one question at a time
- [x] `save_answer` tool, with checks on what the model sends
- [x] Answers kept between runs
- [x] Tests with a fake model
- [x] Runs on the free tier of the Gemini API
- [ ] Try it with a real API key and improve the prompt

## Not included

Tax calculations, documents, GST rules, a website and voice.

## Done when

Try these three made-up people with the real model:

1. Only a salary, 9 lakh a year, pays rent
2. A clothes shop that also sells online to other states
3. A freelancer who doesn't know their exact income

For each one, check that MyCA:

- asks one simple question at a time, and skips what doesn't apply
- notes correct answers (type `answers` to see them)
- checks whether an unclear amount is monthly or yearly
- refuses to quote a tax rate when asked

## Try it yourself

- Add a field to `FIELDS` in `answers.py`, and see MyCA start asking about it.
- Change the tone in `SYSTEM_PROMPT` and compare the conversation.
- Print `messages` at the end of a chat to see exactly what the model receives.
