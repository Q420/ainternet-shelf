# Harvest Briefing

How Remmy briefs harvesting agents. A harvesting agent is any agent sent to gather material from outside sources, such as posts, stories, feeds or listings, into a bank or pool for later use.

This skill comes from the sync fm Reddit harvest of 2026-12-21, recorded in `~/workspace/night-service/reddit-bank/HARVEST-LOG.md`, and from Ben's rulings on that work. That harvest banked 6 entries out of about 100 wanted. Every other source returned 0, not from lack of effort but from dead doors, a wrong host tried first, and a long sequential grind against sources that were never going to answer. The rules below exist so a brief never sets that up again.

## Before the brief is written

- Verify every endpoint in the brief against the provider's own documentation before the brief is written. Write the documented base host and path into the brief, not a host guessed from the product name or the web UI address.

  - Evidence: the 2026-12-21 harvest first tried PullPush at `search.pullpush.io`, which is the web UI host and is Cloudflare-walled. The documented API base is `api.pullpush.io`, with paths `/reddit/search/submission/` and `/reddit/search/comment/`. The correction was only logged at 16:05, after the wrong door had already cost attempts.

- State a per-source target up front for every source in the brief, as a number, before any agent is dispatched. The brief names what done looks like for each source separately, not one total for the whole run.

  - Evidence: the 2026-12-21 brief did this part right. Targets were stated per subreddit before harvesting, 12 for the large ones, 7 for the mid-size ones and 3 for the small ones, and the closing count could be reported per source against them.

- Name a time-box for each source in the brief, and the stop condition that ends work on that source early. A brief with no time-box per source is not ready to dispatch.

## The front door

- Try the front door first. The front door is the browser. Ben's standing hard rule, verbatim in substance: unless the browser literally will not allow it or will get the account flagged, always attempt the browser if a tool fails. A brief that routes around the browser to a mirror, an archive or a third-party API as the first move is wrong. Those are fallback doors, tried after the front door, in the order the brief names.

- Prove the door with one item before dispatching any fleet. Fetch one real item through the named door, check it arrived whole and in the format the bank needs, and only then send the rest of the agents. If the one item does not come through, no fleet goes out.

  - Evidence: at harvest start on 2026-12-21 all three doors were already known to be down or blocked. Arctic Shift was serving its own technical difficulties page, PullPush was Cloudflare-walled on the path tried, and Reddit public JSON was returning HTTP 403 from this machine. The run proceeded and waited on those doors anyway. One proven item first would have stopped the dispatch at the door check.

## Breadth, lanes and time

- Cover breadth across all sources before depth in any one source. The first pass touches every source in the brief and banks what each door serves easily. Only after every source has had its first pass does any source get a second, deeper pass.

  - Evidence: the 2026-12-21 run worked one subreddit at a time in sequence. The first subreddit banked its 6 entries in about a minute, and the rest of the session went into the remaining sources one after another against failing doors. Ben's report on the wider station work the same day named the same shape: a harvest agent burning half an hour in one subreddit for six stories.

- Run independent sources in parallel lanes. Sources that do not depend on each other get separate agents working at the same time, each with its own target and its own time-box. Do not queue independent sources behind one agent working serially.

  - Evidence: in the 2026-12-21 log the sources were attempted strictly in sequence, each one waiting for the doors to fail on the one before it, across runs that stretched from 23:09 to past midnight. A dead door on one source held up every source behind it.

- Honour the time-box per source. When the box runs out, stop on that source, record what was banked and what was not, and move on. Stop early on a dead door: a door returning the same failure on repeated attempts is dead for this run, so report it and stop instead of retrying it for the rest of the session.

  - Evidence: the closing summary of the 2026-12-21 harvest records roughly 70 minutes of attempts. Arctic Shift was down the whole session, PullPush answered once and then returned HTTP 429 for the remaining hour before degrading to timeouts, and Reddit returned HTTP 403 throughout. The retries, backoffs and waiter probes were diligent and changed nothing. That hour is the cost this rule exists to prevent.

## Honesty of the bank

- Never fabricate. If a source yields nothing, the bank records zero for that source and the log records why. Unharvested is a finding. It is never filled with invented, paraphrased, reconstructed or borrowed material, and never padded from another source to make the count look complete.

  - Evidence: the 2026-12-21 harvest closed with the line "Nothing was fabricated." The 94 missing entries were recorded as missing because no door would serve them. That part of the run was correct and this skill keeps it as law.

- Log per source as the work goes: the target, the door used, what was banked, what was skipped and why, and the final door state. A skipped item is logged with its reason, the way the 2026-12-21 log recorded a removed-body post skipped at rank 2.

- Make the harvest resume-safe. The agent writes the bank in a form a later run can read, skip what is already banked, and continue numbering, so a stopped run is resumed rather than restarted.

## What a finished brief contains

- The sources, each with its per-source target stated up front.

- The front door to try first, and the fallback doors in order.

- The documented endpoint for each door, verified against the provider's own documentation.

- The one-item door proof, and who runs it before the fleet is dispatched.

- The parallel lanes, which agent takes which sources.

- The time-box per source and the early stop condition for a dead door.

- The rule that unharvested stays unharvested and is reported as a finding.
