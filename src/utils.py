import numpy as np
import pandas as pd

def load_csv(uplaoded_file, date_col: str, price_col: str) -> tuple[pd.Series, pd.Series]:
    df = pd.read_csv(uplaoded_file)

    missing = [c for c in (date_col, price_col) if c not in df.columns]
    if missing:
        raise ValueError(
            f"column(s) {missing} not found. Available: {list(df.columns)}"
        )
    
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.sort_values(date_col).set_index(date_col)
    prices = df[price_col].dropna()
    returns = prices.pct_change().dropna()

    return prices, returns

def generate_sample_csv() -> bytes:
    """Return a synthetic 3-year daily price series as CSV bytes."""
    rng = np.random.default_rng(0)
    dates = pd.date_range("2020-01-01", periods=756, freq="B")
    prices = 100 * np.exp(np.cumsum(rng.normal(0.0003, 0.012, len(dates))))
    df = pd.DataFrame({"Date": dates.strftime("%Y-%m-%d"), "Close": np.round(prices, 4)})
    return df.to_csv(index=False).encode()