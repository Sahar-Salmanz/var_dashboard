import numpy as np
import pandas as pd
import plotly.graph_objects as go
 
from theme import PLOT_LAYOUT
 
 
# Calculation 
 
def calculate(
    returns: pd.Series,
    confidence: float,
    horizon: int,
) -> dict:
    """
    Compute Historical Simulation VaR and Expected Shortfall.
 
    Parameters
    ----------
    returns    : daily return series
    confidence : e.g. 0.95 for 95 % VaR
    horizon    : time horizon in trading days
 
    Returns
    -------
    dict with keys:
        var_1d        – 1-day VaR (negative number = loss)
        var_scaled    – horizon-day VaR (√t scaling)
        es            – Expected Shortfall / CVaR over the horizon
        sorted_returns – sorted array of daily returns (for plotting)
    """
    var_1d = np.percentile(returns, (1 - confidence) * 100)
    var_scaled = var_1d * np.sqrt(horizon)
 
    tail_returns = returns[returns <= var_1d]
    es_1d = tail_returns.mean() if len(tail_returns) > 0 else var_1d
    es = es_1d * np.sqrt(horizon)
 
    return {
        "var_1d": var_1d,
        "var_scaled": var_scaled,
        "es": es,
        "sorted_returns": np.sort(returns.values),
    }
 
 
# Plot 
 
def plot(result: dict, confidence: float) -> go.Figure:
    """
    Bar chart of sorted historical returns, highlighting the loss tail.
 
    Parameters
    ----------
    result     : dict returned by calculate()
    confidence : used only for the annotation label
    """
    sr  = result["sorted_returns"]
    var = result["var_1d"]
 
    colors = np.where(sr <= var, "#f87171", "#374151")
 
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=sr,
        y=np.ones(len(sr)),
        marker_color=colors,
        name="Return",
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
        title="Historical Simulation – Sorted Returns",
        height=300,
        xaxis_title="Daily Return",
        yaxis_title="",
        bargap=0,
    )
    return fig