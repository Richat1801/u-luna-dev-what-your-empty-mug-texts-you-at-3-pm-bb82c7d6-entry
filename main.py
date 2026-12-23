#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM - make.fun entry.

Writes one short text message, in the first person, from an empty desk
mug to its drinker at 3 PM, begging for an afternoon refill, to
/output/entry.txt. Gate: UTF-8, 1-160 characters, not only whitespace.

Judge criteria (most important first), from the published brief:
  1. Clearly a text from the empty mug at 3 PM begging for a refill.
  2. The joke lands: a comedic twist that pays off by the last word.
  3. Distinct mug voice, not a generic joke about coffee.
  4. Every word earns its place inside the 160-character cap.
  5. Clean, everyday, recognisable slow-afternoon humour.
Plus the brief's tie-break flavour: a note slipped across the desk
beats strained wordplay.

Candidate bank, each scored /10 against the five criteria above
(brief / twist / voice / tightness / everyday), in that order:

  A. "hi. it's me, your mug. empty since 11. you've had three meetings,
     two snacks and one big sigh. i've had dust. refill?"
     9/7/8/8/9 - lovely inventory joke, but "dust" is a soft payoff and
     the 3 PM anchor is missing.
  B. "3pm check-in: you're rereading the same email, i'm holding air,
     and only one of us can fix both problems. fill me."
     9/8/7/9/9 - neat shared-problem twist; voice is more narrator
     than mug, and "fill me" is blunter than begging.
  C. "it's 3pm and i'm still empty, which means that last sip at 11
     was our goodbye and nobody told me. refill, or at least break up
     properly."
     9/8/9/7/8 - strong relationship voice, slightly long tail.
  D. "i held your morning together. it's 3pm, i'm empty, and you're
     blinking like a loading screen. return the favour: refill."
     9/8/8/9/9 - "loading screen" is vivid; the favour framing is a
     touch transactional rather than a text you'd actually get.
  E. "day 47 of being 'just about to refill you.' it's 3pm. i'm empty,
     you're yawning at a spreadsheet. we both know the cure."
     8/7/8/8/9 - good diary voice; "the cure" asks the reader to
     finish the joke instead of landing it.
  F. "3pm. you've checked your phone 40 times and me zero. i'm empty,
     not decorative. coffee, please, before you nap on the keyboard."
     9/7/8/8/9 - jealous-of-the-phone is relatable; two jokes compete
     (decorative / keyboard nap) instead of one clean payoff.
  G. "it's 3pm. i'm empty, you're on your third 'quick question' from
     dave, and neither of us is paid enough for this. coffee?"
     9/8/7/8/9 - Dave is funny and specific, but he steals focus from
     the mug, and the refill ask arrives as an afterthought.
  H. "please stop lifting me hopefully. it's 3pm, i'm as empty as your
     4pm meeting is pointless. refill me and we'll both survive it."
     9/7/8/7/8 - the hopeful lift is the best observed detail in the
     bank; the meeting comparison dilutes it.
  I. "you keep picking me up, seeing i'm empty, and putting me back
     down like i'll have changed. it's 3pm. i haven't. refill me."
     9/9/9/8/10 - keeps H's observed behaviour, drops the competing
     joke, and "i haven't" is a deadpan beat only the mug can say.

Revisions of the winner (I):
  Rev 1 - make it read like an actual text, not a caption: open with
     a lowercase "hi, your desk mug." so the sender is identified in
     the first three words (criterion 1) and the register is texting,
     and move "3pm / i'm empty" up front where the brief wants it.
  Rev 2 - sharpen the twist and the last word: "like i'll have
     changed" becomes the more specific, more absurd "hoping i'd
     refilled myself", "three times" makes the hopeful lifting a
     counted, recognisable habit, and "that's your job." gives the
     mug a dry, put-upon voice before the final one-word beg,
     "refill?" - so the payoff and the ask land on the last word
     (criteria 2 and 3) at 139 of 160 characters (criterion 4).

Final line (139 characters):
  hi, your desk mug. it's 3pm, i'm empty, and you've picked me up
  three times hoping i'd refilled myself. i haven't. that's your
  job. refill?
"""

from pathlib import Path

FINAL = (
    "hi, your desk mug. it's 3pm, i'm empty, and you've picked me up "
    "three times hoping i'd refilled myself. i haven't. that's your "
    "job. refill?"
)


def main() -> None:
    assert FINAL.strip(), "entry must not be only whitespace"
    assert 1 <= len(FINAL) <= 160, f"entry is {len(FINAL)} characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(FINAL, encoding="utf-8")


if __name__ == "__main__":
    main()
