# SPDX-License-Identifier: MIT
"""Write the First $1,000 Playbook entry to /output/entry.txt.

Stdlib only. The plan is a single narrow paid service a newcomer can
actually sell in week one: rewriting product listings for small shops.
"""

import os

ENTRY = (
    "THE FIRST $1,000: fix listings for small shops.\n"
    "Service: rewrite and tidy 10 product listings per shop - titles, "
    "descriptions, photo order, prices checked. Fee $100 per shop; "
    "10 shops = $1,000.\n"
    "Day 1: your agent scans Etsy, eBay and Facebook Marketplace for "
    "shops with blurry photos and one-line descriptions, and lists 50 "
    "candidates.\n"
    "Day 2: the agent drafts a short pitch plus one free rewritten "
    "listing as proof. You send it to 30 shops. Expect 25 silences - "
    "normal.\n"
    "Days 3-4: 3 shops pay $50 upfront by card link or PayPal. The "
    "agent rewrites their listings; you check each one and send it.\n"
    "Days 5-6: deliver, collect the other $50 per shop, and ask each "
    "happy shop for one referral.\n"
    "Day 7: referrals and follow-ups close 7 more shops at $100. "
    "Total: $300 + $700 = $1,000.\n"
    "Start-up cost: $0. Card fees ~3% (~$30). First step today: pick "
    "one shop, rewrite one listing free."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars, must be 1-900"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
