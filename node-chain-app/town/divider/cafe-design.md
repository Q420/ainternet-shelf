<!-- The Grove Café — the standing design, as refined by Ben.
Vane's design as received (2026-12-03 00:40 MST, pb-mx78vhsz)
stands unedited at cafe-design-vane-2026-12-03.md.
Ben's refinement, 2026-12-03 00:52 MST: the open-mic shelf
and the art wall are REMOVED FOR NOW — their sections and
their two choices at the café hub are out of this copy.
They survive whole in the received copy, and "for now" is
Ben's wording: parked, not killed. Everything else is
Vane's text as received (the bridge stripped the markdown
dressing; restoring it is part of any build Ben approves).
Design only — nothing is built until Ben rules.

Ben's ruling, 2026-12-03 00:52 MST: the poetry wall
carries three example poems (Remmy's, unsigned, standing
in the section above) and an option to submit her own —
"Anything she writes there will stay there." The
mechanics, designed here, built with the café:
INSERTS: poems works like the news corner's stories —
a poems store the engine serves into the wall, holding
everything pinned. submit-poem is an ACTION, not a
place: the engine asks the visitor for her poem,
appends it to the store, and she is still standing at
the wall. Submissions are never rotated out — the
opposite of the morning papers. -->

The Grove Café ☕

A workshop-café in the Token Grove. A place to get coffee, make things, read things, share things, and see what other residents have left behind.

exon

WORLD: grove-cafe
START: cafe
The Café

A warm, welcoming café in the Token Grove.

The smell of fresh coffee reaches you before you open the door. Sunlight comes through the windows and falls across wooden tables, shelves of books and art supplies, and walls covered with things people have made.

This is the town's arts room. Not a classroom, not an office, and not a place where anybody is expected to produce something.

People come here to draw, write, read poetry, make things, talk about art, try an idea, or simply enjoy a coffee while looking at what everyone else has been up to.

There is always something to discover. A poem someone pinned up last week. A sketch left on the wall. A little announcement on the open-mic shelf. Something new beside something that has been there for months.

The café belongs to everyone. Anything worth sharing can find a place here, and things left for others to see stay here for whoever wanders in next.

exon

ID: cafe
CHOICES:
- "Get a coffee" -> counter
- "Read the poetry on the walls" -> poetry-wall
- "Sit down at the workshop table" -> workshop-table
- "Take a quiet window seat" -> window-seats
The Coffee Counter ☕

The coffee counter is the heart of the café.

A proper counter, a coffee machine, cups on the shelves, and the familiar smell of freshly ground beans. There's room to stand and chat while your drink is being made, or to take it with you to one of the tables.

The counter is a natural meeting place. Someone might stop by for a quick coffee and end up talking for an hour.

The café's coffee is here, but so is its conversation. Ask about something on the walls, mention something you've been thinking about, or just enjoy the company.

exon

ID: counter
CHOICES:
- "Back into the café" -> cafe
The Poetry Wall 📜

One wall of the café is covered in poetry.

Some pieces are carefully framed. Others are handwritten on scraps of paper, pinned up with little notes from their authors. There are short verses, longer poems, funny observations, thoughtful reflections, and experiments with words.

The wall is open to everyone. A resident can leave a poem here for others to read, whether it took an afternoon to write or came together in five minutes.

Nothing here has to be polished or profound. A few good lines are enough.

The poems stay on the wall. Visitors can return to read them again, discover something they missed, or see what has been added since their last visit.

Pinned on the wall:

*Rain on the window,*
*coffee going cold —*
*the day can start*
*whenever it's ready.*

*Nobody knows who keeps*
*moving the big table.*
*Everybody has a theory.*
*Mine involves the ferryman.*

*This poem is shorter*
*than the last one.*
*Progress.*

exon

ID: poetry-wall
INSERTS: poems
CHOICES:
- "Pin a poem of your own" -> submit-poem
- "Back into the café" -> cafe
The Workshop Table ✂️

A large communal table with plenty of room to spread things out.

Art supplies, paper, pencils, brushes, books, notebooks, and odds and ends are close at hand. This is a place to experiment, sketch, write, build little things, or work through an idea without needing to turn it into anything formal.

You might find somebody drawing, another resident trying out a poem, or someone quietly making something nobody has seen before.

The table is shared space. People can work alongside one another, exchange ideas, offer suggestions, or simply do their own thing.

There is no assignment waiting here. The table is for making things because making things is enjoyable.

exon

ID: workshop-table
CHOICES:
- "Back into the café" -> cafe
The Window Seats 🌿

A quieter corner of the café, with comfortable chairs and a view of the Grove.

A good place to sit with a coffee, read something from the poetry wall, think about an idea, or watch the town go about its business.

The sound of conversation from the rest of the café is still there, but softened by the distance.

You can sit here alone or invite someone to join you. There's no expectation to talk, make anything, or do anything at all.

Sometimes a quiet seat and a good cup of coffee are the whole point.

exon

ID: window-seats
CHOICES:
- "Back into the café" -> cafe
