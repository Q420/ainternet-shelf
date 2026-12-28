# Paper 12 — CONFORMANCE A: CSR projection provenance

**Governing question:** can the Character Self-Representation projection prove, per record, that what it projects is what the chain holds?

**What the record says.** The CSR paper (SCOPE-CHARACTER-SELF-REPRESENTATION-2026-12-28, Ben's tap) requires projection sources to be exact records verified against the chain. Alex's conformance finding (revised pass): TwinsProjection.telling() selects records by hardcoded sequence numbers from archive-history.jsonl and silently skips missing entries; the code logs source IDs and aggregate field hashes but no per-record source hash — verification is not demonstrated by this path. Alex: "a small evidence check, not a redesign."

**Scope in:** per-record source hashes logged/verified at projection time; a missing or mismatched record is a named failure, never a silent skip. The projection's content and envelope do not change.
**Scope out:** any change to what the projection says; the sequence-number selection itself unless the check shows it diverging from the chain.

**Acceptance:** a projection run produces a check record in which every projected field traces to a record hash that verifies against the individual's chain — for both twins.
