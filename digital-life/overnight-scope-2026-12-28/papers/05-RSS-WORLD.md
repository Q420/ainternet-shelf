# Paper 05 — RSS / WORLD: the §9 environment

**Governing question:** how does the world arrive — five feeds, on schedule, deduplicated, provenance-marked — so a cycle can read it and Ben can trust what "she read" means?

**What the record says.** §9.1: five feeds (BBC World, Ars Technica, Nature, NASA, Guardian Science — reachability verified 2026-12-25; Hacker News excluded), fetched every 30 min, deduplicated by canonical URL and normalised title, stored with seen_by markers; ~40–80 new items/day, of which an individual reads 6–12. §9.3: world.read returns raw extracted text (≤1,800 tokens) with source and publication time; extraction failure returns the feed description and says so; no helper-generated summary may enter experience (A2: every response marked raw_extract or generated_summary; the second kind is inadmissible). §9.6: feed content is untrusted — wrapped in world_content tags; the situation frame carries the standing rule; the guard flags instruction-shaped memory writes rather than blocking. §5: the World brief block (400 tokens) carries unread items since last cycle into context. Alex's revised pass: RSS is not a new feature — it is specified core environment, absent from the adopted layer.

**What the code shows** (evidence/CODE-SURVEY.md §3). ABSENT: no feed parser, no polling, no scheduled retrieval anywhere in the tree. The only "feeds" trace is TwinsContext quoting a feeds list out of a certificate into the prompt. Upstream's web research (search/fetch via the Bocha API) exists on the ordinary path — request-driven, and §9.5 forbids it standing in for the restricted research environment.

**Scope in:** the feed service (fetch on the engine's schedule, dedup, store, seen_by); the §5 World brief assembly; world.read extraction with A2 marks; §9.6 wrapping + the situation-frame rule + the memory-write guard; world.search exactly as §9.5 scopes it (own history + arXiv + allowlisted feed domains). Read state per home.
**Scope out:** any additional feeds (the five stand; changes are Ben's ruling); upstream Bocha search as a twin-facing route; summaries of any kind entering a world block.

**Dependencies:** Paper 04 (the schedule and the read/follow cycles), AND Ben's Paper 14 ruling — per Alex's arrangement, the World/CSR decision must land before this paper implements anything affected by that distinction. The feed service itself could land first, but nothing consumes it until the engine runs.

**Acceptance (Ben's flow):** overnight, the store gains the day's items once each. In the morning Junie's World brief shows unread items she has not seen; she picks one in a read cycle; her note afterwards is about the article's actual text, and her record shows the item id she read.
