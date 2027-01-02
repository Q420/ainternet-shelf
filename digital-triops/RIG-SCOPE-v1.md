# Digital Triops — Shared Articulated Render Rig — SCOPE (Alex, 2027-01-01)

Status: PROPOSED, awaiting Ben's approval. No build authorised by this paper.
Base: v30.11 (SHA b6395684a7dc77ba1c3ba0c096aae84547827769). DPR cap stays 1.5.
Source: Alex's scoping reply, 2027-01-01 18:00 MST, successor chat "Designing Digital Triops (2)" — recorded verbatim in substance below.

## 1. Source examination (Alex, first-hand on the v30.11 shelf source)

- rig() creates and updates a 12-point tail chain and two 9-point whip chains; follow() updates those points as the animal moves. Lines 714–727.
- triops() paints those chains using individual strokes, ellipses, gradients and appendage paths. Lines 759–818.
- drawAnimal() owns a private canvas per animal and repaints the complete triops() result every other frame, staggered by animal ID, then composites it. Lines 1727–1741.
- skin(q) supplies hue and saturation; individual look values modify hue, saturation, width, tail and whip proportions.
- Glow is already a separate additive sprite — not baked into the body.
- The shell texture generator is also expensive: a detailed shell canvas with gradients, blur and roughly 1,500 texture marks. Lines 729–745.
- Distinction: the simulation supplies articulated point chains, not a mathematical spline. The renderer can interpolate those existing points smoothly without touching the simulation.

## 2. Rig decomposition

Shared geometry, not shared appearance. Each animal gets its own style applied to the same underlying anatomy.

- A. Core carapace — one pre-rendered assembly: shell, texture, rim, head details, eyes, fixed feelers, spines, body silhouette. Dorsal and ventral versions.
- B. Swimming appendages — 11 paired pieces, pre-drawn; stamped at their existing body positions with paddling angle still animated from the current phase.
- C. Tail — 8 articulated segments: overlapping, tapered stamps sampled along the entire existing 12-point tail chain, each following its local tangent; existing thickness profile and roll response preserved.
- D. Whips — 5 segments per whip along each existing 9-point chain; independent movement and fine filament appearance retained.
- The 8/5 counts are the starting design, not a reduction in the simulation's joints. Sample the complete chains; interpolate between points to place stamps smoothly.
- Segment overlap and taper are part of the design: the tail must read as one continuous flexible structure, not beads on a string.

## 3. Style identity

The style key represents actual appearance, not animal identity. Built from:

- Exact derived hue (base colour incl. look hue shift) — unrounded, per the v30.9 ruling.
- Exact derived saturation — unrounded.
- Existing shell texture key (the current hide() identity: quantised gene key, hue shift, saturation modifier).
- Leg-colour class (gene-dependent).
- Shell-detail thresholds (gene-dependent markings, median-eye visibility).

NOT in the key: animal ID; position/direction; growth/body length; tail or whip coordinates; roll, pitch, depth; animation phase. Those are geometry or motion, not style. Wide, tail and whip look values remain live scale factors — they must not force a new style set when scaling existing pieces achieves the effect.

## 4. Re-style triggers

A style set is generated when an animal first needs it, and regenerated ONLY when its derived style key changes: a genuine inherited-look change; a molt or other appearance-changing event; learning/gene expression changing derived colour or a visual threshold; a change in shell texture identity.

Never regenerated for: swimming/turning, growth, position/depth changes, tail/whip movement, roll/pitch/paddling, ordinary animation. Appearance creation happens on a style change, not continuously — the central performance objective.

## 5. Motion and visual effects mapping

- Position and heading: live translation and rotation.
- Growth: scale the complete rig.
- Pitch: live longitudinal scale.
- Width genetics: live lateral scale.
- Roll: live flattening and lean transform.
- Belly-facing roll: switch to the ventral core variant (an alternate presentation of the same core, not a new style).
- Depth: existing depth-based size and alpha preserved.
- Ghost / echo / shed shell: same rig, ghost material and existing alpha behaviour — including the current suppression of additive glow in ghost mode. Ghosts must not look like fully illuminated living animals.
- Stays live: glow halo (separate additive sprite, current pulse/intensity); tail/whip positions, tangents, segment placement; swimming-leg paddle angles; roll/pitch/depth transforms; shadows, trails, sonar and transient effects; water, caustics, lighting, plants, scenery, motes, wildlife.
- Nothing in the environment or simulation moves into the rig.

