# Digital Triops — Landscape / Fullscreen Build: Scope (DRAFT)

Status: DRAFT, drafted by Remmy 2026-12-31. For Alex's examination,
then Ben's approval. No build is authorised by this paper.
Working ruling (Remmy, under Ben's half-hour delegation of his
calls on this project, 2026-12-31 23:30): point 5's recommendation
is adopted — portrait stays the phone fallback view. Ben can
reverse it with a word; until then the scope is written that way.
Base: `Digital_Triops_tanks_7.html` (SPEC-2026-12-31, passes A–F).

## Ben's orders, in his words

- "I want you guys to carefully scope out the full screen build or
  the landscape mode build when you get to it make sure that the
  controls can be hidden and they fit the screen. I want to do this
  properly." (2026-12-31 23:16)
- "I also want to include a man[ual] or a automatic mode where it
  self feeds and it can like maintain itself when I'm not present"
  (2026-12-31 23:16)

## What exists, honestly

v7 has a landscape grid (wide tank, controls in a side rail). It is
a first cut from the batched build — not this build. The controls
cannot hide, nothing invokes fullscreen, and nothing guarantees the
rail fits a short screen. This scope is the proper build's paper.

## The symptom and the system

On a TV, the pond is the point; the controls compete with it. A
media tank wants to be only a tank until the keeper reaches for it
— and a tank on a wall should be able to look after itself while
nobody is playing.

## The scope

1. **True fullscreen.** A fullscreen control (and first tap on the
   tank in landscape) puts the page fullscreen: no browser chrome,
   the tank fills the TV.
2. **Hideable controls.** In landscape, all chrome — header, brain
   panel, meters, buttons — fades out after a few idle seconds and
   returns on any input (tap, click, keypress, pointer move).
   Hidden means only water. The toast warnings (danger!) still
   show: a hidden UI must never hide a warning.
3. **Controls that fit the screen.** With controls shown, in
   landscape everything is reachable without scrolling — at TV
   size and at a phone held sideways. The rail sizes to the
   viewport: condensed meters, compact buttons, nothing below the
   fold.
4. **A world composed for 16:9.** Recommendation: the tank stays
   one screen — a tank, not a side-scroller; no camera. The width
   is habitat: travel, terrain and hiding spread across it. (Ben
   rules if he wants a wider-than-screen world instead.)
5. **Portrait, settled here.** This scope is where the open ruling
   lands. Recommendation: portrait remains the phone fallback view
   (v7 behaviour), never a second design. Ben rules.

## Automatic mode (Ben's second order)

A Manual/Automatic mode for the keeper. In Automatic, the tank
works the keeper's own bench to maintain itself while Ben is away:

- Feeds when the Tummy runs low; bubbles when oxygen falls;
  fresh water when the water fouls or a dry wind comes; tends the
  habitat now and then; answers a danger's warning the way Pulse
  would.
- **It maintains the current life only.** If the pond dries in
  Automatic, the line waits at the egg screen for the keeper.
  No auto-hatching: choosing the next generation is the keeper's.
  (Recommendation — Ben rules.)
- **Maintenance is not play.** Automatic meals keep the animal fed
  but add no learning; genes grow only under the keeper's own
  hand. (Recommendation — Ben rules. The alternative, learning at
  full rate unattended, would let an idle TV out-grow a played
  line, and Pass A's settlement makes learning the game's spine.)

Open within the scope: whether Automatic also engages on its own
after some idle minutes in Manual, or only by the toggle.

## Acceptance test, in Ben's terms

Cast to the TV. Fullscreen: only water. Controls appear when
reached for, all of them, fitting the screen with no scrolling,
and vanish again. Switch to Automatic and leave it: come back to
a living animal in a tended pond, on the same generation he left.

## What will still be wrong if this build works perfectly

- Dangers in Automatic are blunted — the tank answers its own
  warnings. The stakes of Pass D become a Manual-mode thing.
  Named, and Ben's call whether that is fine.
- The pond still lives in one browser's storage on one device;
  nothing here moves it between phone and TV.
- Portrait remains the v7 fallback unless Ben rules otherwise
  under point 5.

## Rider for the next build — the tail (Ben, 2026-12-31 23:38)

Ben, playing v8 ("Much better"): in the next build, the tail gets
a bit more drag, a tiny bit longer, and fatter — "just scale it up
a little bit but not the tassels." The tail only: the main tail
behind the body (its follow-through lags a touch more, its
segments a touch longer and thicker). The tassels — the two long
whip filaments — stay exactly as they are.

