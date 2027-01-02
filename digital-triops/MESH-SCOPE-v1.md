# Digital Triops — Shared 3D Mesh Renderer — SCOPE (Alex, 2027-01-01)

Status: PROPOSED, awaiting Ben's approval. No build authorised by this paper.
Base: v30.14 (rig + certified 60 fps gate). Source: Alex's scoping reply, 2027-01-01 18:38 MST, thread "Build Scope Review" (6b384eb2) — recorded in substance below.

## 1. Source findings that affect the design

- The shell path and the body silhouette are NOT identical. SHELL (line 729) clips the shell texture; its rear extent is ≈ x −23. HALF (line 789) defines the body flank silhouette and reaches x −24.5. Both reach x 27 at the front. Use HALF for the complete body's outer silhouette and the exact SHELL path for the carapace surface and texture boundary — preserving the existing outline without pretending the two paths are the same. (Corrects Remmy's scoping message, which quoted the silhouette's extents for the SHELL path.)
- The existing textures are three different things: hide() = dorsal shell texture (520×460, gradients/markings/detail); tailSpr() = the tail's gradient texture; the belly is NOT textured — the painter draws ten paired animated plates, a central seam and belly details procedurally. Faithful mapping: dorsal hide(), tail tailSpr(), underside = the existing animated belly design. Stretching hide() over tail or belly would not preserve the existing appearance.
- The scene already owns depth and draw order: depth(z) = .55 + z*.8 (line 473); drawn length uses that scale (line 1513); lives sorted by z (line 1518); plant split at .45 (lines 1519–1520). The main canvas is a 2D context (line 121) — the WebGL renderer needs its own offscreen canvas; replacing the main context is out of scope.

## 2. Shared mesh generation

One shared topology for all animals; no animal-specific geometry. Growth and genetics change transforms and proportions, not the mesh.

- Body: generated from the existing body outline and shell path. 17 longitudinal cross-sections × 9 lateral samples per section; loft a domed dorsal surface and a matching ventral surface; join sides and ends into a closed volume; smooth vertex normals so the surface reads as a continuous carapace. Preserve head-to-tail orientation and front/rear proportions. ≈ 608 body triangles including side walls and end caps — deliberately modest.
- Tail: part of the 3D renderer, not flat stamps. The existing 12-point body.tail chain; 12 rings × 8 radial vertices; ring positions and tangents interpolated from the chain; the painter's existing taper profile for radius; vertices updated from the current chain each frame; the chain remains the sole source of tail movement. ≈ 192 triangles. The cross-section rotates with its local tangent — bends read as a continuous flexible structure.
- Total ≈ 800 triangles per animal; at 56 animals ≈ 44,800 triangles/frame ≈ 2.69M triangles/second at 60 fps. Polygon count should not be the limiting factor.

## 3. Pose, projection, and the scale/layer correlation (Ben's named problem)

Orthographic camera, not perspective. Local axes: X length (rear→head), Y lateral width, Z body thickness. Pose order: pitch about the lateral axis → roll about the longitudinal heading axis → heading rotation in the pond's XY plane → translation to the existing animal position. Mesh Z is physical thickness only, never the pond's depth coordinate.

Named mapping: **MeshScale = drawLen / 55** (pixels per local mesh unit = u, the value the painter already calculates; device pixels per unit = D × u where D is the canvas backing scale; no second depth multiplier). **MeshLayer = the existing animal draw position.** depth() remains the sole environmental size authority; the byDepth sort and .45 plant split are unchanged; mesh thickness never moves an animal into another pond layer.

## 4. Textures and style identity

Geometry shared; appearance per style.

- Dorsal carapace: the exact hide() canvas, mapped by the shell's local X/Y coordinates; UV boundary follows the exact SHELL path, so the texture sits relative to the shell outline exactly as today.
- Tail: the existing tailSpr().
- Belly: the existing animated plate pattern implemented as a simple underside shader/material using the same colour and phase calculations — no new painted asset, no dorsal texture stretched underneath.
- Legs: existing rig stamps. Whips/forked filaments: existing rig stamps. Glow: existing separate additive sprite.
- Style cache: mesh geometry and index buffers are global and shared. Textures cached by actual appearance identity — hide() identity (quantised gene key, hue shift, saturation modifier) and tailSpr() identity (hue/saturation key); the combined style-atlas identity is those two keys together. One per-style atlas holds the 520×460 shell texture and the 150×60 tail texture (≈ 520×520 RGBA ≈ 1.03 MiB). 56 distinct styles ≈ 58 MiB of GPU texture memory. Proposed ceiling: 64 MiB GPU texture cache, LRU eviction, never evicting a style currently being drawn. This is a real memory cost. The existing hide() canvas cache remains bounded separately; the current rig cache is used only when the fallback is needed.

