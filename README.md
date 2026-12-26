# CRUMBCAST 09 — THE LAST BROADCAST

A fictional bakery-shop television mystery for Cookies CTF (Web category).

## Deploy on Render
1. Upload this folder to a GitHub repository.
2. In Render, create a **New Web Service** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Add environment variable `CTF_FLAG` with your private flag, for example `cookies{your_private_answer}`.
6. Add `SESSION_SECRET` with a long random value (or let Render generate it).
7. Deploy and test the homepage and flag checker.

## Organizer notes
- Keep the `CTF_FLAG` value private. Never commit it to GitHub or place it in HTML/JavaScript.
- The challenge is a multi-record deduction puzzle: players must correlate broadcast captions, tray/shelf orientation, lamp state, clock drift, and receipt reliability.
- Before releasing, solve-test the intended path yourself and tune the clues so the intended answer is unambiguous.
- No public web challenge can be made impossible for AI to assist with. This design avoids exposing the flag directly in page source, but solvers can still use AI to reason about clues. For stronger event integrity, use per-team instances or rotate challenge data and flags.

## Routes
- `/` television screen and flag checker
- `/broadcast` broadcast captions
- `/menu` tray and shelf records
- `/maintenance` oven service log
- `/receipts` ticket archive
