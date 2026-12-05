# Strategy: What Your Rice Cooker Has Been Waiting to Say

## The line

> Twelve years on this counter, and you still measure the water with your finger like it's a prayer. It's a guess. It's always been a guess.

139 characters including the trailing newline (138 without), inside the 1–140 gate.

## Why this line

The judge weighs, in order: (1) the machine's own voice after years of
watching, (2) a real laugh, (3) one small specific detail the machine
would have noticed night after night, (4) the turn saved for the last
few words, (5) clean read-aloud with no padding.

- **Voice:** "Twelve years on this counter" plants the speaker as the
  appliance itself, not the owner. "still" carries the long memory.
- **Specific detail:** measuring the water with a finger is the one
  ritual every rice-cooker household knows — the knuckle-dip test the
  owner performs at every single cook, which only the cooker on the
  counter sees up close, night after night.
- **Turn at the end:** "like it's a prayer" sets up reverence, then
  "It's a guess. It's always been a guess." punctures it in the last
  few words — the ambush, not the announcement.
- **Laugh:** the joke lands because it is true and a little rude: the
  solemn ritual was never a measurement at all, and the machine is the
  only witness willing to say so.
- **Clean:** every word pulls weight; nothing is there to pad the line
  to length.

## Alternatives considered and rejected

- Lid-peeking ("you open my lid mid-steam to check on me") — specific,
  but the punchline is a complaint, not a revelation; weaker turn.
- Keep-warm / takeout ("I've kept your rice warm for four hours while
  you ordered takeout") — funny situation, but the voice is a
  grievance, and the detail is about one evening, not a nightly ritual.
- Generic appliance jokes ("I only have one job", "at least I never
  burn the rice") — recycled, no specific observation, no turn.

## Program

`main.py` writes the fixed line deterministically to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates the
1–140 character gate, uses only the Python standard library, and makes
no network calls.
