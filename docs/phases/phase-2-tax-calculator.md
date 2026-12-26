# Phase 2: Tax calculator

**Goal:** MyCA calculates income tax under the old and new regimes and explains, in simple
words, which one costs less.

## Steps

- [ ] Choose which year to support first, and collect its rules from official sources
- [ ] Turn text answers such as "about 6 lakh" into exact numbers, confirmed by the user
- [ ] Write the calculator as ordinary Python, with no model involved
- [ ] Test it against worked examples and the calculator on the income tax website
- [ ] Give it to the model as a second tool

## Watch out for

- **The law has changed.** The Income-tax Act, 2025
  [applies from 1 April 2026](https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026).
  Check which Act covers the chosen year before writing any rule.
- **Keep rules apart from code.** Store the rates by year, with a link to the source, so a
  new year means new data and not new logic.
- **Money needs exact arithmetic.** Use whole rupees or `Decimal`, not `float`.
- **Say what isn't covered.** If someone has income the calculator can't handle, it should
  say so and not give a wrong total.

## Done when

The totals match the official calculator on a set of test cases, including amounts just
below, at and just above each limit.
