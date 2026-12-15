"""Missed the 9 AM Call? Best One-Line Excuse Wins (cap 120).

Judge: one-line excuse actually sendable, believable this morning,
joke lands unexplained, tight wording, dodges alarm/traffic stock.

Eight candidates drafted and judged:
1. "Sorry, I was punctual to the wrong meeting link and gave my
   update to three very polite strangers." - Punctual yet absent;
   believable, self-owning, strangers are the sting. Strong.
2. "I was on at 9, muted and nodding, then realised I was nodding
   at the calendar invite." - Fresh, but nodding at an invite
   stretches belief a little.
3. "My laptop updated at 8:59 and rebooted like it was applying
   for my job." - Believable, update excuse is common.
4. "I joined at 9 sharp and asked an empty room if everyone could
   see my screen." - Real pain, punch arrives early.
5. "My cat walked across the keyboard and declined the call with
   great confidence." - Cute, cat excuses are crowded.
6. "I was dressed, caffeinated, and waiting in last Tuesday's
   meeting." - Good twist, slightly confusing.
7. "The 9 AM call and I were both online; we simply chose
   different links." - Dry, too abstract.
8. "Sorry, my headset paired with the TV and I attended the news
   instead." - Vivid, less plausible.

Pick: candidate 1. It proves effort (punctual, gave the update)
while confessing total failure, and the polite strangers make the
sender look worse the longer you picture it. No alarm, no traffic.

Revision note: first draft ended 'to some very polite strangers' -
vague. Edit below gives them a number and a reaction, which is
where the embarrassment lives.
"""

import os

LINE = (
    "Sorry, I was punctual to the wrong meeting link and gave "
    "my update to three very polite strangers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
