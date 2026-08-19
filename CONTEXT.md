# AutoQuant Studio observation

Human-first Studio is a read-only projection of Core research evidence.

## Language

**Result page**:
The first Studio viewport: identity, comparable validation metrics, and the focused lane's verified path.
_Avoid_: backtest report, TraderApp, qteasy result

**Episode mark**:
A triangle at a Core `positionLifecycle.recentEpisodes` entry or exit timestamp.
_Avoid_: trade, fill, order, qteasy mark

**On-path mark**:
An episode mark whose timestamp equals a sampled `path.points` timestamp, so its y is that point's `netGrowth`.
_Avoid_: interpolated mark

**Off-path mark**:
An episode mark inside the chart time range with no sampled path point; x is time, y is the axis, not growth.
_Avoid_: inferred equity point

**Stitch**:
Importing Hikyuu, qteasy, or AKQuant engines, data stores, strategy catalogues, or brokers into this repository.
_Avoid_: copy their product
