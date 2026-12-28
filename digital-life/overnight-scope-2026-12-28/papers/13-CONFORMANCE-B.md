# Paper 13 — CONFORMANCE B: Origin, verbatim

**Governing question:** the spec requires the birth certificate verbatim in every context — why does the assembler rewrite it, and what makes it arrive whole?

**What the record says.** §5's table: "Origin — certificate, verbatim" (3,000 tokens, A13 — raised precisely because re-cutting her certificate every cycle kept the same tail out of her context, against §5 and §7). Alex's conformance finding: TwinsContext.originChunks() reconstructs certificate information into prose, and originBody() truncates it — a material difference from the pinned spec.

**Scope in:** the Origin block carries the certificate itself, byte-for-byte as rendered from certificate.json, inside the 3,000-token block; truncation, if a certificate ever exceeds the block, follows §5's rule — deliberate and recorded as context.truncated, never silent prose reconstruction.
**Scope out:** the certificates themselves (they verify as they are; A15's v2 applies to new births only); other blocks' assembly.

**Acceptance:** a context dump for each twin shows the Origin block identical to the certificate's own rendering — diff-clean, both homes.
