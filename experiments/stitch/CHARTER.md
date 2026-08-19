# Engine stitch sandbox

Branch: `experiment/engine-stitch-sandbox`

This directory is an untrusted experiment. It is not AutoQuant Core.

## Allowed

- Read Hikyuu / qteasy / AKQuant as *external* engines.
- Sketch adapters that emit *untrusted* files (observed-unbound).
- Keep every byte under `experiments/stitch/`.

## Forbidden

- `import` from `autoquant` into this tree or the reverse.
- Replacing Study, Judge, Session, Run, Report, or Studio contracts.
- Tushare / AKShare / HDF5 / QMT / TraderApp / broker as Project authority.
- Parameter search as selection.
- Promoting engine logs to immutable Run evidence.

## First spike

AKQuant sidecar: `adapter.py` reads `fixtures/DEMO.csv` and writes
`output/untrusted-engine-output.json`. No Studio. No `aq`.

## Sources (do not vendor here yet)

- https://github.com/fasiondog/hikyuu
- https://github.com/2233admin/qteasy
- https://github.com/2233admin/akquant