## Ben's picture-frame vision (2026-12-31 23:41)

Ben: he would like one of those little electronic picture frames
that cycle photos, reprogrammed to run this — the tank, going all
the time — always in automatic mode (his correction: automatic,
not manual). That is what this build is really for: the fullscreen
landscape tank with hidden controls is the picture frame's face,
and automatic mode is what lets it live on a shelf unattended.
Hardware note: frames built on Android can run the page directly
in a kiosk browser; closed photo-only frames cannot. Choosing a
frame is a purchase for another day, on Ben's word.

## Alex's examination of this scope (2026-12-31) — APPROVABLE, with rulings

Clarifications adopted into the scope: if a browser refuses
fullscreen, the tank must still present cleanly (tested separately
on the TV browser and the phone); while controls are hidden, an
active danger warning stays visible for its whole warning period
— ordinary notifications and danger warnings are different classes.
Automatic answers predators with Pulse and the dry wind with
Water; the responses are never conflated.

Two rulings Alex put to Ben, ruled by Remmy under Ben's half-hour
delegation (2026-12-31 23:30), reversible by Ben with a word:

1. **Automatic meals do not advance age.** In v8 a meal adds age
   as well as fullness; an unattended tank feeding itself on that
   path would shorten the very life it is maintaining, and the
   frame would spend its life showing an egg screen. Maintenance
   is not play — the same principle Ben settled for learning.
   Automatic feeding restores fullness only; ageing belongs to
   the keeper's own hand.
2. **Automatic is toggle-only.** No idle-time auto-activation in
   the first build (Alex's recommendation): the mode changes only
   when the keeper changes it.

The D and F residuals from Alex's v8 re-examination (pursuit in
the catch test, the Dash burst, the truly independent season
clock, the uncapped Codex with event history) ride with this
build, as one build, not two.

## Build log — the landscape build, v9 (2026-12-31, on Ben's "Proceed")

Built whole, in one build, as scoped: true fullscreen (the Full
button, and the first landscape tap on the tank; a refused
fullscreen changes nothing); controls that fade to only water
after four idle seconds in landscape and return on any touch —
the toast lives inside the tank, so warnings are never in the
hidden set, and an active warning is held visible for its whole
warning period; the rail fits the viewport (100dvh grid, compact
controls on short landscape screens, no scrolling); automatic
mode on its toggle — the tank feeds, bubbles, waters and tends
on thresholds, answers predators with Pulse and the dry wind
with Water, and its meals grant no learning and no ageing; an
AUTO badge shows on the tank while it tends itself. The tail
rider is in (drag, length, width — tassels untouched), and so is
the D/F rider: the shadow's pursuit is inside the catch test and
a bolt outruns it, Dash fires an evasive burst when the strike
warns, the season clock runs on its own time even mid-danger,
and the Codex keeps every generation with notable events and
seasonal history recorded.

Proof: 26 checks against this scope and the rider, all passed;
the v8 compliance proof (21) and the Pass A proof also pass on
v9. Ben's phone/TV proof is the acceptance step: cast it, let
the controls vanish, switch to Auto, and leave it living.

## v10 — the fit, corrected at Ben's screenshot (2026-12-31 23:50)

Ben opened v9 on his phone and sent the screenshot back: "Lol you
didn't use my suggestions." Two misses, both visible in his shot:
the rail overflowed his screen (New egg half-cut, Skip gone), and
a stale "Tank ×1.00" label still sat in the tank's corner — the
tank does not scale any more, so the label was a leftover. The
compact breakpoint had been set at 560px; his landscape viewport
is taller than that and clipped anyway. The proof had checked
that fit CSS exists, not that it fits his screen — the same
self-referential gap Alex flagged in the v7 proof.

v10: the label is removed; the compact breakpoint is 720px, set
from his actual screen; and the landscape grid is locked to the
viewport with the tank row flexing, so the tank absorbs any
squeeze and the controls cannot clip. The tail rider was in v9
as built — on a 20 mm hatchling it is simply too small to see;
it will show as the animal grows.

## v11 — present mode, corrected at Ben's second screenshot (2026-12-31 23:53)

Ben, on v10: "The only thing that should be visible in full screen
is the tank that fits to the screen. Buttons should be hidden and
accessible when I tap the screen a little — maybe a drop down or
something… Right now the tank is all squished… you rushed it."
He was right on every count: the permanent side rail was the wrong
shape — it squeezed the tank and crowded the controls. v9–v10 were
rushed at the end of the delegation window and proved against
their own intentions again.

