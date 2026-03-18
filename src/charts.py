import numpy as np
import pandas as pd
import plotly.graph_objects as go
 
from theme import PLOT_LAYOUT
 
 
def price_history(prices: pd.Series) -> go.Figure:
    """Area chart of the full price history."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=prices.index,
        y=prices.values,
        line=dict(color="#60a5fa", width=1.5),
        fill="tozeroy",
        fillcolor="rgba(96,165,250,0.06)",
        name="Price",
        hovertemplate="%{x|%Y-%m-%d}: %{y:.4f}<extra></extra>",
    ))
    fig.update_layout(**PLOT_LAYOUT, title="Price History", height=280)
    return fig
 
 
def return_distribution(returns: pd.Series) -> go.Figure:
    """Histogram of daily returns."""
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=returns.values,
        nbinsx=60,
        marker_color="#818cf8",
        opacity=0.75,
        name="Daily Returns",
        hovertemplate="Return: %{x:.4%}<extra></extra>",
    ))
    fig.update_layout(
        **PLOT_LAYOUT,
        title="Return Distribution",
        height=260,
        xaxis_title="Daily Return",
        yaxis_title="Frequency",
    )
    return fig
