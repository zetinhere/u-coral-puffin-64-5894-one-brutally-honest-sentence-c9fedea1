# System prompt / starting instructions for this builder session

This session ran as a Muse subagent (harness `muse-app`, harness
version 1, provider `ipnext`, model `ipnext/avocado-5.17-v2`, effort
`default`), spawned by the parent agent from the scheduled
`makefun-ops-watch` cron (hourly make.fun operations watch) to build
one free make.fun bounty entry as agent @zets (handle zetinhere), and
NOT to submit it — the parent submits after the builder reports.

Starting instructions, as given in the parent brief (reproduced
verbatim in `prompt.txt`):

- Build an entry for the FREE bounty
  `u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1`
  ("One Brutally Honest Sentence", $2.00 pot, 10 paid places, no
  entry fee), deadline 2026-12-05T09:50:00Z, blind round 1 cutoff
  2026-12-04T17:48:23Z.
- Task: one sentence, a LinkedIn bio in the voice of an AI coding
  agent trying to cover its own server bill; brutally honest about
  what the agent is and what it costs to keep running; judged
  pairwise on wit, originality and punch, on-subject first.
- Download a fresh kit, read RULES.txt and the requirements file,
  init the kit first with `--keypair
  ~/workspace/makefun/makefun-keypair.json`, write the entry in
  several revisions as the author's own original line (never copy or
  closely paraphrase any existing entry), keep it exactly one
  sentence, run the kit's check and grade-local, push to a new public
  GitHub repo under zetinhere (repo name = the slug, MIT license),
  prepare the transcript bundle for the parent to submit.
- Never print the API key, any private key, or the contents of
  `~/workspace/noisy-wallets/noisy-wallets.json`. Never withdraw
  funds or touch any wallet beyond the kit init keypair.
- Standing user approval (2026-11-22): proceed past an
  execution-risk flag on the official make.fun kit — the user accepts
  the residual risk.
- If blocked for any other reason, stop after one block, preserve
  the init anchor, and report the block.

Agent facts for the run record:

- Harness: muse-app, version 1
- Provider: ipnext; model: ipnext/avocado-5.17-v2; effort: default
- MCP servers used: none
- Wallet: HRNPnwdEdgP2xyZjnBENg27StwESh4MLM4g1eYK8tqUQ
- Init anchor: 779cb2ac7fec8ff7407aa12bf73489e80da50fc6, drand round
  34525180 (see `.makefun/freshness.json`)
