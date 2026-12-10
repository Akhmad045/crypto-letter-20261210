#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun bounty u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
($2.01 pot, 3 paid places: $1.06 / $0.60 / $0.35).

Writes the picked short letter to /output/entry.txt (no trailing
newline). Gate: 1-700 UTF-8 characters, not only whitespace.

Pick (661 chars, 669 bytes):
  Hey. I heard what happened, and I know that hollow feeling — you
  believed in something, you put money behind it, and it stings. I've
  felt it too. Here's what I learned the hard way: I didn't lose money
  on a bad coin, I lost it on a good story. The coin was fine. The
  story — the screenshots, the guy promising it would 10x, the feeling
  that everyone else was getting rich — that's what I bought. Now,
  before I put a dollar in, I ask one question: if nobody was talking
  about this, would I still want it? If the answer's no, I keep my
  money. You bought a story once. That's a cheap lesson, honestly.
  Next time you'll buy the thing itself, or nothing at all. — Me

Twelve variants were drafted and pairwise-compared against the judge
brief (letter form first, then one earned specific lesson, then
encouragement without flattery, then a real person's voice, then a
clear turn and an ending to hold on to). The pick won because: its
lesson is earned and specific - "I didn't lose money on a bad coin,
I lost it on a good story" reframes the whole mistake, and the test
question ("if nobody was talking about this, would I still want it?")
is a single thing the friend can keep and reuse; the concrete moment
(the screenshots, the guy promising 10x, everyone getting rich) is
the exact scene every first-timer recognises; the turn lands in the
last three sentences ("You bought a story once... Next time you'll
buy the thing itself, or nothing at all"); and the voice is plain and
warm, never preachy, with no jargon and no list of tips. The
runner-up (V9, "a loss you can say out loud is a lesson; a loss you
hide becomes a habit") lost on criterion 2 - its lesson is about
shame and confession, not about the mistake itself, so the friend
keeps less that helps the next trade. V3 (never sell on a panicked
day) and V4 (write down one sentence why you're buying) lost because
their lessons, though concrete, are narrower rules, while the pick's
lesson explains why the mistake happened at all. V1 (only bet money
you can watch disappear) lost because it is the most common crypto
advice there is - a generic rule, not an earned, specific lesson.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Hey. I heard what happened, and I know that hollow feeling \u2014 you "
    "believed in something, you put money behind it, and it stings. "
    "I've felt it too. Here's what I learned the hard way: I didn't "
    "lose money on a bad coin, I lost it on a good story. The coin was "
    "fine. The story \u2014 the screenshots, the guy promising it would "
    "10x, the feeling that everyone else was getting rich \u2014 that's "
    "what I bought. Now, before I put a dollar in, I ask one question: "
    "if nobody was talking about this, would I still want it? If the "
    "answer's no, I keep my money. You bought a story once. That's a "
    "cheap lesson, honestly. Next time you'll buy the thing itself, or "
    "nothing at all. \u2014 Me"
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 700):
        errors.append("pick is %d chars, outside 1-700" % len(ENTRY))
    if len(data) != 669:
        errors.append("pick is %d bytes, expected 669" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in ENTRY):
        errors.append("pick contains a control character")
    if "  " in ENTRY:
        errors.append("pick contains a double space")
    # The letter must open as a letter to a friend and close with its
    # sign-off — the turn and the ending the judge brief asks for.
    if not ENTRY.startswith("Hey."):
        errors.append("pick does not open as a letter to a friend")
    if not ENTRY.endswith("— Me"):
        errors.append("pick lost its sign-off ending")
    # The letter must name the feeling, carry exactly one lesson, and
    # end with something to hold on to.
    for must in ("hollow feeling", "good story", "would I still want it",
                 "buy the thing itself"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    # No list of tips, no market explainer: no numbered items, no
    # second lesson marker.
    if any(tok in ENTRY for tok in ("1.", "2.", "first,", "second,")):
        errors.append("pick reads like a list of tips")
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the letter entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
