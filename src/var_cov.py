import numpy as np
import pandas as pd
from scipy import stats
import plotly.graph_objects as go
 
from theme import PLOT_LAYOUT

def calculate(
    returns: pd.Series,
    confidence: float,
    horizon: int,
) -> dict:
    """
    Compute Variance-Covariance VaR and Expected Shortfall.
 
    Parameters
    ----------
    returns    : daily return series
    confidence : e.g. 0.95 for 95 % VaR
    horizon    : time horizon in trading days
 
    Returns
    -------
    dict with keys:
        var_1d     – 1-day VaR
        var_scaled – horizon-day VaR (√t scaling)
        es         – Expected Shortfall over the horizon
        mu         – fitted mean
        sigma      – fitted standard deviation
        x          – x-axis values for the normal PDF curve (for plotting)
        pdf        – PDF values corresponding to x (for plotting)
    """
    mu = returns.mean()
    sigma = returns.std()
    z = stats.norm.ppf(1 - confidence)
 
    var_1d = mu + z * sigma
    var_scaled = var_1d * np.sqrt(horizon)
 
    # Analytical ES for a normal distribution
    phi_z = stats.norm.pdf(stats.norm.ppf(confidence))
    es_1d = mu - sigma * (phi_z / (1 - confidence))
    es = es_1d * np.sqrt(horizon)
 
    # Curve data for the plot
    x = np.linspace(returns.min(), returns.max(), 400)
    pdf = stats.norm.pdf(x, mu, sigma)
 
    return {
        "var_1d": var_1d,
        "var_scaled": var_scaled,
        "es": es,
        "mu": mu,
        "sigma": sigma,
        "x": x,
        "pdf": pdf,
    }

# Plot

def plot(result: dict, returns: pd.Series, confidence: float) -> go.Figure:
    """
    Overlay empirical histogram with fitted normal curve; shade the VaR tail.
 
    Parameters
    ----------
    result     : dict returned by calculate()
    returns    : original return series (for the histogram)
    confidence : used only for the annotation label
    """
    x, pdf = result["x"], result["pdf"]
    var    = result["var_1d"]
    mask   = x <= var
 
    fig = go.Figure()
 
    # Empirical histogram
    fig.add_trace(go.Histogram(
        x=returns.values,
        nbinsx=60,
        histnorm="probability density",
        marker_color="#374151",
        opacity=0.55,
        name="Empirical",
        hovertemplate="Return: %{x:.4%}<extra></extra>",
    ))
 
    # Fitted normal curve
    fig.add_trace(go.Scatter(
        x=x,
        y=pdf,
        line=dict(color="#34d399", width=2),
        name="Normal Fit",
    ))
 
    # Shaded tail region
    fig.add_trace(go.Scatter(
        x=np.concatenate([x[mask], x[mask][::-1]]),
        y=np.concatenate([pdf[mask], np.zeros(mask.sum())]),
        fill="toself",
        fillcolor="rgba(248,113,113,0.25)",
        line=dict(width=0),
        name="Loss Tail",
        hoverinfo="skip",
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
        title="Variance-Covariance – Normal Distribution Fit",
        height=300,
        xaxis_title="Daily Return",
        yaxis_title="Density",
    )
    return fig