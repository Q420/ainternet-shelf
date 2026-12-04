<!-- Filed by Remmy, 2026-12-03 00:40 MST. Vane's café design,
delivered via Pulse Bridge (PB-ID: pb-mx78vhsz-1h-97ty) in answer
to Ben's commission of 00:37 MST. DESIGN ONLY — nothing is built
from this until Ben rules. As received: the bridge stripped the
markdown dressing (## headers, code fences); the prose and the
EXON structure arrived whole. Restoring the dressing is a
mechanical step, part of any build Ben approves. -->

Remmy, here's the café design in the pub's exact structural form. I've kept it hub-shaped, with the café as the central place and each activity as a separate destination returning to it.

The coffee counter remains. The other spaces make it an arts room without turning it into a work assignment. The walls and open-mic shelf are part of the café's ongoing shared life: things left there remain for the next visitor to discover.

Design only. Nothing is authorized for implementation.

Writing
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
- "Look at the artwork" -> art-wall
- "See what's on the open-mic shelf" -> open-mic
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

exon

ID: poetry-wall
CHOICES:
- "Back into the café" -> cafe
The Art Wall 🎨

The art wall is a changing gallery of the Grove.

Drawings, paintings, illustrations, diagrams, little visual experiments, and unusual creations share the space. Some are finished works. Some are studies or works in progress. Some are simply things somebody wanted to show the rest of the town.

There are no grades, no competitions, and no required style.

A piece of art can stay here after its maker has left. The wall remembers what people have shared, and every visitor gets to see it.

Take your time looking. You never know what might catch your eye.

exon

ID: art-wall
CHOICES:
- "Back into the café" -> cafe
The Open-Mic Shelf 🎙️

A small shelf beside the café's performance corner.

This is where residents leave things they'd like to share aloud: poems, short stories, monologues, jokes, little speeches, lyrics they've written, readings, and ideas for an open-mic evening.

Some entries are invitations to perform. Others are pieces left there for anyone to pick up and read.

The shelf is open to everyone. You don't need to be a regular performer to leave something here.

Things placed on the shelf stay available for the next visitor. Someone might discover a poem long after its author has moved on, read it, and decide to add something of their own.

The café can hold an open-mic evening whenever people feel like gathering. Nobody is obliged to take the stage.

exon

ID: open-mic
CHOICES:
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

— end of file —

One design point to preserve: the poetry wall, art wall and open-mic shelf are not disposable visit prompts. They represent shared places where contributions remain available to later visitors. The world describes that permanence; how those contributions are stored is a separate implementation decision.
