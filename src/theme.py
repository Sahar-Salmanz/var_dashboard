# Shared visual constants used by every plotting module.
 
DARK_BG  = "#0d0f14"
CARD_BG  = "#13161e"
GRID_CLR = "#1e2235"
TEXT_CLR = "#e8eaf0"
 
PLOT_LAYOUT = dict(
    paper_bgcolor=DARK_BG,
    plot_bgcolor=CARD_BG,
    font=dict(color=TEXT_CLR, family="DM Sans"),
    xaxis=dict(gridcolor=GRID_CLR, zerolinecolor=GRID_CLR),
    yaxis=dict(gridcolor=GRID_CLR, zerolinecolor=GRID_CLR),
    margin=dict(l=40, r=20, t=40, b=40),
)
 
CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');
 
  html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
  .stApp { background: #0d0f14; color: #e8eaf0; }
  h1, h2, h3 { font-family: 'Space Mono', monospace; }
 
  .metric-card {
    background: #13161e;
    border: 1px solid #1e2235;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    text-align: center;
  }
  .metric-card .label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #6b7280;
    margin-bottom: 0.4rem;
  }
  .metric-card .value {
    font-family: 'Space Mono', monospace;
    font-size: 1.7rem;
    font-weight: 700;
    color: #f87171;
  }
  .metric-card .sub {
    font-size: 0.78rem;
    color: #4b5563;
    margin-top: 0.3rem;
  }
 
  .method-badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
  }
  .badge-hist { background: #1e3a5f; color: #60a5fa; }
  .badge-vc   { background: #1e3a2f; color: #34d399; }
  .badge-mc   { background: #3a1e3f; color: #c084fc; }
 
  .stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #1d4ed8, #7c3aed);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.7rem 1.2rem;
    font-family: 'Space Mono', monospace;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    cursor: pointer;
    transition: opacity 0.2s;
  }
  .stButton > button:hover { opacity: 0.85; }
 
  .stSelectbox > div > div,
  .stSlider > div { background: #13161e !important; }
 
  div[data-testid="stSidebar"] {
    background: #0a0c11;
    border-right: 1px solid #1e2235;
  }
 
  .upload-hint {
    border: 2px dashed #1e2235;
    border-radius: 12px;
    padding: 2rem;
    text-align: center;
    color: #6b7280;
    font-size: 0.85rem;
    margin-bottom: 1rem;
  }
  .section-header {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: #4b5563;
    margin: 1.5rem 0 0.6rem;
  }
</style>
"""