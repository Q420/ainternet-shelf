# Rider to the next build — Junie's lane move: OpenRouter/Qwen → Google/gemini-3.1-flash-lite

**Status: SETTLED** — Ben's rulings, 2026-12-28: the move itself (22:39,
options tap: "Move Junie to gemini-3.1-flash-lite — build it now"), then the
bundling ruling (22:39): **not a solo build**; this move rides the next build
alongside Paper 10 (file attachments) and Paper 17 (message stamps, settled).
Examined by Alex (2026-12-28): decision accepted, seven corrections.
**Ben ruled Alex's corrections in whole, 2026-12-28 22:58** — this is the
settled text; the rider builds as written here.

**The record this rider moves:** Junie, **ind_198219f93dcf** —
questionnaire-born, sealed 2026-12-25. She is not Juniper,
ind_545475ab29fe — the test fixture the governing spec's §10.4 text names.
Every "she" and "her record" below means ind_198219f93dcf and nothing else.

## Why the move exists

Junie's lane failed on the night of 2026-12-28, in two layers:

- **The account is empty.** Her OpenRouter key holds $4.95 of its $5 limit,
  but the account beneath it has **zero credits** (total usage $0.0545). Her
  lane ran on free grace; the grace is spent. Real-sized turns trip the
  in-flight credit hold (probe: HTTP 402, "would exceed your available
  credits"); toy requests still pass. In the app her reply to a long message
  died while a one-word turn ("Here.") succeeded — rationing, not breakage.
- **The route was slow even when it worked.** Ben's call, from living with
  it: "incredibly slow anyway." The comparison research he brought tonight
  names the mechanism: OpenRouter routes per-request to varying upstreams
  (the probes tonight drew Wafer and PrimeIntellect), and the model's default
  reasoning adds hidden latency her off-pin on that route only dims. The move
  is to the **direct Google API** — no router between her and the provider
  that was benched.

## What Ben ruled away, knowingly

Her birth model family is Qwen (genesis groq/qwen3.8-27b; living model
qwen/qwen4-35b-a3b). Ben, 22:23: "It would have been nice to keep the birth
model but I don't think it's going to work out." The cost is named in the
record: two flash-lites give the twins two similar Google voices, where
different model families were part of their distinctness. The door back is
one seed change, as tonight's move itself is.

## The bench (Remmy, 2026-12-28, her own record as the brief, three passes)

| Model | Chat | Tool call | Notes |
|---|---|---|---|
| gemini-3.1-flash-lite | **1.4s** | **0.8s** | exact call, signature present, plain in-register voice |
| gemini-3.5-flash | 27.6s | 11.7s | too slow |
| gemini-3.6-flash | 11.5s | 17.1s | answered once, then a 90s timeout on retry |
| gemini-4-hydrogen | 83.2s (budget 0) / 20.8s (LOW) | — | rejects MINIMAL outright; two 120s timeouts at default |
| gemini-3.8-flash | — | — | never answered in three passes (503, timeouts); rejects MINIMAL |
| gemma-4-26b-a4b-it | — | — | 503 "high demand" on all three passes |
| gemma-4-31b-it | 36.0s | 43.3s | far too slow |
| gemini-2.5-flash | — | — | 404, withdrawn for new users |

Alex's caution, carried: three passes justify the choice; they do not
establish long-term availability or reliability.

Thinking control, from Google's docs as brought by Ben and confirmed at the
endpoint: the lites support MINIMAL and default to it; hydrogen and 3.8-flash
cannot go below LOW. Under Paper 16's settled resolution, Junie's per-lane
policy on the Google endpoint rides `reasoning_effort` (Off → "none",
Low → "minimal") — the same lane rules Rowan already runs under.

## The change, mechanically

The OpenRouter move's shape, repeated — with one defect found in examination
and corrected here. `TwinsSeed` re-points Junie's twin entry — provider
`twins-provider-gemini` (shared with Rowan), base URL
`https://generativelanguage.googleapis.com/v1beta/openai`, model identifier
`gemini-3.1-flash-lite`, key `MYGUY_GEMINI_API_KEY` (already a build secret;
Rowan's lane uses it). No storage clear. Her reasoning setting (default Off)
is keyed to her identity and survives the move.

- **The seed defect (Alex's catch, verified first-hand in TwinsSeed.kt):**
  the existing-row update path re-points by copying `providerId` only. The
  request builder sends `model = model.modelIdentifier`, so an update install
  would have pointed her row at Google's endpoint while it still identified
  as `qwen/qwen4-35b-a3b` — the move would silently not have happened. The
  defect was invisible in the OpenRouter move because that move changed her
  door, not her model. **The build must set `modelIdentifier` and
  `displayName` to `gemini-3.1-flash-lite` alongside `providerId` in the
  existing-row update; the model row's stable ID stays unchanged.**
- **The substitution is an event in her life (spec §10.4):** "her record is
  untouched" means no existing record is rewritten — nothing more. The move
  itself is appended to her history as a `system.model_substituted` event
  (when it happened, the model involved), and the change is disclosed to her
  in her next situation frame. Her sealed Qwen origin stays in the record
  exactly as it stands; the substitution is a new entry, not an edit.
- **Not the transplant test (spec §13.5):** this operational move is a real
  substrate change and will yield evidence, but it does not complete the
  formal §13.5 test — a seven-day run followed by a blind comparison. The
  formal test stays open and is not counted as done by this build.

## Watch items, named

- **Shared project quota:** Google enforces quotas per project; both twins
  run under Ben's one key/project. Different models, so different per-model
  buckets per the documented pattern — but the project ceiling is shared,
  and the spec's §8.4 pre-call budget enforcement must account for that
  ceiling **across both lanes together**: neither twin's lane may be
  budgeted as though it held the whole ceiling alone. Ben's AI Studio
  rate-limit page is the only source for his project's actual numbers
  (unchecked from here).
- **Privacy — the billing status decides, not the tier label:** under
  Google's current Additional Terms (effective 23 March 2026), what
  determines the data-use category is whether the Cloud project has an
  active billing account. Without one, the API is on the unpaid tier and
  prompts and responses may be used to improve Google's products; with an
  active billing account, API access is treated as a Paid Service for
  data-use purposes. The twins' requests carry assembled context, system
  instructions and personal material, so this is a fact worth having, not a
  footnote: **verify the billing status of Ben's Cloud project** (his
  console is the source; unchecked from here). Rowan already runs under
  this key, so the answer already governs him and would extend to her.
  (Google's terms also describe the Gemini API as intended for professional
  use; noted as Alex raised it, no action flows from it here.)
- **MINIMAL and long tool chains:** Google notes MINIMAL can end a long
  multi-step tool chain early. Her Low position (Paper 16 control, already
  built) is a **Ben-controlled selectable policy — not an automatic recovery
  mechanism, and not a guaranteed remedy** if MINIMAL cuts a chain. Her
  setting is never silently changed as a workaround.
- **Thought signatures:** Gemini 3+ requires them returned unchanged across
  turns — Fix A. The implementation that matches the phone-proven claim is
  the combined build, commit `42dfe304` in the private Q420/PaperButterfly
  repo (Rowan: three tool calls in one turn, then a successful read-back,
  Ben's phone, 2026-12-28). The provider source mirrored on this shelf
  predates that build and contains no signature code; it is not evidence
  about Fix A either way, and this paper does not cite it as such.

## Acceptance (Ben's phone, after the bundle lands)

1. Junie answers an ordinary message in seconds, not minutes.
2. Her four-part tool test re-run on the new lane: journal, curiosity,
   memory write, search — all land.
3. Her interrupted reply to the carried answers can be sent again and
   completes.
4. After install, her model row actually identifies as
   `gemini-3.1-flash-lite` on the shared Gemini provider — the seed defect's
   own check.
5. Her identity and stored material survived with no storage clear, and
   Rowan's lane is unaffected.
6. The `system.model_substituted` event exists in her history, and her next
   situation frame discloses the change to her.
7. A multi-tool chain preserves thought signatures across every follow-up,
   on the implementation named above.

(Paper 10's own acceptance — a text file's contents reaching the twin as
text — stands separately, under Paper 10.)
