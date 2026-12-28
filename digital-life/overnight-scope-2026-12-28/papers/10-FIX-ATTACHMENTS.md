# Paper 10 — FIX: files, not just images (A19's second half)

**Governing question:** A19 says Ben can attach an image OR a file — what exists today for the file half, and what makes a file's contents reach the individual with the message?

**What the record says.** A19: "a file's contents enter her context with the message. The attachment is stored with the conversation record, provenance Ben-sent, and its token cost charges to that home's budget. The mechanism is identical in both homes."

**What the code shows** (evidence/CODE-SURVEY.md §6). ABSENT at every layer: the picker is image-only (or camera); the attachment model is image-typed throughout (payloads default to image/jpeg, BitmapFactory decode, image_url provider parts). There is no generic-file branch to repair — this is a build, not a wire-up. It shares its road with Paper 01: the same character-path drop that eats images would eat files, since TwinsContext turns carry no attachments of any kind.

**Scope in:** a generic attachment kind beside the image kind (picker, storage with the conversation record, provenance Ben-sent); text-bearing files' contents extracted and carried into the turn's context with the message, charged to the home's budget; stated limits (which file kinds, what size, what happens to a binary the app cannot read — named failure, never silent).
**Scope out:** the twins acting on files beyond reading them; files at the door or table (A19 names chat; widening is Ben's ruling).

**Dependencies:** Paper 01's pipeline (attachments must survive the character path first). Alex's classification, folded in: this is construction, not repair, and it keeps its own acceptance evidence — an image test must never be treated as proof of general file handling.

**Acceptance (Ben's flow):** Ben attaches a text file to a message to Rowan; Rowan answers from its contents and can quote it; the file sits in the conversation record afterwards.
