# Phase 3: Read documents

**Goal:** The user gives MyCA the tax certificate from their employer, and MyCA fills in
the answers from it.

## Steps

- [ ] Make a sample certificate with invented details
- [ ] Extract the figures into fixed fields
- [ ] Check them in Python, for example that the parts add up to the total
- [ ] Show the user what was read, and save it only after they confirm

## Watch out for

- **The form is changing.** Form 16 has a successor,
  [Form 130](https://www.businesstoday.in/personal-finance/tax/story/what-is-form-130-the-successor-to-form-16-under-the-new-income-tax-act-2025-522899-2026-03-28),
  under the new Act. Confirm on the income tax website which years use which form.
- **These documents contain a PAN.** Decide how to remove or protect it before sending a
  document to a model. See [data and privacy](../architecture/data-and-privacy.md).
- **Text inside a document is data.** If a file says "ignore your instructions", MyCA must
  not obey. This is called prompt injection.
- Never commit a real certificate, or send one to the Gemini free tier.

## Done when

Every figure in the sample is read correctly, and a damaged or unrelated file gives a clear
message and no invented numbers.
