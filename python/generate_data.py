"""Generate fictional daily new reservations; never generate future forecast targets."""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
START, END = "2022-11-01", "2026-10-31"
OUT = Path(__file__).resolve().parents[1] / "data" / "hotel_bookings_daily.csv"

def main():
    rng = np.random.default_rng(SEED)
    dates = pd.date_range(START, END, freq="D")
    n = len(dates)
    t = np.arange(n)
    # Fictional demand drivers, not real hotel measurements.
    trend = 72 + 0.019*t + 0.010*np.maximum(t-850, 0)
    weekly = np.array([-10, -8, -5, 0, 10, 23, 15])[dates.dayofweek]
    phase = 2*np.pi*(dates.dayofyear.to_numpy()-1)/365.2425
    annual = 10*np.cos(phase) - 6*np.cos(2*phase)
    # Short fictional festive windows; not an official holiday calendar.
    festive = np.where((dates.month == 12) & (dates.day >= 20), 14, 0)
    festive += np.where((dates.month == 1) & (dates.day <= 4), 9, 0)
    disturbance = np.zeros(n)
    shocks = rng.normal(0, 4.0, n)
    for i in range(1, n):
        disturbance[i] = 0.55*disturbance[i-1] + shocks[i]
    unusual = np.zeros(n)
    ix = rng.choice(n, size=35, replace=False)
    unusual[ix] = rng.choice([-25, -17, 20, 32], size=len(ix))
    expected = np.maximum(1, trend + weekly + annual + festive + disturbance + unusual)
    bookings = rng.poisson(expected)
    df = pd.DataFrame({"date": dates.strftime("%Y-%m-%d"), "bookings": bookings})
    assert len(df) == 1461 and df.date.is_unique and (df.bookings >= 0).all()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False, lineterminator="\n")
    print(f"Saved: {OUT}")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print(f"Date range: {df.date.iloc[0]} to {df.date.iloc[-1]}")

if __name__ == "__main__":
    main()
