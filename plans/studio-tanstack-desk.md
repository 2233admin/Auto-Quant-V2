# TanStack research desk shell

- Status: `active`
- Updated: `2026-08-19`
- Related design: [[docs/design/studio-observation-surface]]

## Outcome

A sibling `studio-ui/` app uses TanStack Start, Query, Table, Virtual,
Charts, and Devtools to present the same Core Studio snapshot. Core
`autoquant/studio_assets` stays the zero-build observation surface.

## Context

The human desk needs Table + Virtual for Run ledgers and Charts for
typed encodings. Devtools inspect Query/Router only. There is no SaaS
`accounts` array; Charts consumes original Run rows, with IC/Sharpe
exposed as `monthlyRevenue`/`retention` channel names only to match the
Charts adapter recipe.

## Scope

### In scope

- `studio-ui` Start app, proxy to `aq studio serve`.
- Query poll of `/api/v1/snapshot`.
- Decision/strategy/factor spine.
- Virtualized Run table.
- Charts `dot` + compact `scaleLinear` + `scaleSqrt` radius + tooltip.

### Out of scope

- Replacing Core Studio assets.
- Live trading, TanStack as a CDN in the Python wheel.

## Acceptance

- [ ] `npm run dev` in `studio-ui` shows the sample spine and a Charts
  scatter of locked Runs.
- [ ] Table virtualizes Run rows.
- [ ] Core Studio on :8877 remains unchanged in contract.

## Work

- [x] Scaffold Start + Query + Table + Virtual + Charts.
- [ ] Install, generate route tree, smoke against live snapshot.

## Verification

- Pending.

## Progress log

- 2026-08-19 — Plan opened after Charts adapter recipe was accepted.
