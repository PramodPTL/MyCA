# Phase 5: Full app

**Goal:** People can use MyCA in a browser, with their own account.

## Steps

- [ ] Backend in Python that uses the same agent loop
- [ ] Database for users, conversations and answers
- [ ] Simple web chat that works well on a phone
- [ ] Sign-in, and a way to delete all your data
- [ ] A spending limit per user, because the paid service charges for every message

## Watch out for

- The API key stays on the backend and never reaches the browser.
- Test that one user can never see another user's answers.
- Work through the list in [data and privacy](../architecture/data-and-privacy.md) before
  inviting real users.

## Still to decide

Which web framework, database and hosting to use.

## Done when

Two test users can sign in, chat, come back later to their own answers, and delete them.