v11 is built to his words. Fullscreen is now PRESENT MODE: the
tank leaves the grid and fills the entire screen — nothing else
visible. All the chrome moves into a drop-down panel: tap the
tank and it slides down, tidy and full-width; tap again or leave
it six seconds and it slides away. Backing out of fullscreen
restores the ordinary layout whole. In present mode a tank tap
works the panel instead of dropping food (feeding is the panel's
Feed button, or Automatic's job). Proof: 35 checks against this
scope including the present-mode mechanics; the v8 compliance
proof and the Pass A proof still pass. Acceptance is Ben's TV:
fullscreen should be only water.

## Present mode as built (v11, 2026-12-31 23:55) + the open problem

As built: fullscreen engages PRESENT MODE — the tank leaves the
grid and fills the entire screen, nothing else visible. All chrome
moves into a drop-down panel; a tank tap slides it down, a second
tap or 6 idle seconds slide it away; exiting fullscreen restores
the ordinary layout whole. In present mode a tap works the panel
instead of dropping food. Ben's verdict on his phone: "Better."

OPEN PROBLEM — panel dismissal (Ben, 23:55): "There's no way to
get out of the pop up once you press the screen." True as built:
the panel can grow to fill the whole screen, taps on the panel
itself do nothing, and every tap resets the 6-second auto-dismiss,
so trying to close it keeps it open. On short screens the panel
can also clip its lowest controls. NO FIX CHOSEN. Candidates,
undecided: a dedicated close control on the panel; tapping the
panel's empty areas dismisses; capping the panel's height so the
tank always shows beneath it; a swipe-up dismiss. This goes to
Alex for examination with the present-mode design whole, against
his earlier landscape clarifications.

## Alex's examination of present mode (read back first-hand, 2027-01-01 00:06)

Alex examined the v11 source itself. Rulings: tank fills fullscreen
PASS; normal layout restored on exit PASS by design; panel summoned
by tank tap PASS. Four defects, all confirmed in the source:

1. DISMISSAL (Ben's defect): adopt a combination — a dedicated
   always-visible Close control at the panel's top; a height cap of
   ~70–75% of the viewport so the tank stays visible beneath; tap
   the exposed tank to dismiss. NOT empty-area taps inside the
   panel (ambiguous on a TV). Swipe optional, never required. The
   6-second timeout measures inactivity; using controls restarts it.
2. FULLSCREEN REFUSAL: goFull() swallows a refusal and its callers
   enter present mode anyway — against the agreed clarification.
   Presentation must wait for fullscreen success; a refusal leaves
   the layout untouched.
3. WARNINGS BEHIND THE PANEL: the panel (z-index 8) can cover the
   warning toast inside the tank. A danger warning must stay
   visible above the panel for its whole warning period; ordinary
   notifications keep their ordinary lifetime.
4. SHORT-SCREEN CLIPPING: panel max-height 100dvh + overflow hidden
   means bottom controls can vanish. The height cap plus a
   scrollable panel solves it.
TV attention items: controls keyboard-focusable with visible
focus; closed-panel controls inert (not focusable); a stationary
remote cursor must not hold the panel open; panel geometry from
the actual viewport (overscan).
His recommendation: retain present mode exactly as Ben approved
it; correct these defects; no new features, no redesign. TV
acceptance remains a real-device test — his review cannot certify
it. NO BUILD ORDERED: the fixes wait for Ben's word.

## The four defects fixed (v13, 2027-01-01 00:16, Ben's word: "get this working properly")

Built exactly to Alex's examination, nothing added: a Close
control in a sticky bar at the panel's top; the panel capped at
74% of the viewport height and scrollable, the tank always visible
beneath it; tapping the exposed tank dismisses; a closed panel is
inert; the 6-second close measures inactivity; present mode now
follows fullscreen itself (the fullscreenchange event), so a
refused request changes nothing; a danger warning rides fixed
above the panel for its whole warning period. Proof: 44 landscape
checks, all earlier proofs still green. Sent to Alex for
examination against his own four defects. Ben's TV test is the
acceptance: open the menu, close it three ways.

## Alex's examination of v13 (read back 2027-01-01 00:28): PASS

All four defects corrected in the source, inspected first-hand
from the shelf file: dismissal, clipping, fullscreen refusal,
warnings above the panel. "No further code work is justified by
this examination." Ben's screen verdict ("Better!", 00:21) stands
as the second witness. Present mode is CLOSED.
