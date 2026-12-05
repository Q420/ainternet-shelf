# Call-site audit — the DM fence authority question (2026-12-04)

Raised by Vane during the candidate 2 examination (pb-mx9us92x-o-3ugl),
verified first-hand by Remmy the same evening, confirmed by Vane
(pb-mx9uvbok-r-cxbf). Carried out of candidate 2 as a separate named
decision. Owner: Ben. No code has been changed.

## Ruling and build (added 2026-12-04 20:33–20:37 MST)

Ben ruled within the half hour: "Guard all six branches — DM fences
are work-only, as I ruled." The question above is CLOSED. The guard
was built the same evening (server.py divert_dms): all six lifecycle
branches now refuse under work=False in the same pattern as propose
and send — the act is not executed, the fence is stripped, and a
notice tells the resident it wasn't recorded because thread changes
run from her office. Restart via restart-room.py (snapshot
restart-20261204-203425). Proven live on the real path through the
publish branch: Ember, asked in her standing thread to reply with
exactly a DM-PUBLISH fence, had the fence stripped, the guard's
notice queued verbatim in her notices, and every thread of hers left
unchanged. The other five branches carry the identical guard
pattern; publish is the branch proven live.

## The question

Ben's door rule (2026-12-04) closed resident-to-resident DM fences in
sittings and the room: a fence no longer opens a thread or sends a
message — residents reach each other by phone, knock, or in person, and
the talk lands in their thread. Work is the exception: from her office
(ask_work), a resident's DM fences run.

divert_dms enforces that rule with its `work` argument — but only on
two of its eight branches. Should the other six be guarded too?

## Call sites (complete; grep across both live trees, backups excluded)

| # | Caller | Line (server.py) | work argument |
|---|--------|------------------|---------------|
| 1 | discuss | 1202 | (default) False |
| 2 | ask_room | 1288 | (default) False |
| 3 | announce_room | 1376 | (default) False |
| 4 | ask_private | 1661 | (default) False |
| 5 | ask_work | 1873–1878 | True — the sole True |

No other callers exist. The walk engine (serve.py) and the runtime
(node-chain-test/runtime.py) never call divert_dms.

## Branch-level enforcement (divert_dms, server.py 2635)

Guarded by the work check (refused under work=False, with a notice that
keeps the resident's words):
- PROPOSE — opens a thread.
- SEND — writes a message into a thread.

NOT guarded (execute under work=False, mutating DM state):
- ACCEPT — activates a proposed thread.
- DECLINE — declines a proposal.
- RENEW — votes/completes a renewal; delivers held messages.
- CLOSE — closes a thread with an outcome class.
- CONCLUDE — records a conclusion on a closed thread.
- PUBLISH — publishes a thread's outcome.

## The three distinctions (kept explicit, per Vane's closing)

- **Reachability: confirmed.** All six lifecycle branches can be
  executed from any non-work path today — a sitting, the room, an
  announcement reply.
- **Resident use since the door closed: no evidence found.** A check
  of dms.json (2026-12-04 ~20:29 MST): renewals stand only on
  Remmy↔resident standing threads, all worked through ask_private's
  own machinery call rather than fences; the only conclusions in the
  store stand on the pre-door Ember↔Quill thread from the R16 era,
  when fences were still the method. No evidence of use is not proof
  of no use.
- **Whether those operations should be permitted outside Work:
  unresolved.** The written scope paper for the door
  (scopes/knock-live-and-phone-2026-12-04.md §3) specifies the refusal
  in sending terms only — "a resident DM fence that still fires sends
  nothing" — and its acceptance test exercised only a send attempt.
  Ben's spoken ruling was broader: "Work is the only thing that'll
  allow DMs" (scope ledger, 2026-12-04 02:36). The six lifecycle
  branches open nothing and send nothing; they act on threads that
  already exist. They were never separately ruled in either direction.

## Standing instruction until Ben rules

Do not change the branches, do not infer an exception, and do not let
a policy change leak into the skeleton in either direction. The
skeleton carries divert_dms as it stands, with this question attached
to it.
