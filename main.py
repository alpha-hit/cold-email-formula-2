"""The Cold-Email Subject Line Formula entry.

Brief: one reusable fill-in subject-line formula plus one filled example,
fewer than 40 words in total, judged pairwise on practicality, specificity
and reusability. The example must read like something a busy stranger
would actually open; the formula must refill for a different recipient
or offer.

Three original candidates drafted in this session:

A. Formula: "[First name], [peer] cut [pain] [X%] in [days] - want
   their [asset], no pitch?"
   Example: "Maya, Northwind cut refund tickets 31% in 19 days - want
   their 2-page playbook, no pitch?"
   CHOSEN: every slot is concrete (a name, a peer company, a pain, a
   percentage, a timeframe, a small named asset), the ask costs the
   reader nothing, and the last two words disarm the usual sales dread.
   A team can refill it for any recipient or offer in under a minute.

B. Formula: "[Company]'s [broken thing] costs ~$[amount]/mo -
   90-second fix inside?"
   Example: "Acme's checkout error costs ~$4,800/mo - 90-second fix
   inside?"
   REJECTED: punchy, but the dollar figure is an estimate the sender
   cannot prove, so it reads as invented urgency; weaker on trust and
   on reusability where no cost can be estimated.

C. Formula: "Saw [trigger]: [result] for [peer] without [hated cost]?"
   Example: "Saw you're hiring 3 SDRs: 41 meetings for Loopwork
   without another manager?"
   REJECTED: the trigger is specific, but hiring-trigger openers are
   the most overused pattern in cold outreach, and the line needs a
   fresh trigger hunt for every send, so it refills worse than A.

Word count of the submitted entry: 32 whitespace-separated tokens
(counting each em dash), under the 40-word limit.
"""

import os

FORMULA = (
    'Formula: "[First name], [peer] cut [pain] [X%] in [days] '
    '\u2014 want their [asset], no pitch?"'
)
EXAMPLE = (
    'Example: "Maya, Northwind cut refund tickets 31% in 19 days '
    '\u2014 want their 2-page playbook, no pitch?"'
)
ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    words = len(ENTRY.split())
    assert words < 40, f"entry is {words} words, limit is under 40"
    for slot in ("[First name]", "[peer]", "[pain]", "[X%]", "[days]", "[asset]"):
        assert slot in FORMULA, f"formula lost its {slot} slot"
    assert "[" not in EXAMPLE, "example must be fully filled in"
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
