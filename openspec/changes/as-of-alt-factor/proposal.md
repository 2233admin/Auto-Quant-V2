## Why

AutoQuant Factor research is locked to an OHLCV panel. Callers and Agents
already use conversation to bound a question, but they have no honest place
to attach point-in-time alternative features. Stitching Hikyuu, qteasy, or
AKQuant does not create that contract; those products are price engines.

## What Changes

- Add an Agent-operated as-of alternative-feature experiment path.
- Accept a file-backed feature table keyed by `asset` and `as_of`.
- Join each feature to a locked decision clock with `as_of <= timestamp`.
- Missing joins stay missing. No forward-fill.
- Emit untrusted association output. It is not a Core Run, Judge, or Report.
- Allow an optional local QuestDB as-of query engine. Files remain authority.
- Keep AKQuant sidecar as a price-strategy contrast only.

## Capabilities

### New Capabilities
- `as-of-alt-factor`: file-backed as-of features joined to a decision clock
  for untrusted alternative-factor experiments

### Modified Capabilities
- None. This change does not alter Core `panel-v2`, intake, Study, Judge,
  Session, Run, Report, or Studio requirements.

## Impact

- New sandbox under `experiments/alt-factor/` on the experiment branch.
- No `aq` command, no Core snapshot schema, no ClickHouse.
- Optional QuestDB is a local query helper, never the research record.
- Hikyuu / qteasy / AKQuant are not imported into `autoquant/`.
