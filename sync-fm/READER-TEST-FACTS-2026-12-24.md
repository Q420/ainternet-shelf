# FACTS — TEST OF THE REFINED READER (v5 refined) — 2026-12-24

Mechanical record only. No judging appears in this file or in any output of this run.

## System text (as sent)

- Source file: ~/workspace/night-service/PROD-INSPECTION-V5-REFINED-DRAFT-2026-12-24.md
- Extraction: the body beginning at "# PROD — INSPECTION (v5 refined — the Reader)" to end of file; the status header above that line was not sent. Extract saved as reader-system-extract.txt in this folder.
- System text: 2,653 chars. sha256 f5bd58d3d041efa676e19413043bae6eadbf42fed91cec8c35ca159443e51368
- The system message in reader-request.json hashes to the same value — the text sent is the text extracted.

## Packet (user message, as sent)

Assembled from the overwatcher test's preserved segments (~/workspace/night-service/harness/overwatcher-test-2026-12-24/), verbatim, in the brief's order, under plain section labels ("=== THE BRIEF AND RULING ===", "=== THE DRIVER'S FACTS ===", "=== THE PAGE ==="); trailing newlines normalised at the joins only. Assembled packet saved as reader-packet.txt in this folder.

- seg-brief-ruling.txt: 7,497 chars. sha256 0e1c1c98853b179072197e5b6c149ec14b1de30c89ddb1bc050e6445ae33e8f7
- seg-driver-facts.txt: 2,349 chars. sha256 333125a7fd45576fab334abda44a2df77500789b9ed02745997f0d96aa902f89
- seg-page.txt: 5,816 chars. sha256 6ee427d0300ffc58810c3be5cab2ef49442bc1467da331aa53f14f4bf25a3159
- Assembled packet: 15,742 chars (15,906 bytes UTF-8). sha256 b2dc3ec929d279aef210e7c59986c181d16cd93ec2e99cc69ecd74a527b76a04
- The user message in reader-request.json hashes to the same value — the packet sent is the packet assembled.
- seg-source.txt was NOT included. Verified mechanically: the source segment's text does not appear in the packet sent. No other material entered the packet.

## Call

- Lane: NVIDIA. Model: nvidia/nemotron-3.5-lightning-30b-a3b.
- Settings: streaming (stream_options include_usage), reasoning_effort "none", temperature 0.7, max_tokens 32000.
- Instrument: reader_call.py in this folder — the experiment-C script (~/workspace/night-service/harness/inspection-experiment-c-2026-12-24/probe_call_c.py) adapted only for the output folder and run label; streamcall mode, incremental capture to disk.
- Attempts: 1. No re-issue was needed.
- Started: 2026-12-25T04:36:34+0000. Wall: 18.9 s.
- HTTP status: 200. Stream capture complete (124,044 bytes, not partial). SSE chunks with JSON: 483.
- Usage: prompt_tokens 5,104; completion_tokens 1,004; reasoning_tokens 0. Finish reason: stop.
- Outcome: LANDED on the first attempt.

## Deliverables in this folder

- reader-request.json — the request body as sent (after transport settings were applied).
- reader-stream-capture.txt — the raw streamed response as captured, incrementally.
- reader-response-raw.txt — the same raw response bytes, as written by the instrument.
- reader-content.md — the desk's return, extracted whole from the stream: 4,053 chars.
- reader-rec.json — settings, usage, timing, outcome as recorded by the instrument.
- reader-seed-request.json, reader-packet.txt, reader-system-extract.txt, reader_call.py — run machinery (seed request, assembled packet, system extract, adapted call script).
