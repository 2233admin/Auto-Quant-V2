# Studio human-first viewport

- Status: `active`
- Updated: `2026-08-20`
- Related design: [[docs/design/studio-observation-surface]],
  [[docs/STUDIO]], and [[docs/design/agent-operator-experience]].

## Outcome

The first Studio viewport reads as a human research result page: identity,
comparable validation metrics, and the focused lane's existing verified chart
appear before Agent contract prose. The Agent Work Brief remains exact Core
copy, folded rather than deleted.

## Context

Opening the repository Workspace currently paints `sample-research-desk` as
`SCIENTIFIC GATE BLOCKED` plus the full candidate-panel / observation-semantics
dump. The numbers match the locked teaching Runs (`validation rank IC
-0.0313`, `validation net Sharpe -2.6561`). The presentation does not: a
human first look looks like a broken product.

qteasy's backtest result page is the visual reference only. It leads with
headline metrics, an equity/drawdown path, and trade marks. AutoQuant must not
copy qteasy's product model: live TraderApp, Tushare download, built-in
strategy catalogue, or parameter search.

Existing Studio already has the charts (`renderFactorChart`,
`renderPerformanceChart`) and the four-cell scoreboard. They sit below a
Work-Brief card that occupies the first viewport. [[plans/research-cockpit-ui]]
already required comparable validation metrics in the hero; this plan restores
that priority and adds the verified path to the same viewport.

## Scope

### In scope

- Reorder the Project hero so scoreboard + focused verified chart lead.
- Collapse the decision brief to status, title, and next investigation, with
  candidate contract, latest trial, split contrast, and hash behind
  `<details>`.
- Label `sample-research-desk` as a teaching fixture from its checked-in
  Project id. Do not infer expected-negative science from the IC sign.
- Update [[docs/design/studio-observation-surface]] presentation priorities
  and [[docs/STUDIO]] first-viewport copy.
- Extend `tests/test_studio.py` asset/HTML contracts for the new hero chart
  hook.

### Out of scope

- Core snapshot schema, Agent Work Brief hash, Judge, or Run bytes.
- Changing the Workspace default Project.
- K-line candles, live account/order surfaces, light theme, or qteasy code.
- Inferring pass/KEEP/promotion from sign.
- Moving explorers' full tear sheets into the hero.

## Acceptance

- [x] On `sample-research-desk`, the first viewport shows project identity, the
  four comparable validation cells (IC, costed Sharpe, RL advantage, coverage),
  and the Factor IC path from the existing explorer renderer.
- [x] Candidate-panel / observation-semantics / availability-rule prose is not
  visible until the decision-brief details control is opened.
- [x] `sample-research-desk` carries an explicit teaching-fixture chip; other
  Projects do not.
- [x] Scoreboard no longer leads a multi-lane Program with an object-count cell
  such as `2/3 immutable lane baselines`.
- [x] JavaScript still only formats Core-projected explorer points and Work
  Brief fields; no new metric, verdict, or chart series is invented.
- [x] CLI `aq studio snapshot` JSON is unchanged apart from generation time.
- [ ] `node --check autoquant/studio_assets/studio.js` passed.
  `uv run python -m unittest tests.test_studio -v` is 6/7: HTTP/HTML
  contracts pass; `test_running_progress_is_mutable_then_replaced_by_terminal_campaign`
  timed out waiting for `runningCampaigns` and is unrelated to the hero
  assets. Browser smoke of the sample desk passed.

## Work

- [x] Add `#hero-chart` to the research hero and route the focused lane's
  existing SVG renderer into it.
- [x] Collapse `renderDecisionBrief` behind a compact strip + `<details>`.
- [x] Relabel the Program scoreboard lead cell to coverage, after the three
  lane metrics.
- [x] Add the teaching-fixture chip for `sample-research-desk` only.
- [x] Update Studio design/operator docs and `tests/test_studio.py`.
- [x] Browser-smoke the sample desk and complete the plan audit.

## Findings and decisions

- 2026-08-19 — qteasy is an adjacent human-toolkit reference, not a Direct
  competitor. Steal first-viewport information architecture only.
- 2026-08-19 — Teaching-fixture labeling is identity-based
  (`project.id === "sample-research-desk"`), not a scientific inference from
  negative IC.
- 2026-08-19 — Focused hero chart follows Core's current Work Brief lane
  (Factor quality → IC path). Portfolio growth/drawdown replaces it only when
  that lane is the focused Study.
- 2026-08-20 — Grill + Codex consult: reject Hikyuu/qteasy/akquant stitch
  in this repo. Next increment is mechanical episode marks on the existing
  Portfolio growth chart only.

## Verification

- `node --check autoquant/studio_assets/studio.js` — passed.
- `uv run python scripts/check_doc_links.py` — 1559 links.
- `uv run python -m unittest tests.test_studio -v` — 6 passed; campaign
  progress race failed independently of the hero assets.
- Browser smoke at `http://127.0.0.1:8877/`: teaching chip, decision /
  strategy / factor spine, IC `-0.0313` first, Sharpe `-2.6561`, coverage
  last, IC path in `#hero-chart`, Agent contract behind details.

## Progress log

- 2026-08-19 — Plan created.
- 2026-08-19 — Implemented the human-first viewport and sample `reading.md`.
- 2026-08-20 — Overlay Core `recentEpisodes` entry/exit marks. No snapshot
  schema change. Off-path marks are time-axis only.

## Completion

Not started.
