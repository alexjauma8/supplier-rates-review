# Supplier rates review

A small demo that turns supplier rate emails into structured data, with a person approving every price before it is saved.

**All suppliers, emails and prices here are invented.**

## The problem

In travel, suppliers send new rates by email, each in their own format. Copying them by hand is slow, and small details such as "VAT not included" are easy to miss.

## How it works

```mermaid
flowchart LR
    A[Supplier email] --> B[Extract fields]
    B --> C{Anything missing?}
    C -- Yes --> D[Ask the supplier]
    C -- No --> E{Person approves?}
    E -- Yes --> F[(SQLite database)]
    E -- No --> G[Nothing saved]
```

- **Extract:** simple rules in demo mode, or Claude through its API.
- **Check:** missing details are flagged, never guessed.
- **Calculate:** VAT is added in code, not by the AI.
- **Approve:** nothing is saved without a person saying yes.

## Try it

Needs Python 3.9 or later, with nothing else to install.

```bash
python rates_review.py
python -m unittest
```

To let Claude read the emails, set `ANTHROPIC_API_KEY` and run `python rates_review.py --claude`.

## Limits and next steps

- The automated test for Claude mode uses a made-up reply, not a live API call.
- It handles one rate per email. Seasons and group sizes would come next.
- Emails are read from a folder. A real version would connect to a shared inbox.

## About

I'm Alejandro, a tourism product manager who designs AI workflows. I built this demo with Claude to show the approach I use: let AI do the reading, keep the calculations in code, and leave decisions to people.
