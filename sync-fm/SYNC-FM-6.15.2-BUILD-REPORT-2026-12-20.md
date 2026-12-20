# SYNC FM 6.15.2 · THE PLAY ROAD, THE CORRECTION — BUILD REPORT

Built 2026-12-20 by the builder, on Remmy's dispatch.
Authority: Ben's tap of 2026-12-20 14:26 ("Build the
correction — fix the card 04 header"), his order of
the same minute that the history cause be found
first (done — the register machinery is unchanged
from the last working version; the history gap is
the per-package all-files grant, which needs no
code), and his "Proceed" of 14:42. This build is
ONLY the header fault.

## The fault

A section's status line — card 04's reads "49
stories told · shelf not linked", built by
refreshHistoryMeta from the register and shelf
metas — sat in the card header's row at weight 1,
beside the wide letter-spaced (0.2) mono title in
SetupDrawer.addSection. The status got a sliver of
width, wrapped a character at a time down the
right edge, and the header row grew to fit its
dozens of one-letter lines. On Ben's phone the
card rendered as a tall empty slab, the title
floating at its vertical centre, the register and
diagnostics hidden behind the swollen header. The
register and diagnostics themselves were never
broken — only the header's layout.

## The fix

SetupDrawer.addSection, and nowhere else in the
drawer: the header is now a vertical stack of two
lines. Row one is the title row — the title at the
left, the fold mark at the right (carried there by
a spacer), exactly as the header stood. Row two is
the section's status line on its own full-width
line beneath the title row, in its standing small
DIM style (11sp, DIM), wrapping as words over as
many lines as it needs — in practice one or two.
Every section's header takes the same shape, the
mechanism being shared, so no card's summary can
swell its header again. The status's content and
its refresh paths (setSummary, refreshHistoryMeta
and friends) are untouched — only where the status
sits changed. One styling consequence of the move,
named: the status no longer carries its old
right-edge gravity; on its own line it reads from
the left, like every other line in the drawer. The
Section class's javadoc phrase describing the old
arrangement was corrected to match, in the same
file. Section machinery, view builders, card
bodies, copy and tokens are otherwise the 6151
drawer's, byte for byte.

## The deliverable

- APK: `apk/builds/sync-fm-6.15.2.apk`
- Bytes: **71,307,185**
- MD5: **`e0e81a3b9a3dd075d4ffca3b43a14b2f`**
- Package `ca.mrnight.syncfm56`, versionCode 49,
  versionName 6.15.2, launcher label "sync fm
  6.15.2" (aapt2 badging, read back from the APK).
- Signed with the line's keystore (signer SHA-256
  497a1704…7dd, verified by apksigner read-back).
- Ben's keys ride inside as
  `assets/embedded-keys.txt` — presence and size
  only: 142 bytes, verified in the APK listing.
  Never opened, copied, printed, or quoted.
- Tree: `apk/syncfm-6152` (copied from
  syncfm-6151; the 6151 tree was never edited).

## Changed files (6151 → 6152, the whole list)

- `SetupDrawer.java` — the fix (addSection's
  header stack), the Section javadoc phrase, and
  the drawer build label ("SF 6.15.2 · THE PLAY
  ROAD · BUILD 6.15.2 · VERSION 6.15.2").
- `VideoLayer.java` — one line: ORIGIN is now
  https://ca.mrnight.syncfm56/.
- `PlaybackService.java` — one line: the
  hold-music cache name is airport_lounge_56.mp3.
- Nothing else. The face asset is byte-identical
  to 6.15.1's.

## Benches

Suite `bench-6.15.2-2026-12-20` (the 6.15.1 suite
carried onto the new tree): **1183 PASS, 0 FAIL**
(6.15.1 baseline 1182; delta +1, named):

- FaceliftBench §6 (REWORKED, under its header):
  the identity pins read 6.15.2 — the drawer's
  build line and pair, airport_lounge_56.
- VideoLayerBench §2 (REWORKED, under its
  header): the ORIGIN pin is the syncfm56 origin.
- PlayRoadBench §8 (+1 pin, NEW): the section
  meta stands in its own full-width line beneath
  the title row — the title and fold mark added
  to the title row, the meta added to the header
  at MATCH_PARENT width, and the old weight-1
  seat (with its left margin) absent. The pin
  that would have caught this fault.

## Named gaps

- None in scope. The header's proof on Ben's
  phone — card 04 opening with its summary on one
  or two clean lines and the register and
  diagnostics standing readable beneath — is his
  acceptance, as ever; the benches prove the
  mechanism, not the device.
- Standing items this build does not touch, by
  its scope: the history's per-package grant
  behaviour (Ben's grant on the new install is
  what carries the book over — no code), the
  produceChunk exception hazard (unfixed by
  ruling; the indicator makes a stall visible),
  and the day programme (none exists; a design
  sitting of its own).
