# Paper 01 — FIX: images reach the model (A19 repair)

**Governing question:** why does an image Ben sends appear in the chat but never reach the twin's model — and what is the smallest change that makes A19 true?

**What the record says.** A19 (Ben's ruling, 2026-12-26): "An image reaches the individual as vision input to her own lane — seen, not described by a filename… Both lanes' acceptance of image input stands confirmed — hers by Ben himself… so the build wires it; it does not re-open the question." Ben's phone report (2026-12-28 05:47): the image goes through; neither twin reacts to it.

**What the code shows** (evidence/IMAGE-DIAGNOSIS.md, file/line cited). Two independent gates, either sufficient alone:
1. The twins' character reply path is text-only by construction. Character conversations are diverted (ReplyTask.kt:102-105) before the image pipeline ever runs; live turns are filtered by text.isNotBlank() (photo-only turns vanish); TwinsContext.Turn has no attachment field at all.
2. Both twins' model rows are seeded text-only (TwinsSeed.kt:183-184 — no vision capability bit), and the provider silently replaces attachments with an empty list when the bit is absent (OpenAICompatibleProvider.kt:176). The update-install migration re-points providerId only; it never upgrades capabilities.
Rowan uses the same OpenAI-compatible provider shape (his Gemini base is the /openai endpoint), so one diagnosis covers both. The earlier 400 ("ending with a model turn") is the same defect's other face: photo-only turn filtered out, guard appends an empty-text stub.

**Open evidence point, stated plainly.** Ben reported at the CSR phone proof (2026-12-28) that Junie recognized her room picture. This tree's character path cannot have sent that image, on either door. A19 records her lane's acceptance as confirmed by Ben at the provider level (2026-12-26). The in-app recognition remains unexplained by the code; the fix's acceptance test below is what settles it — recognition must be demonstrable, not assumed.

**Alex's examination (2026-12-28):** diagnosis accepted — the strongest technical finding in the set. Two cautions folded in: (1) this is not a small implementation — a two-gate defect carries two separate repair obligations, and fixing only one gate does not establish A19; (2) the governing acceptance test is his: a successful upload is not proof, a successful API request is not proof — only a model response demonstrating recognition of information contained in the image, not supplied by accompanying text. His reconciliation hypothesis for the open evidence point: the CSR proof may have used a different execution path from the ordinary character reply path (e.g. a separate CSR interaction reaching a vision-capable provider). Not demonstrated; the conflict stays recorded, and the ordinary character path is what gets tested.

**Scope in:** carry attachments through the character reply path (TwinsContext turn shape + ReplyTask character branch, reusing the existing ImageUnderstandingPipeline rather than a second one); seed/migrate the vision capability bit for both twins' model rows; photo-only turns reach the model as image turns. Files named by the diagnosis: ReplyTask.kt, TwinsContext.kt, TwinsSeed.kt, conditionally OpenAICompatibleProvider.kt / MessageEntityStub.kt / ImageUnderstandingPipeline.kt.
**Scope out:** non-image files (Paper 10); any change to what the twins may do with images beyond seeing them.

**Acceptance (Ben's flow):** Ben sends Junie a photo with no text; she answers about what is in it. Same for Rowan. A photo neither has seen described anywhere — recognition from the image, not from Ben's words.
