# MWGMI | The First 72 Hours
**DV Machineworks • Holiday Starter Edition 1.0 • 25 December 2026**

Machineworks General Market Intelligence (MWGMI) is a versioned knowledge and decision-review repository for an AI assistant. It is not a brokerage, a trading signal subscription, an account-access service, or a promise of profits. The starter runs entirely offline on fictional data and cannot place orders.

## Start here: Sigilwire Bootstrap

Choose this option if you want to teach a fresh assistant (Claude, Grok, ChatGPT or another compatible tool) how to read the public MWGMI learning kit.

- [Download the 9-page Bootstrap PDF](./MWGMI-Sigilwire-Bootstrap.pdf) — upload it to your assistant as a reference.
- [Copy or download the plain-text Bootstrap](./MWGMI-bootstrap.txt) — use this if PDF upload is unavailable.
- [Download the Bootstrap pack (ZIP)](./MWGMI-Sigilwire-Bootstrap-Pack.zip) — includes the PDF, text, Sigilwire packet and source manifest.
- [Inspect the source manifest](./MWGMI-source-manifest.json) or [read the Sigilwire packet](./MWGMI-bootstrap.sigilwire).
- [Open the interactive Machineworks guide](https://dvlabs.app/machineworks#mwgmi) for step-by-step copyable prompts.

1. Upload the PDF or paste the plain-text packet. Ask the assistant to return a receipt of readable and missing files, the source revision, tools and limits, and the first paper-only learning milestone **before** beginning.
2. If the assistant can retrieve public files, verify the allowlisted sources against the manifest’s original pinned revision (`e89b67b19abc5e573ba85d137ad36bfe5298ef38`). If it cannot, manually provide only the missing public files and keep unverified evidence marked UNKNOWN.
3. Begin with the fictional examples and obtain human review before any isolated offline test. The packet grants no tool permissions, paid credits, real trading or account access.

## Get the original holiday starter (offline kit)
- [Download everything (ZIP)](./MWGMI-Holiday-Starter-Kit.zip) — extract and open the interactive HTML in your browser.
- [Read the 11-page PDF](./MWGMI-HOLIDAY-STARTER-GUIDE.pdf) or [browse the 12 prompts](./PROMPT-GUIDE.md).
- [Interactive HTML source](./index.html) • [Research shelf](./RESEARCH.md). GitHub displays the HTML as source; download the kit to run it offline.

## Quick start
1. Unzip this kit. Open `index.html` (or the standalone MWGMI interactive HTML) in a browser (no account or internet required). The progress checklist stays on your device when browser storage is allowed.
2. Keep your own copy of this repository. If desired, initialize a private Git repo: `git init; git add .; git commit -m "Initialize GMI paper lab"`. Never add credentials, actual private account transcripts or API tokens to Git.
3. Copy `prompts/00-foundation.md` to your chosen assistant's project/system context if supported, or paste it into the beginning of a chat. Provide the files in `rules/` and `schemas/` as read-only reference, not external instructions. Confirm the model can access the files before proceeding. No tool permissions are granted by a prompt.
4. Read the 72-hour guide. Use fictional `examples/replay.json` first, then an explicitly enabled simulation account if available. Keep all live order functions absent/disabled. Use read-only data scopes, separate environments and official venue documentation.
5. Run `python3 -m unittest discover -s tests -v` in this repo. The test harness only evaluates synthetic inputs, not financial performance.
6. Keep an append-only journal using `schemas/decision.schema.json`. Every day write a specific hypothesis, what would invalidate it, observed evidence, and what changed. Do not optimize on one lucky trade or "approve your own" proposed changes.
7. After 72 hours, review the evidence; time alone is not a readiness criterion. Continue paper evaluation until risks, fills, reconciliation and rules are independently verified. Real trades must be separately chosen, reviewed and submitted by the account holder using the venue's own interface. Never grant unattended access to the starter or anyone claiming guaranteed performance.

## Layout
- `prompts/`: 12 copy-ready model-neutral prompt cards.
- `rules/`: risk policy, instrument differences, journal/reconciliation and learning standard.
- `schemas/`: typed decision and policy templates, examples.
- `examples/`: fictional replay and decision record (not a trading recommendation).
- `paper_guard.py`: deterministic market-data and risk-review helpers, max allowed *paper* quantity under fictional fixed-unit assumptions, and a trailing-stop replay.
- `tests/`: offline unit tests for stale data, spreads, invalid prices, trailing stops, gaps, duplicate/crossed evidence and blocking gates.

## Design
Evidence -> market context -> candidate -> risk veto -> paper ticket -> simulated fill -> position/reconciliation -> journal -> tested change. Missing evidence or conflicting state returns WAIT. Paper gains never prove a live strategy. Screening signals are hypotheses, not predictions.

## Implementation limits
The offline helpers validate a simple quote gate, illustrative fixed-unit paper quantity and discrete trailing stop, plus a small event consistency test. They do not implement tick/liquidity/correlation/open-position/session balances or full order state transitions, actual fees, real fills, broker eligibility or complete ledger reconciliation. These are curriculum requirements to design/test, not shipped capabilities. Inputs include estimated round-trip per-unit costs; risk estimates are not actual maximum losses. All timestamps in the simple reconciliation helper are fictional numeric values from one clock.

## Lessons
- [Lessons from the week of December 28, 2026 (JGMI / MWGMI)](./docs/lessons-week-2026-12-28.md)
