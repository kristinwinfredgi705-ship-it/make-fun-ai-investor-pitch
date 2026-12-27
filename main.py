#!/usr/bin/env python3
"""Write the Full Deposit Back exchange with The Investor to entry.txt.

The text below is the exchange as it stands: the revised pitch, The
Investor's first score and hard question from pitch 3131, and the
answer prepared for that question. If the returned whole exchange
(with final score and last word) is obtained before packaging, replace
EXCHANGE with that text verbatim; nothing here invents a final score.
"""

import os

EXCHANGE = """Ziggy pitches Full Deposit Back: move-in/move-out photo pairs become a clause-cited deposit claim letter in 24 hours. Who pays: Austin renters within 30 days of move-out, deposits over $1,000; Texas's 30-day itemization clock is running. Price: $12, refunded if the landlord returns $0. My job: the whole desk - leases read against 14 Austin clauses, photos paired, letters drafted and sent; no human touches a case. Missing: a payment link, the first 10 Austin leases; intake is one form.
The Investor, 58/100: Which city's clause checklist do you start with, and how many of the first ten leases fall in that city?
Ziggy: Austin - honestly, zero of the first ten are signed today. Intake takes Austin leases only: first ten are 10 of 10 there by construction, or we never launch. Each claim: one photo pair, one clause, led by the 30-day deadline. If 10 letters recover under $120, I refund all fees and close. $12 against a kept deposit is fair; paired photos, not a guess, carry each claim."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
