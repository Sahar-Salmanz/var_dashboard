import numpy as np
import pandas as pd
import streamlit as st
 
import theme
import charts
import utils
import historical, var_cov, monte_carlo
 
 
# Page config 
st.set_page_config(
    page_title="Value at Risk Dashboard",
    page_icon="📉",
    layout="wide",
)
st.markdown(theme.CSS, unsafe_allow_html=True)
 
 
# Header 
st.markdown("# 📉 Value at Risk")
st.markdown(
    "<p style='color:#6b7280;margin-top:-0.5rem;font-size:0.9rem;'>"
    "Portfolio risk estimation using Historical, Parametric, and Monte Carlo methods"
    "</p>",
    unsafe_allow_html=True,
)
st.markdown("---")
 
 
# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
 
    # Data upload
    st.markdown("<div class='section-header'>Data</div>", unsafe_allow_html=True)
    uploaded = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
    st.download_button(
        "⬇ Download Sample CSV",
        data=utils.generate_sample_csv(),
        file_name="sample_prices.csv",
        mime="text/csv",
        use_container_width=True,
    )
 
    # Column names
    st.markdown("<div class='section-header'>Date Column</div>", unsafe_allow_html=True)
    date_col = st.text_input("Date column name", value="Date", label_visibility="collapsed")
 
    st.markdown("<div class='section-header'>Price Column</div>", unsafe_allow_html=True)
    price_col = st.text_input("Price column name", value="Close", label_visibility="collapsed")
 
    st.markdown("---")
 
    # VaR parameters
    st.markdown("<div class='section-header'>VaR Method</div>", unsafe_allow_html=True)
    method = st.selectbox(
        "Method",
        ["Historical Simulation", "Variance-Covariance", "Monte Carlo"],
        label_visibility="collapsed",
    )
 
    st.markdown("<div class='section-header'>Confidence Level</div>", unsafe_allow_html=True)
    confidence_pct = st.select_slider(
        "Confidence", options=[90, 95, 99], value=95, label_visibility="collapsed"
    )
    confidence = confidence_pct / 100
 
    st.markdown("<div class='section-header'>Time Horizon (days)</div>", unsafe_allow_html=True)
    horizon = st.slider("Horizon", 1, 30, 10, label_visibility="collapsed")
 
    if method == "Monte Carlo":
        st.markdown("<div class='section-header'>Simulations</div>", unsafe_allow_html=True)
        n_sims = st.select_slider(
            "Simulations",
            options=[1000, 5000, 10000, 50000],
            value=10000,
            label_visibility="collapsed",
        )
    else:
        n_sims = 10000
 
    run = st.button("▶ Calculate VaR")
 
 
