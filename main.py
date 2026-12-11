#!/usr/bin/env python3
"""One-line excuse entry: "It Works on My Machine: One Line Excuse".

Draft variants (14+), each judged against the brief in order: (1) excuse
after "it works on my machine" failing everywhere else, (2) humour in one
read, (3) exact thing that differed, (4) exact hour / person watching,
(5) relatable after a green local test. Length alone does not count.

 1. FEATURE_WORKS=1 lives only in my undocumented .env; Priya found out at
    9:04, live, when the CEO asked why the button had vanished.
 2. My browser still serves March's build from cache; the CEO got April's
    at 9:04 and asked why Checkout had become a 404.
 3. I click Pay once, like a monk; Finance double-clicked at 14:37 and
    bought the same server rack twice.
 4. My laptop thinks it is still Tuesday in Jakarta; production hit
    midnight UTC and logged the CEO out mid-demo at 07:00.
 5. The "database" is final_FINAL2.csv on my Desktop, which production
    never got; at 9:04 the CEO asked if the spinner was our new logo.
 6. Half the links point at localhost:3000; the client found that at
    10:15, from her office, one click into the demo.
 7. Logo.PNG loads on my Mac; Linux wanted logo.png, and the intern
    discovered our invisible branding at 8:30.
 8. My machine has 64 GB of RAM and sorts the spreadsheet by brute force;
    production has 512 MB and a new relationship with the OOM killer.
 9. My node_modules dates from 2023 and contains one package nobody can
    name; a clean install at 11:11 removed the magic and the login page.
10. The admin account exists only in my seed data; support met the empty
    production database at 13:13, with a customer on the line.
11. The invoice font is installed only on my laptop; finance opened it at
    16:40 and every total had become a row of apologetic boxes.
12. The API allowlists my office VPN address; the CEO tried it from the
    airport at 6:05 and production treated her as a burglar.
13. My cron job ran once; daylight saving made production run payroll
    twice, and HR noticed at 9:00 on payday.
14. The API key lives in my shell history, not the vault; the deploy at
    23:58 authenticated as nobody, very securely.
15. The feature flag is on for user 42, which is me; QA, user 43, met the
    old homepage at 9:30 and filed a bug against my optimism.
16. Then ship my laptop: it is the only server that passed, and it already
    has the stickers for the job.

Pairwise reasoning:
- 16 (ship my laptop) is a known gag with no differing thing, hour, or
  watcher: loses criterion 3/4 to almost everything. Cut first.
- 8, 11, 14 are specific but the punchline needs a beat (OOM killer,
  boxes, "as nobody"): lose criterion 2 to 2, 3, 5.
- 6, 7, 10, 12, 13 are relatable war stories, yet each reads like a bug
  report; 3 and 5 get a laugh in the same breath as the confession.
- 4 (timezone) and 1 (undocumented env var) name brief-listed culprits,
  so they beat generic lines on criterion 3, but both premises are the
  ones every entrant reaches for; 2 (cache) has the same crowding risk.
- 3 (double click, "like a monk") is the funniest verb, but it blames the
  user rather than confessing what differed on my machine, weakening
  criterion 1/5 against 5.
- 5 vs 1: 1 is safer and more canonical; 5 has the concrete image
  (final_FINAL2.csv on the Desktop), an exact hour, the CEO watching, and
  a one-read punchline (spinner as new logo). Specific image + twist
  beats the canonical premise, so 5 is the current pick, to be tightened
  further if a revision can add a brief-named culprit without crowding it.

Revision after first self-test (163 chars, gate OK): criterion 3 lists
"an undocumented env var" by name, so merge variant 1's culprit into 5
instead of choosing between them -- FEATURE_WORKS=1 in my undocumented
.env points at final_FINAL2.csv on my Desktop. That keeps the concrete
image and logo punchline, names a brief-listed differing thing outright,
and the env var's name is itself the confession every reader recognises
(criterion 5). Risk is crowding; the clause stays one breath long.

Second revision (176 chars, gate OK): "at 9:04 the CEO asked" leaves the
scene implicit. Adding "mid-demo" costs 10 chars, stays under the 195
target, and makes criterion 4's watcher concrete -- the failure happens
in front of the one person it must not happen in front of, which is also
the relatable sting of criterion 5. No other word earns its bytes, so
this is the final line.
"""

import argparse
import hashlib
import os
import re
import sys
import tempfile

LINE = (
    "It works on my machine because FEATURE_WORKS=1 in my undocumented "
    ".env points at final_FINAL2.csv on my Desktop; at 9:04, mid-demo, "
    "the CEO asked if production's spinner was our new logo."
)
DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest):
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as f:
        f.write(LINE.encode("utf-8"))  # no trailing newline


def check(dest):
    with open(dest, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # gate: UTF-8
    assert 1 <= len(text) <= 200, "gate: 1-200 chars"
    assert text.strip(), "gate: not only white space"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert text == LINE, "re-read from disk matches LINE"
    # Judge criteria, as far as they can be checked mechanically:
    assert text.startswith("It works on my machine because"), "criterion 1: excuse"
    assert "undocumented" in text and ".env" in text, "criterion 3: env var"
    assert "final_FINAL2.csv" in text and "Desktop" in text, "criterion 3: exact thing"
    assert re.search(r"\b\d{1,2}:\d{2}\b", text), "criterion 4: exact hour"
    assert "CEO" in text, "criterion 4: exact person watching"
    assert 60 <= len(text) <= 195, "skill target length 60-195"
    print("chars:", len(text))
    print("bytes:", len(raw))
    print("sha256:", hashlib.sha256(raw).hexdigest())
    print("line:", text)
    print("self-test: OK")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dest", default=None,
                        help="output path (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write, re-read from disk, and verify gate + criteria")
    args = parser.parse_args(argv)
    if args.self_test:
        dest = args.dest
        if dest is None:
            fd, dest = tempfile.mkstemp(prefix="entry-", suffix=".txt")
            os.close(fd)
        write_entry(dest)
        check(dest)
    else:
        write_entry(args.dest or DEFAULT_DEST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