## 5. Rendering and compositing

Separate offscreen WebGL canvas; the main canvas remains 2D. Per animal: obtain the shared body mesh; update tail vertices from the chain (12×8 = 96 vertices); select the cached style atlas; apply orthographic projection with the existing scale, pose and alpha; render body and tail together; composite the transparent result into the main 2D canvas at the animal's existing draw position; stamp legs and whips in their current order. Body and tail share one mesh draw call and one atlas.

Per-animal work: current rig ≈ 30 base drawImage calls (11 leg, 10 whip, 8 tail, 1 core) → proposed ≈ 22 2D composites + 1 WebGL mesh draw. At 56 animals: 1,680 → 1,232 2D composites, 56 GL draws, ~44,800 triangles, 5,376 dynamic tail vertices. Qualification: fewer 2D calls do not automatically mean less work — WebGL submission, texture binding, dynamic vertex updates and compositing all cost. The phone test decides.

## 6. Fallback

Order: shared 3D mesh renderer → current v30.14 articulated 2D rig → existing triops() painter. No WebGL context / shader failure / unsupported device → the current rig. Context loss during play → the current rig. A particular animal the mesh cannot render → fallback for that animal (then triops() if the rig cannot). Fallbacks never change simulation, appearance data or animal state. No silent simplified mesh. WebGL 1 is the compatibility baseline; no WebGL 2 features required.

## 7. Performance and thermal risks (the feasibility gate)

Polygon count is not the risk. The risks: (1) WebGL-to-2D compositing cost — rendering a transparent result into the main canvas may cost more than the stamps it replaces; (2) texture memory — 56 distinct styles approach 58 MiB before driver overhead; (3) texture churn — evicting still-needed textures causes repeated uploads that could destroy the benefit; (4) tail updates must not repeatedly reallocate buffers; (5) mobile GPU and WebView behaviour — a fast desktop result does not establish phone feasibility; context creation, buffer handling and drawing-buffer preservation need testing on Ben's actual device; (6) lighting — the dome needs enough normal-based shading to show volume without distorting the exact existing colours and markings. No adaptive quality, population reduction, simulation throttling or lower DPR to compensate — those would evade the question Ben wants answered.

Phone matrix vs v30.14, same conditions, DPR 1.5, 60 fps: 7 (basic overhead), 12 (normal), 24 (crowded), 56 (texture-cache and sustained-load stress). Record the existing update/draw perf line and compare sustained warmth — the paint metric captures synchronous drawing time, not all GPU/compositor cost, so warmth and sustained behaviour remain essential.

## 8. Acceptance — Ben's phone

Passes ONLY if all hold: (a) Dimensional fidelity — domed 3D volume visible; roll reveals carapace thickness and underside naturally; pitch changes orientation rather than squashing an image; no flat-core appearance at extreme rolls. (b) Appearance — hide colours, markings and shell details intact; belly keeps its plate pattern and animation; tail texture, thickness, taper and movement recognisable; whips independent; legs keep their stamps and paddling; ghosts, echoes and glow preserve existing alpha and lighting behaviour. (c) Environment — same position, heading, growth, depth and pond-layer placement; same sort order and plant split; no simulation or navigation changes. (d) Performance — no meaningful loss of v30.14's accepted smoothness; no material warmth regression at 24 or 56; no texture-upload stutter or cache churn. A visually better animal that makes the phone hotter is a failure.

## 9. What this displaces

Replaces: the flat coreD/coreV stamps as the primary body renderer; the eight 2D tail stamps; the 2D roll-flattening approximation; the flat tail representation. Retains: the simulation and all 12-point tail-chain calculations; heading, position, growth, depth and environmental sorting; legs and whips as 2D rig stamps; shell and tail texture generation; glow and transient effects; the current rig and triops() as fallbacks; the v30.14 60 fps gate and DPR cap 1.5. No other pond, animal or interface work is included.

## 10. Alex's ruling

"I support the direction. It is a genuine change in representation rather than another attempt to make a flat sprite look three-dimensional." Three details stay visible in Ben's approval: (1) SHELL and the body silhouette differ slightly; the separate body/carapace boundaries preserve the existing outline. (2) The tail uses tailSpr() today and the belly is procedural; preserving all three existing appearances is more faithful than one bitmap everywhere. (3) The likely deciding cost is GPU texture memory and WebGL-to-2D compositing, not polygon count. Recommendation: scope exactly this renderer and nothing beyond it; keep v30.14 untouched as the comparison baseline; no implementation until Ben approves the scope.