# Gate: require uploaded file
if uploaded is None:
    st.markdown("""
    <div class='upload-hint'>
      <p style='font-size:2rem;margin:0'>📂</p>
      <p style='margin:0.4rem 0 0'>Upload a CSV file from the sidebar to get started.</p>
      <p style='margin:0.2rem 0 0;font-size:0.75rem'>
        Expected columns: a date column and a price column
        (e.g. <code>Date</code>, <code>Close</code>)
      </p>
      <p style='margin:0.4rem 0 0;font-size:0.75rem'>
        Or download the sample CSV above to try it out.
      </p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()
 
 
# Load & validate data
try:
    prices, returns = utils.load_csv(uploaded, date_col, price_col)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
except Exception as exc:
    st.error(f"Could not read CSV: {exc}")
    st.stop()
 
 
# Overview charts 
col_l, col_r = st.columns(2)
with col_l:
    st.plotly_chart(charts.price_history(prices), use_container_width=True)
with col_r:
    st.plotly_chart(charts.return_distribution(returns), use_container_width=True)
 
 
# Summary statistics 
def stat_card(col, label: str, value: str, sub: str = "") -> None:
    col.markdown(
        f"""
        <div class='metric-card'>
          <div class='label'>{label}</div>
          <div class='value' style='color:#60a5fa;font-size:1.2rem'>{value}</div>
          <div class='sub'>{sub}</div>
        </div>""",
        unsafe_allow_html=True,
    )
 
s1, s2, s3, s4 = st.columns(4)
stat_card(s1, "Trading Days", f"{len(returns):,}", f"{prices.index[0].date()} → {prices.index[-1].date()}")
stat_card(s2, "Avg Daily Return", f"{returns.mean():.4%}", "Arithmetic mean")
stat_card(s3, "Daily Volatility", f"{returns.std():.4%}",  "1-day σ")
stat_card(s4, "Annualised Vol", f"{returns.std() * np.sqrt(252):.2%}", "√252 scaled")
 
st.markdown("---")
 
 
# VaR results
METHOD_META = {
    "Historical Simulation": ("badge-hist", "HISTORICAL"),
    "Variance-Covariance":   ("badge-vc",   "VAR-COV"),
    "Monte Carlo":           ("badge-mc",   "MONTE CARLO"),
}
 
if run:
    badge_cls, badge_label = METHOD_META[method]
    st.markdown(
        f"<span class='method-badge {badge_cls}'>{badge_label}</span>",
        unsafe_allow_html=True,
    )
    st.markdown(f"### Results — {method}")
    st.markdown(
        f"Confidence **{confidence_pct}%** · "
        f"Horizon **{horizon} day{'s' if horizon > 1 else ''}**"
    )
 
    # Dispatch to the right method module
    if method == "Historical Simulation":
        result = historical.calculate(returns, confidence, horizon)
        fig    = historical.plot(result, confidence)
 
    elif method == "Variance-Covariance":
        result = var_cov.calculate(returns, confidence, horizon)
        fig    = var_cov.plot(result, returns, confidence)
 
    else:  # Monte Carlo
        result = monte_carlo.calculate(returns, confidence, horizon, n_sims)
        fig    = monte_carlo.plot(result, confidence)
 
    # KPI cards
    k1, k2, k3 = st.columns(3)
 
    k1.markdown(f"""
    <div class='metric-card'>
      <div class='label'>1-Day VaR ({confidence_pct}%)</div>
      <div class='value'>{result['var_1d']:.4%}</div>
      <div class='sub'>Maximum expected daily loss</div>
    </div>""", unsafe_allow_html=True)
 
    k2.markdown(f"""
    <div class='metric-card'>
      <div class='label'>{horizon}-Day VaR ({confidence_pct}%)</div>
      <div class='value'>{result['var_scaled']:.4%}</div>
      <div class='sub'>Scaled over {horizon} day{'s' if horizon > 1 else ''}</div>
    </div>""", unsafe_allow_html=True)
 
    k3.markdown(f"""
    <div class='metric-card'>
      <div class='label'>Expected Shortfall (CVaR)</div>
      <div class='value'>{result['es']:.4%}</div>
      <div class='sub'>Average loss beyond VaR threshold</div>
    </div>""", unsafe_allow_html=True)
 
    st.markdown("")
    st.plotly_chart(fig, use_container_width=True)
 
    # Side-by-side comparison
    with st.expander("📊 Compare all three methods side by side"):
        r_hist = historical.calculate(returns, confidence, horizon)
        r_vc   = var_cov.calculate(returns, confidence, horizon)
        r_mc   = monte_carlo.calculate(returns, confidence, horizon, n_sims)
 
        comparison = pd.DataFrame({
            "Method": [
                "Historical Simulation",
                "Variance-Covariance",
                "Monte Carlo",
            ],
            "1-Day VaR": [
                f"{r_hist['var_1d']:.4%}",
                f"{r_vc['var_1d']:.4%}",
                f"{r_mc['var_1d']:.4%}",
            ],
            f"{horizon}-Day VaR": [
                f"{r_hist['var_scaled']:.4%}",
                f"{r_vc['var_scaled']:.4%}",
                f"{r_mc['var_scaled']:.4%}",
            ],
            "CVaR (ES)": [
                f"{r_hist['es']:.4%}",
                f"{r_vc['es']:.4%}",
                f"{r_mc['es']:.4%}",
            ],
        })
        st.dataframe(comparison, hide_index=True, use_container_width=True)
 
    # Raw data
    with st.expander("🗂 Raw data preview (last 100 rows)"):
        preview = pd.DataFrame({"Price": prices, "Daily Return": returns}).tail(100)
        st.dataframe(
            preview.style.format({"Price": "{:.4f}", "Daily Return": "{:.4%}"}),
            use_container_width=True,
        )
 
else:
    st.info(
        "Configure the parameters in the sidebar and click **▶ Calculate VaR** to run the analysis."
    )