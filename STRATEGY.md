# Strategy: A Poem for the Last Message You Never Sent

## The poem

Eight lines. One scene: 2 a.m., a thumb hovering over the send button, a
message written and never sent. The speaker confesses something real, deletes
it, and replaces it with the safest possible sentence — "Hope you're doing
well." — and that polite sentence, not the confession, is the last thing the
two of them ever say.

## Why it should win pairwise judging

- **A concrete scene, not an abstraction.** The poem opens with a time
  (2 a.m.), a body (a thumb), and an action (hovering over send). A judge
  comparing two poems can picture this one in a second; nothing needs to be
  explained.
- **A real choice with a cost.** The speaker does not merely feel regret;
  they choose the safe message over the true one. The tension is between two
  specific texts — the confession and the replacement — and the reader feels
  the weight of the swap.
- **A twist in the last line.** The banal replacement message, not the
  unsent confession, becomes the final exchange. The poem's emotional turn
  lands exactly where a short poem needs it to: at the end, reframing
  everything before it.
- **Restraint.** Eight lines, no ornament, no adjectives doing the work that
  the situation already does. Every line earns its place; nothing is
  decoration.

## How the program works

`main.py` is deterministic: it writes the poem verbatim to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and exits 0. The output was verified
byte-identical over three runs. No network, no randomness, no dependencies
beyond the standard library.
