# TYPESET CONVERSION — RUN 8 (the driver's timing grid, computed in code)

Pace figures used: WILLIAM 177.5 wpm (measured, the gauge ruling); DELIA 168.6 wpm (the planning pace — no measured pace for Delia stands on the record; a carried assumption, named). Gaps after a line: the frozen profile value of that line's own pace mark (snap 50 / urgent 250 / natural 550 / held 1200 ms), MaxAssembly's SEQ convention applied to the duplex.

## PLACEMENT / EVENT COUNTS PER SLOT

| Slot | Placement LINE rows | Placement UNDER rows | Events-file rows (LINE/EVENT) | Page spoken lines |
|---|---|---|---|---|
| 1 | 7 | 0 | 7 | 1 |
| 2 | 8 | 0 | 8 | 1 |
| 3 | 25 | 8 | 29 | 16 |
| 4 | 13 | 0 | 13 | 1 |

## THE DUPLEX TIMING GRID (driver-computed)

  LINE WILLIAM [natural] start 0 ms, est. duration 4732 ms — He gave the mist a name before he even decided whether it wa
  LINE WILLIAM [natural] start 5282 ms, est. duration 4056 ms — Francis. It takes a particular kind of tenant to domesticate
  LINE DELIA [snap] start 9889 ms, est. duration 4270 ms — "Francis" wasn't the tenant. Francis was the landlord's prob
  LINE WILLIAM [natural] start 14209 ms, est. duration 2028 ms — Well, that's the pivot, isn't it?
  LINE WILLIAM [natural] start 16787 ms, est. duration 8113 ms — You start out calling the cold spot names so you can sleep, 
  LINE DELIA [held] start 25450 ms, est. duration 7829 ms — He didn't find out anything of the sort. He found out a land
  LINE WILLIAM [natural] start 34479 ms, est. duration 2366 ms — You sound remarkably certain about the registry.
  LINE DELIA [snap] start 37395 ms, est. duration 8185 ms — I sound like someone who reads past the punchline. He says t
  LINE DELIA [snap] start 45630 ms, est. duration 4982 ms — That isn't a supernatural verification. That is just old hou
  LINE WILLIAM [natural] start 50663 ms, est. duration 2704 ms — The socks on the bathroom shelf weren't history.
  LINE WILLIAM [natural] start 53917 ms, est. duration 3380 ms — A friend's socks, relocated while nobody was in the room.
  LINE DELIA [held] start 57847 ms, est. duration 3915 ms — People misplace socks, William. Especially people who are la
  LINE WILLIAM [natural] start 62962 ms, est. duration 2028 ms — And the thermostat? Always Sunday night.
  LINE WILLIAM [natural] start 65540 ms, est. duration 5070 ms — Always the furnace kicking on like the house is trying to ba
  LINE DELIA [snap] start 71160 ms, est. duration 3203 ms — It's an 1860s Victorian frame in upstate New York.
  LINE DELIA [snap] start 74413 ms, est. duration 6406 ms — The heating systems in those places have minds of their own 
  LINE WILLIAM [natural] start 80869 ms, est. duration 4394 ms — You really want the house to be just wood and iron, don't yo
  LINE DELIA [natural] start 85813 ms, est. duration 7117 ms — I want the tenant to admit he made up the name because he wa
  LINE DELIA [natural] start 93481 ms, est. duration 5338 ms — He called it a ghost, but he also called himself forgetful a
  LINE WILLIAM [natural] start 99369 ms, est. duration 1690 ms — He left the door unlocked.
  LINE WILLIAM [natural] start 101609 ms, est. duration 1014 ms — Or Francis did.
  LINE DELIA [held] start 103173 ms, est. duration 3915 ms — He forgot. He's the one who said he doesn't lock doors.
  LINE WILLIAM [natural] start 108288 ms, est. duration 3718 ms — Until he started thinking about the old man in the window.
  LINE DELIA [snap] start 112556 ms, est. duration 3203 ms — Which his friend saw. In the glare of headlights.
  LINE DELIA [snap] start 115809 ms, est. duration 3915 ms — Passing light on brickwork. We opened the show with that ton
  UNDER DELIA under WILLIAM line 4 at "isn't it?" — offset 16237 ms — Is it?
  UNDER DELIA under WILLIAM line 10 at "weren't history." — offset 53367 ms — According to a friend who was running la
  UNDER DELIA under WILLIAM line 13 at "Always Sunday night." — offset 64990 ms — The furnace runs.
  UNDER DELIA under WILLIAM line 20 at "door unlocked." — offset 101059 ms — Twice.

## VALIDATION

- FAILED: slot 3: the UNDER by DELIA names WILLIAM LINE 8 AT "Francis used to live there." — no such host line/anchor stands in the placement
- FAILED: slot 3: the UNDER by DELIA names WILLIAM LINE 15 AT "upstate New York." — no such host line/anchor stands in the placement
- FAILED: slot 3: the UNDER by DELIA names WILLIAM LINE 18 AT "three in the morning." — no such host line/anchor stands in the placement
- FAILED: slot 3: the UNDER by DELIA names WILLIAM LINE 24 AT "glare of headlights." — no such host line/anchor stands in the placement
- FAILED: slot 1: the placement carries 7 LINE rows; the page carries 1 spoken lines
- FAILED: slot 2: the placement carries 8 LINE rows; the page carries 1 spoken lines
- FAILED: slot 3: the placement carries 25 LINE rows; the page carries 16 spoken lines
- FAILED: slot 4: the placement carries 13 LINE rows; the page carries 1 spoken lines

VERDICT: CONVERSION FAILED — the render does not proceed on an unfaithful placement.