## 6. Style-cache memory bound

One coherent style-set cache replacing the overlapping per-animal and per-piece caches:

- Maximum 64 style sets AND 32 MiB estimated RGBA backing-pixel budget, whichever is reached first.
- Evict the least-recently-used inactive style set as a unit. Never evict an asset in use in the current draw. Recreate an evicted style only when needed again.
- 64 entries accommodates the 56-animal stress test without forcing palette sharing; the pixel budget prevents entry count becoming an uncontrolled memory allowance.
- The glow sprite may remain separately cached if that avoids duplicating it per style set. No two competing caches for the same piece.

## 7. Fallback

No silent approximation. If a style falls outside the supported rig representation, that animal uses the existing triops() painter through its existing private-canvas path — per animal, not a reason to abandon the rig pond-wide. The fallback must not alter genes, looks or simulation state, and stays visible in performance testing.

## 8. Risks

1. Joint visibility — poor overlap/taper/interpolation makes tail and whips look wrongly segmented.
2. Roll and belly fidelity — a single core sprite with crude scaling could lose the three-dimensional impression, especially in a full roll.
3. Style drift — a style key omitting one of the painter's appearance inputs could homogenise individuals or lose inherited differences.
4. Cache pressure — 56 distinct styles may expose memory use or repeated style regeneration.
5. Draw-call overhead — THE biggest performance uncertainty. The old system composites one animal canvas per animal per frame; the rig may issue roughly 30+ piece stamps per animal per frame. It trades path construction and strokes for many drawImage() calls. Not automatically faster. The phone test decides.
6. Texture sharpness — piece sprites must remain crisp at DPR 1.5. The rejected DPR-1 experiment is not part of this work.

## 9. What this displaces

Replaces: the full triops() repaint into every animal's private canvas every other frame; the per-animal full-body canvas cache as the primary rendering mechanism; repeated construction of gradients, paths and detailed strokes for stable appearance; repeated shell texture creation when a style already exists.

Does NOT replace: rig(), follow() or the simulation's point chains; individual animal appearance; existing depth ordering; scene composition or full-scene redraw; glow, water, scenery or sound; the 1.5 normal-mode DPR cap. No adaptive quality, simulation throttling, population changes or other optimisations are included.

## 10. Acceptance — Ben's phone, v30.11 baseline

Same phone, same pond, equivalent conditions; populations 7 (Manual), 12 (Automatic-sized), 24 (crowded), 56 (stress). For each: record v30.11's paint ms from the Tester perf line; run the candidate at DPR 1.5, same brightness/conditions; record its paint ms; compare warmth after equivalent sustained runs; compare animals side by side for fidelity.

Fidelity is not negotiable: individual colours, shell markings, glow, tail thickness and motion, whip independence, leg paddling, belly-facing rolls, depth, ghost effects.

Note: the perf line's paint value measures synchronous JS drawing time for the complete scene — not all GPU/compositor work, and not heat directly. It remains the appropriate existing comparison metric; no new instrumentation in this scope.

The rig passes ONLY if: individual visual identity preserved; articulation smooth, no visible gaps or mechanical joints; belly and ghost appearances faithful; sustained warmth improves or at least does not materially worsen; paint time improves meaningfully at crowded populations (particularly 24 and 56); no simulation or pond behaviour changed. Faster but homogenised = fail. Prettier but hotter = fail.

## 11. Alex's ruling

"I support Ben's direction. It attacks the actual repeated work rather than lowering resolution or reducing the pond. One shared articulated anatomy, many individually styled animals, movement supplied by the existing simulation, appearance supplied by cached pieces. The principal uncertainty is whether the reduction in path and stroke work outweighs the increase in piece-stamping calls. That is exactly what the 7/12/24/56 phone test will establish."
