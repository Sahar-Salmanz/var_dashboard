# Value at Risk Dashboard
A modular, interactive Streamlit dashboard for estimating Value at Risk (VaR) and Expected Shortfall (CVaR) from historical price data, supporting three industry-standard methods.


## Features
* __Three VaR methods__: Historical Simulation, Variance-Covariance (Parametric), and Monte Carlo Simulation
* __Configurable parameters__: confidence level (90%, 95%, 99%), time horizon (1–30 days), and number of Monte Carlo paths
* __Expected Shortfall (CVaR)__ computed alongside __VaR__ for every method
* __Side-by-side comparison__ table of all three methods at a glance
* __Interactive Plotly charts__: price history, return distribution, and a method-specific VaR visualization
* __Summary statistics__ mean return, daily volatility, and annualised volatility
* __Sample CSV__ included for instant exploration, no data required


## Methods
### Historical Simulation
Uses the empirical distribution of past returns directly, no distributional assumptions. VaR is the observed return at the chosen percentile of the historical series.

$$VaR_\alpha = Percentile(R,1−\alpha)$$


### Variance-Covariance (Parametric)
Assumes returns follow a normal distribution. Fits mean (μ) and standard deviation (σ) to historical data, then derives VaR analytically using the z-score of the confidence level.

$$VaR_\alpha ​= \mu + z_\alpha​ ⋅ \sigma$$


### Monte Carlo Simulation
Simulates a large number of random return paths using the fitted normal distribution ($\mu$, $\alpha$). VaR is the percentile of the resulting distribution of cumulative path returns over the chosen horizon.

$$VaR_\alpha = Percentile\big(\sum_{t=1}^{h}{r_t}, 1 - \alpha \big)$$


All methods scale to multi-day horizons using the __square-root-of-time rule__: 
$$VaR_h = VaR_1 \cdot \sqrt{h}​$$


## Project Structure
```
var_dashboard/
│
├── src/
│    ├── app.py                  # Streamlit entry-point, UI layout and wiring
│    ├── theme.py                # CSS, colour constants, shared Plotly layout
│    ├── utils.py                # CSV loading, returns calculation, sample data
│    ├── charts.py               # Shared charts (price history, return distribution)
│    ├── historical.py           # Historical Simulation: calculate() + plot()
│    ├── var_cov.py              # Variance-Covariance:   calculate() + plot()
│    └── monte_carlo.py          # Monte Carlo:           calculate() + plot()
├── requirements.txt
└── README.md
```


## Getting Started

### Prerequisites
* Python 3.10+

### Installation
```
git clone https://github.com/Sahar-Salmanz/var_dashboard.git
cd var_dashboard
pip install -r requirements.txt
```

### Run
```
streamlit run app.py
```

Then open http://localhost:8501 in your browser.


## Input Data Format
Upload a CSV file with at least two columns: a date column and a price column. Column names are configurable in the sidebar (defaults: `Date`, `Close`).

```
Date,Close
2020-01-02,100.1200
2020-01-03,101.4500
2020-01-06,99.8700
...
```

A sample CSV (3 years of synthetic daily prices) can be downloaded directly from the sidebar, no external data needed to try the app.


## Dependencies
|Package|Purpose|
|-------|-------|
|`streamlit`|Web application framework|
|`pandas`|Data loading and manipulation|
|`numpy`|Numerical computations|
|`scipy`|Normal distribution functions (Var-Cov method)|
|`plotly`|Interactive charts|


## License
This project is licensed under the MIT License.