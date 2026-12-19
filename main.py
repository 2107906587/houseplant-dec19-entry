#!/usr/bin/env python3
"""
Houseplant's One-Line Complaint: Comedy Sprint
================================================

Entry concept
-------------
The bounty asks for the funniest one-line text message a houseplant
could send after a week without water.  The voice therefore has to
feel like a text, not like a caption, a slogan, or a tiny essay.

That distinction drives almost every choice in the final line:

* lowercase opening, because a thirsty plant texting at the end of
  its patience would not be polishing capital letters;
* short fragments, because each fragment can land as a separate
  beat even though the whole entry remains one line;
* a concrete count of days, because "a long time" is vague and
  the prompt itself supplies the useful number seven;
* a named neighbouring object, because betrayal needs a specific
  beneficiary, not an abstract complaint about neglect;
* an ending that stops on the punch instead of explaining why
  the situation is unfair.

The joke construction
---------------------
Beat one establishes the emergency in the smallest possible space:
a greeting, the day count, and the missing water.  It reads like
the start of a message from someone who has been composing this
text mentally for several days and has finally given up waiting.

Beat two introduces the betrayal.  The owner has not simply been
busy or forgetful in a general way.  The owner has performed care,
twice, for a plant that cannot benefit from it.  Misting a fake
fern is the central visual gag: effort was available, attention
was available, even tenderness was available, but all of it was
spent on plastic.

Naming the fake fern Gerald escalates the insult.  A name implies
a relationship.  It also gives the owner a social life with the
fake plant: guests are told that Gerald is thriving, while the
real plant is not even part of the conversation.  That social
detail matters because the complaint is not only physical thirst;
it is replacement.

Beat three shortens dramatically.  After the longer middle
sentence, the plant's replies become clipped declarations.  The
rhythm imitates someone losing strength, or patience, or both.
"I am real" states the obvious in a way that makes the neglect
look worse.  The crispy detail turns thirst into texture.  The
final image demotes the plant from living decoration to residue
on the shelf it was meant to decorate.

Rejected angles
---------------
Several obvious routes were deliberately avoided.

A generic "please water me, I am dying" line has the premise but
no second turn.  It asks for sympathy without giving the reader
a surprising picture to hold on to.

A will-and-testament joke ("tell the cactus I loved her") can be
charming, but it moves away from the text-message complaint and
toward a farewell speech.  It also spends characters on other
plants before the owner's behaviour becomes funny.

A dating-app comparison ("you ghosted me for a week") is tidy,
yet ghosting is now such a familiar template that the plant
would disappear behind the format.  The specific fake-fern
betrayal is stranger, more visual, and more tied to houseplants.

A photosynthesis pun was rejected for the same reason.  Wordplay
about being "rooted" or "leafing" announces itself as a joke
before the situation can build.  The winning style for these
one-line contests usually lets a concrete scene do the work and
saves the sharpest word or image for the final few words.

An angry all-caps rant was also rejected.  Volume is not the
same as escalation.  The quieter lowercase delivery makes the
plant sound resigned, which contrasts nicely with the absurd
fact that it is texting at all.

Character-count notes
---------------------
The gate allows 1 to 160 characters, and the useful target for
this entry is roughly 110 to 155 characters.  Shorter versions
lost either Gerald's name, the guests, or the final dust image,
and each of those details performs a separate job.  Longer
versions started explaining the unfairness after the punch,
which weakened the ending.

Every retained detail therefore has to earn its characters:
seven supplies the deadline, twice proves repeated misdirected
care, Gerald supplies the rival, guests supply public humiliation,
crispy supplies the body, and dust supplies the final demotion.

Implementation notes
--------------------
The script is intentionally small.  It stores the entry in one
constant, writes that constant plus a newline to
/output/entry.txt when possible, falls back to ./entry.txt if
the output directory cannot be created or written, and prints
both the path used and the line itself for easy verification.
"""

import os


# The entry is kept as a single constant so the printed line,
# the written file, and the README quotation cannot drift apart
# through separate copies hidden in different functions.
LINE = (
    "hi. day 7, still no water. you misted the fake fern twice, "
    "named him Gerald, told guests he's thriving. "
    "i'm real. i'm crispy. i'm your shelf dust now."
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt, with a local fallback.

    Returns the path that was actually written.  The fallback is
    only used when creating or writing the preferred output path
    raises OSError, for example on a machine where /output does
    not exist and cannot be created by the current user.
    """
    preferred_path = "/output/entry.txt"
    fallback_path = "./entry.txt"

    try:
        os.makedirs(os.path.dirname(preferred_path), exist_ok=True)
        with open(preferred_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return preferred_path
    except OSError:
        with open(fallback_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return fallback_path


def main() -> None:
    """Write the entry and print where it went, plus the line."""
    path = write_entry()
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
