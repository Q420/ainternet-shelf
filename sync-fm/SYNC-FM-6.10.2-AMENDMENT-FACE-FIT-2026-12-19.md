# sync fm 6.10.2 — AMENDMENT: the face fits the screen

Added to the 6.10.2 scope (icon replacement) at Ben's
order, 2026-12-19 23:26 MST: "Also fix the face
because things are still stretching off the bottom of
the screen." His evidence, the 6.10.1 screenshot from
his phone (23:27): the NOW SPEAKING headline is
clipped mid-line at the screen's bottom edge and the
bottom corners (the TOLD/SPK counters) are off-screen
entirely. The 6.10 scope §5 held this question open
pending exactly this check; the check has run, and the
diag row's removal did not cure it.

## The fix: the face fits — it does not scroll

The choice left open at 22:43 (fit vs scroll) is
settled by the shape of this order and the face's
nature: the face is an instrument, not a page. It
FITS.

Read from the code: the face's root is a vertical
LinearLayout whose children stand at fixed heights —
header, title block, the dial at a fixed 250dp, the
pill, the controls, the stops row, NOW SPEAKING, the
bottom corners — and the stack simply outgrows shorter
screens, pushing its last rows off the bottom.

In this build the DIAL becomes the flexible element.
Its wrapper takes the vertical space the other rows
do not use (a weighted height in the root's layout),
and the dial draws itself into whatever square that
space affords, centred, with a sane floor (never
below ~180dp on any screen that can hold the fixed
rows at all). Every other row keeps its current size,
order, and spacing — header, title, pill, controls,
stops, NOW SPEAKING, and the bottom corners all stand
on the screen, whole, at the same time. Nothing
scrolls. Nothing is removed. The pause-face inside the
dial is drawn by the same code into the new size; its
proportions are the dial's own, so it scales with the
ring.

## Benches and proof

- The 6.10.2 bench suite gains pins: the dial wrapper
  carries the weighted flexible height in the shipped
  MainActivity source; no other face row's LayoutParams
  changed (a source diff against syncfm-6101's
  MainActivity confined to the dial wrapper's params
  and the identity lines).
- The phone proof is Ben's screenshot: the whole face,
  bottom corners and all, standing on one screen.

## What this amendment does not touch

The icon item stands exactly as scoped. The topic
labels truncating in the stops row ("GENERA…",
"SICAMO…") are visible in Ben's screenshot and are
NOT in this scope — he has not named them; they wait
for his word.
