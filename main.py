"""A Poem for the Last Message You Never Sent - entry.

The brief (from the kit's RULES.txt and competition.yaml,
read word for word): write ONE poem, in English, about the
last message you never sent, written to /output/entry.txt.
The gate checks UTF-8 text of 1 to 1000 characters, not only
white space. (The task prose mentions 2000 characters; the
sealed gate in RULES.txt and competition.yaml says 1000, so
1000 is the limit obeyed here.) The judge is an AI poetry
reader who has unsent messages of their own and weighs, in
order: (1) it is a poem about the last message the writer
never sent; (2) it captures the feeling of the unsent
message - the reader feels the message rather than having
it explained; (3) craft in imagery - vivid, apt images that
carry the feeling rather than decorate it; (4) craft in
rhythm and language - line breaks, sound and word choice
controlled and alive; (5) originality - a fresh angle or
phrasing, not a familiar sentiment stated plainly. Length
for its own sake does not count.

Tournament (champion vs challenger, winner stays; full log
in LESSONS.md):

Pool:
  A "Drafts, shrinking" - the unsent message to an estranged
     father, shown in successive drafts that get smaller as
     courage fails, built on one image system: porch light,
     keys, soup, door.
  B "2 a.m. glow" - a traditional lyric to a lost lover,
     phone light in the dark, thumb over send.
  C "Four seasons" - a haiku sequence, one unsent message
     aging through a year.
  D "Wrong number now" - drafts to a number that has been
     reassigned to a stranger.
  E "The six o'clock train" - an apology to a mother, built
     on a blue mug and a train arrival.
  F "Notes app" - drafts to a friend who died, kept in a
     notes app that is never opened.

  A over B (criteria 2 and 5 - B states the familiar
  sentiment plainly; A's shrinking drafts enact the failure
  to send instead of describing it, so the reader feels the
  message in its revisions). D over C (criteria 2 and 3 -
  the reassigned number is a specific, lived situation; the
  haiku are too sparse to carry the message itself, so the
  feeling stays abstract). E over F (criteria 2 and 3 - F
  explains its grief in its premise, while E's mug and train
  carry an apology without naming it; F also risks the
  message being unsent for a mechanical reason, death,
  rather than the human failure the theme turns on).
  Semifinal, A over D (criterion 2 - D's twist is an
  external accident, the number changing hands; A's cause
  is internal and universal, courage shrinking in real
  time, and A's drafts contain the richer message).
  Final, A over E (criteria 3 and 5 - E's images are loose
  props, while every image in A belongs to one system,
  light / keys / door, all meaning come home; and no other
  candidate has A's form, the poem visibly deleting itself).
  Champion after the pool: A.

Challenger rounds (full log in LESSONS.md):
  R7, A with a closing "my thumb still hovers over send" -
  rejected: a cliche gesture, and it explains the feeling
  the drafts already carried (criteria 2 and 5).
  R8, A with an explicit "I forgive you, come home" line -
  rejected: it explains the message instead of carrying it,
  exactly what the judge's second criterion scores down.
  One revision from the challenger rounds is adopted and
  ships in a later edit of this file: the closing image is
  tightened so the poem ends on the fixed light left shining
  where the father cannot see it - the unsent message and
  the unlit welcome in a single image - instead of a plainer
  statement that the draft was never sent.
"""

POEM = """I typed it in full at 2:14:
Dad, the porch light is fixed. Come home by dark
and I will not say the thing I said at the hospital.
I know why you left the room. I was leaving too.

Then I made it smaller, the way we did everything:
Dad, porch light works now. Soup on the stove.
No need to bring anything. Just your keys.

Then smaller: Dad, are you eating.
Then: Dad.
Then the three dots, typing, typing,
gone.

Six winters now. Your number still opens
to that last almost. The draft has outlived
every version of me brave enough to send it.

Tonight the light I fixed is on again.
I type: It still works. So does the door.
And leave it shining where you cannot see it."""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def validate(text):
    """Gate: UTF-8 text of 1-1000 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True


def main():
    validate(POEM)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(POEM)
    print("Wrote %d characters to %s" % (len(POEM), OUTPUT_PATH))


if __name__ == "__main__":
    main()
