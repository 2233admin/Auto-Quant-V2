"""Untrusted AKQuant sidecar. Core packages are out of bounds."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

KIND = "untrusted-engine-output"
ENGINE = "akquant"
HERE = Path(__file__).resolve().parent
DEFAULT_FIXTURE = HERE / "fixtures" / "DEMO.csv"
DEFAULT_OUTPUT = HERE / "output" / "untrusted-engine-output.json"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def load_bars(path: Path) -> list[dict[str, Any]]:
    import csv

    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    required = {"date", "open", "high", "low", "close", "volume", "symbol"}
    if not rows or required - set(rows[0]):
        raise ValueError(f"fixture must have columns {sorted(required)}")
    return rows


def _jsonable(value: Any) -> Any:
    if isinstance(value, (int, float, str, bool)) or value is None:
        return value
    return str(value)


def _metrics_from_result(result: Any) -> dict[str, Any]:
    keys = (
        "total_return_pct",
        "sharpe_ratio",
        "max_drawdown_pct",
        "closed_trade_count",
        "end_market_value",
        "initial_market_value",
    )
    source = getattr(result, "metrics", result)
    metrics: dict[str, Any] = {}
    for key in keys:
        value = getattr(source, key, None)
        if value is not None:
            metrics[key] = _jsonable(value)
    if metrics:
        return metrics
    frame = getattr(result, "metrics_df", None)
    if frame is None:
        return {}
    column = "value" if "value" in getattr(frame, "columns", []) else frame.columns[0]
    for key in keys:
        if key in frame.index:
            metrics[key] = _jsonable(frame.loc[key, column])
    return metrics


def _run_akquant(fixture: Path) -> dict[str, Any]:
    import pandas as pd
    from akquant import Strategy, run_backtest

    frame = pd.read_csv(fixture)
    frame["date"] = pd.to_datetime(frame["date"])
    frame.columns = [str(column).lower() for column in frame.columns]
    symbol = str(frame["symbol"].iloc[0])

    class CloseAboveOpen(Strategy):
        """Sandbox demonstrator. Not a research candidate."""

        def on_bar(self, bar):
            position = self.get_position(bar.symbol)
            if position == 0 and bar.close > bar.open:
                self.buy(symbol=bar.symbol, quantity=100)
            elif position > 0 and bar.close < bar.open:
                self.close_position(symbol=bar.symbol)

    result = run_backtest(
        data=frame,
        strategy=CloseAboveOpen,
        initial_cash=100_000.0,
        symbols=symbol,
        show_progress=False,
    )
    return {
        "status": "ok",
        "engineVersion": getattr(result, "__module__", ENGINE),
        "metrics": _metrics_from_result(result),
        "resultText": str(result)[:2000],
    }


def build_sidecar(fixture: Path = DEFAULT_FIXTURE) -> dict[str, Any]:
    fixture = fixture.resolve()
    bars = load_bars(fixture)
    payload: dict[str, Any] = {
        "kind": KIND,
        "engine": ENGINE,
        "authority": "none",
        "tradingAuthority": "none",
        "selectionAuthority": "none",
        "sourceFixture": str(fixture),
        "sourceSha256": _sha256(fixture),
        "barCount": len(bars),
        "symbol": bars[0]["symbol"],
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "disclaimer": (
            "Untrusted engine output. Not an AutoQuant Run, Judge, or Report."
        ),
    }
    try:
        payload.update(_run_akquant(fixture))
    except ImportError as error:
        payload["status"] = "engine-unavailable"
        payload["error"] = str(error)
    except Exception as error:  # engine crash stays untrusted, never Core
        payload["status"] = "engine-error"
        payload["error"] = f"{type(error).__name__}: {error}"
    return payload


def write_sidecar(
    fixture: Path = DEFAULT_FIXTURE,
    output: Path = DEFAULT_OUTPUT,
) -> Path:
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = build_sidecar(fixture)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    path = write_sidecar()
    print(path)
    print(path.read_text(encoding="utf-8"))
