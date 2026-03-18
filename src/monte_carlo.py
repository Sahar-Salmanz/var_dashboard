import numpy as np
import pandas as pd
import plotly.graph_objects as go
 
from theme import PLOT_LAYOUT
 
 
# Calculation 
 
def calculate(
    returns: pd.Series,
    confidence: float,
    horizon: int,
    n_simulations: int = 10000,
    random_seed: int = 42,
) -> dict:
    """
    Compute Monte Carlo VaR and Expected Shortfall.
 
    Parameters
    ----------
    returns       : daily return series
    confidence    : e.g. 0.95 for 95 % VaR
    horizon       : time horizon in trading days
    n_simulations : number of random paths to generate
    random_seed   : seed for reproducibility
 
    Returns
    -------
    dict with keys:
        var_1d         – 1-day VaR (from single-step simulations)
        var_scaled     – horizon-day VaR (from cumulative path returns)
        es             – Expected Shortfall over the horizon
        sim_returns    – array of simulated cumulative path returns (for plotting)
        n_simulations  – echoed back for chart title
    """
    mu    = returns.mean()
    sigma = returns.std()
 
    rng = np.random.default_rng(random_seed)
    # Shape: (n_simulations, horizon) — each row is one price path
    daily_sims = rng.normal(mu, sigma, (n_simulations, horizon))
 
    # Cumulative return over the full horizon for each path
    path_returns = daily_sims.sum(axis=1)
 
    var_scaled = np.percentile(path_returns, (1 - confidence) * 100)
    es_tail    = path_returns[path_returns <= var_scaled]
    es         = es_tail.mean() if len(es_tail) > 0 else var_scaled
 
    # 1-day VaR from the first step of each simulation
    var_1d = np.percentile(daily_sims[:, 0], (1 - confidence) * 100)
 
    return {
        "var_1d": var_1d,
        "var_scaled": var_scaled,
        "es": es,
        "sim_returns": path_returns,
        "n_simulations": n_simulations,
    }
 
 
# Plot 
 
def plot(result: dict, confidence: float) -> go.Figure:
    """
    Histogram of simulated cumulative returns with VaR marker.
 
    Parameters
    ----------
    result     : dict returned by calculate()
    confidence : used only for the annotation label
    """
    sims = result["sim_returns"]
    var  = result["var_scaled"]
 
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=sims,
        nbinsx=80,
        histnorm="probability density",
        marker_color="#7c3aed",
        opacity=0.75,
        name="Simulated P&L",
        hovertemplate="Return: %{x:.4%}<extra></extra>",
    ))
    fig.add_vline(
        x=var,
        line_color="#fbbf24",
        line_width=2,
        annotation_text=f"VaR ({confidence:.0%})",
        annotation_font_color="#fbbf24",
    )
    fig.update_layout(
        **PLOT_LAYOUT,
        title=f"Monte Carlo – {result['n_simulations']:,} Simulated Paths",
        height=300,
        xaxis_title="Cumulative Return",
        yaxis_title="Density",
    )
    return fig