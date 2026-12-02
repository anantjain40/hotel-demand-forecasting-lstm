# Intelligent Hotel Demand Forecasting

### Time Series Forecasting, Deep Learning & Operations Intelligence

![Python](https://img.shields.io/badge/Python-3.13.16-3776AB)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.21.0-FF6F00)
![Statsmodels](https://img.shields.io/badge/Statsmodels-Time_Series-286647)
![QA](https://img.shields.io/badge/Analytical_QA-436%2F436_PASS-286647)

## 1. Project overview

An end-to-end forecasting and business analytics project
that compares traditional statistical forecasting methods
with a genuine Long Short-Term Memory neural network.

The system transforms historical hotel reservation data
into validated demand forecasts, uncertainty estimates,
operational workload scenarios and management recommendations.

The target is the number of new reservations received
per calendar day, not hotel occupancy, occupied room nights
or realized revenue.

The dataset is synthetic and intended for portfolio
demonstration and analytical experimentation.

## 2. Key results

| Indicator | Result |
|---|---:|
| Historical observations | 1,461 |
| Forecasting families | 4 |
| Selected model | SARIMA(0,0,1)(0,1,1,7) |
| Validation MAE | 11.7728 |
| Independent test MAE | 12.9579 |
| Test improvement over Seasonal Naive | 5.76% |
| LSTM independent test MAE | 12.9650 |
| November forecast | 3,431.52 |
| Expected daily bookings | 114.38 |
| Predicted high-demand days | 13 |
| Weekend demand uplift | 22.28% |
| Observed prediction interval coverage | 89.13% |
| Cumulative analytical QA | 436/436 PASS |
| Additional recovery comparisons | 66/66 PASS |

## 3. Business objectives

- Forecast daily and monthly reservation demand.
- Compare statistical and Deep Learning forecasting models.
- Evaluate forecasting accuracy on chronological unseen data.
- Identify high-demand dates and operational risks.
- Estimate reservation-processing workload.
- Develop assumption-based capacity and staffing scenarios.
- Provide evidence-based management recommendations.

## 4. System architecture

```text
Historical reservation data
            |
            v
Data quality audit and dataset freeze
            |
            v
Training-only exploratory analysis
STL / ADF / KPSS / ACF / PACF
            |
            v
+----------------------------------+
| Seasonal Naive                   |
| ARIMA                            |
| SARIMA                           |
| TensorFlow / Keras LSTM           |
+----------------------------------+
            |
            v
Rolling-origin monthly validation
            |
            v
Frozen model selection
            |
            v
Independent monthly backtesting
            |
            v
Final SARIMA refit
            |
            v
30-day forecast and uncertainty
            |
            v
Operational scenarios and risk analysis
            |
            v
Executive decision report
            |
            v
Final QA and artifact verification
```

## 5. Dataset

Source: synthetic daily hotel reservation dataset.

File: `data/hotel_bookings_daily.csv`

| Field | Description |
|---|---|
| date | Reservation-receipt date |
| bookings | Number of new reservations received |

Historical coverage: 1 November 2022 to 31 October 2026.

| Partition | Period | Observations |
|---|---|---:|
| Training | Nov 2022 - Apr 2026 | 1,277 |
| Validation | May - Jul 2026 | 92 |
| Independent test | Aug - Oct 2026 | 92 |
| Forecast | Nov 2026 | 30 predictions |

All historical dates are present, with no missing or
invalid booking observations.

Chronological partitions prevent future observations
from entering earlier forecast origins.

## 6. Exploratory analysis and statistical diagnostics

The initial training period contains 113,786 reservations
with an average of 89.10 bookings per day.

The analysis investigates historical growth, weekly
seasonality, calendar patterns, lag relationships,
stationarity and residual dependence.

The high-demand threshold of 116 bookings was established
from the original training period's 90th percentile.

![Historical booking demand](output/figures/01_historical_booking_demand.png)

![Weekly and monthly patterns](output/figures/02_weekly_monthly_demand_patterns.png)

![STL decomposition](output/figures/03_time_series_decomposition.png)

![Stationarity and differencing](output/figures/04_stationarity_and_differencing.png)

## 7. Forecasting methodology

### Seasonal Naive

Repeats the most recent seven-day booking pattern over
the complete monthly forecast horizon.

### ARIMA

Three non-seasonal candidate configurations were evaluated.
The selected family configuration was ARIMA(0,1,1).

### SARIMA

Four seasonal configurations were evaluated.

The selected configuration was SARIMA(0,0,1)(0,1,1,7),
using weekly seasonal differencing and moving-average
components.

### LSTM

A genuine recurrent neural network was developed
using TensorFlow and Keras.

| Hyperparameter | Value |
|---|---|
| Input features | 1 |
| Lookback | 28 days |
| LSTM units | 32 |
| Dense output units | 1 |
| Trainable parameters | 4,385 |
| Optimizer | Adam |
| Learning rate | 0.001 |
| Loss | Mean Squared Error |
| Batch size | 32 |
| Maximum tuning epochs | 40 |
| Early stopping patience | 6 |
| Chronological inner validation | 56 days |
| Random seed | 42 |

At each origin, the tuning scaler is fitted on core history
only. Chronological early stopping determines the training
duration.

A fresh model and scaler are then fitted on all observations
available at that origin.

The complete monthly forecast is generated recursively
without using actual observations inside the horizon.

![LSTM learning curves](output/figures/05_lstm_training_history.png)

## 8. Validation and independent testing

All four models use identical complete-month forecast
horizons with expanding historical windows.

Model selection is based on pooled daily validation MAE
and frozen before independent test evaluation.

| Model | Validation MAE | Test MAE | Test RMSE | Test WAPE % | Test bias | Monthly MAE |
| --- | --- | --- | --- | --- | --- | --- |
| SARIMA | 11.7728 | 12.9579 | 15.6810 | 11.7509 | -10.4189 | 319.5136 |
| Seasonal Naive | 12.6196 | 13.7500 | 17.4428 | 12.4692 | -7.6848 | 274.3333 |
| LSTM | 15.1870 | 12.9650 | 15.9422 | 11.7574 | -8.2246 | 252.2209 |
| ARIMA | 15.9552 | 15.7415 | 19.7496 | 14.2751 | -9.4254 | 289.0471 |

![Validation model comparison](output/figures/06_validation_model_comparison.png)

![Independent backtesting](output/figures/07_actual_vs_predicted_backtest.png)

SARIMA achieved the lowest validation MAE and retained
the lowest observed independent daily test MAE.

LSTM produced a nearly identical test MAE and lower
monthly aggregate MAE.

The small difference in test MAE does not establish
statistically significant superiority.

The original validation-selected SARIMA configuration
was retained without test-based reselection.

## 9. Final demand forecast

Forecast origin: 31 October 2026.

Forecast period: 1-30 November 2026.

The selected SARIMA configuration was refitted using
all 1,461 historical observations.

Expected reservations:
**3,431.52**.

Expected daily average:
**114.38** bookings.

Monthly change relative to October:
**-4.57%**.

Year-on-year change:
**+6.24%**.

The 13 predicted high-demand dates account for
48.39% of forecast demand.

![Final forecast and uncertainty](output/figures/08_future_forecast_uncertainty.png)

November actual observations are unavailable.
This is a historical-origin forecasting exercise.

## 10. Forecast uncertainty and operational risks

The final SARIMA model provides nominal 95% daily
model-based prediction intervals.

Observed independent test coverage was
89.13%.

All ten interval misses were above the upper bound.

Additional findings include:

- Net test underforecast:
  958.54 bookings.
- Underforecasted test days:
  76 out of 92.
- High-demand MAE premium:
  68.28%.
- Peak detection recall:
  50.00%.
- Peak detection precision:
  77.27%.
- Dates with upper bounds exceeding base modeled capacity:
  17.

Forecast uncertainty is an important input to
contingency planning.

Daily prediction interval bounds must not be summed
and interpreted as a monthly 95% prediction interval.

## 11. Operational planning scenarios

The capacity analysis uses explicit illustrative assumptions:

- Manual handling time: six minutes per reservation.
- Paid shift duration: eight hours.
- Productive share: 75%.
- Labour cost: INR 300 per paid hour.
- Processing capacity: 60 bookings per agent-shift.

| Scenario | Bookings | Handling hours | Agent-shifts | Roster cost INR | Overload days |
| --- | --- | --- | --- | --- | --- |
| Low demand | 3,088.37 | 308.84 | 64 | 153600 | 0 |
| Base forecast | 3,431.52 | 343.15 | 73 | 175200 | 0 |
| High demand | 3,774.67 | 377.47 | 77 | 184800 | 4 |
| Stress demand | 4,117.83 | 411.78 | 90 | 216000 | 17 |

The base forecast requires 73 agent-shifts and an
illustrative roster expenditure of INR 175,200.

The high-demand scenario requires four additional
agent-shifts, while the stress scenario requires seventeen.

These are hypothetical operational planning estimates.
They are not actual employee schedules, hotel expenditure
or realized financial savings.

Scenario percentages are management assumptions,
not statistical prediction intervals.

## 12. Management recommendations

| Priority | Recommended action |
|---|---|
| 1 | Maintain flexible contingency capacity |
| 2 | Improve peak-demand detection |
| 3 | Prioritize Friday-Sunday workload readiness |
| 4 | Monitor prediction interval coverage and bias |
| 5 | Retain alternative forecasting models as challengers |
| 6 | Collect verified external demand-driver information |

See the [Executive Decision Report](output/reports/executive_decision_report.md)
for detailed findings, quantified scenarios, proposed owners,
implementation timelines and success indicators.

## 13. Technology stack

Python, Pandas, NumPy, SciPy, Scikit-learn, Statsmodels,
TensorFlow, Keras, Matplotlib, Joblib, Jupyter, VS Code,
Git and GitHub.

## 14. Repository structure

```text
hotel-demand-forecasting-lstm/
├── data/
│   └── hotel_bookings_daily.csv
├── notebooks/
│   └── hotel_demand_forecasting.ipynb
├── models/
│   ├── Statistical model artifacts
│   ├── Keras LSTM artifacts
│   └── Fitted scaling artifacts
├── output/
│   ├── figures/
│   ├── reports/
│   ├── model_comparison.csv
│   ├── validation_predictions.csv
│   ├── backtest_predictions.csv
│   ├── backtest_summary.csv
│   ├── future_booking_forecast.csv
│   ├── demand_planning_scenarios.csv
│   ├── artifact_manifest.csv
│   └── final_qa_report.json
├── scripts/
│   └── verify_artifacts.py
├── requirements.txt
├── .gitignore
├── .gitattributes
└── README.md
```

## 15. Environment setup

Validated Python version: 3.13.16.

TensorFlow version: 2.21.0.

Keras version: 3.15.1.

The development environment used CPU execution.

Windows PowerShell:

```powershell
py -0
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

Package versions reflect the original development environment.
Compatibility may differ across operating systems.

## 16. Reproducibility and artifact verification

Inspect the completed notebook and analytical outputs.

To verify the preserved analytical snapshot, run:

```powershell
python scripts/verify_artifacts.py
```

The script verifies the file sizes and SHA-256 fingerprints
of all 120 manifested analytical artifacts.

It uses only Python's standard library.

The final saved SARIMA model was successfully reloaded
and reproduced its forecast values and prediction bounds.

A full fresh end-to-end execution after evidence recovery
has not been performed.

Do not use Run All on the preserved snapshot if you intend
to retain its original evidence fingerprints.

New model experiments should use a separate working copy.
The recovery-specific business planning cell would need
adaptation for a clean execution with no recovery incident.

Load serialized models and scalers only from trusted sources.

## 17. Model governance and quality assurance

The model-selection lock was created before independent
test evaluation.

An accidental rerun regenerated three validation JSON reports,
while the four original validation prediction CSVs remained
byte-identical.

The regenerated reports passed 66 metric comparisons and
configuration verification. The original selection lock
and final model fingerprint were preserved.

The original JSON bytes were not reconstructed.

The project completed 436 cumulative functionality,
mathematical and analytical QA checks, including the
final saved-artifact audit.

These are cumulative development checks rather than
436 independent software unit tests.

The 66 recovery comparisons are tracked separately.

See:

- [Model selection lock](output/reports/model_selection_lock.json)
- [Evidence recovery](output/reports/selection_evidence_recovery.json)
- [Final QA report](output/final_qa_report.json)
- [Artifact manifest](output/artifact_manifest.csv)

## 18. Limitations

- Synthetic univariate reservation data.
- Limited independent test duration.
- No explicit holiday, promotion or event inputs.
- Remaining statistical residual dependence.
- Potential recursive neural network forecast error accumulation.
- Model-dependent uncertainty intervals with observed undercoverage.
- Hypothetical staffing and financial assumptions.
- No production deployment or live hotel integration.
- Fresh end-to-end reproduction has not been certified.

Future development could incorporate verified external
regressors, direct multi-horizon forecasting and
uncertainty recalibration using new validation periods.

## 19. Project deliverables

- [Forecasting notebook](notebooks/hotel_demand_forecasting.ipynb)
- [Model comparison](output/model_comparison.csv)
- [Validation predictions](output/validation_predictions.csv)
- [Independent backtest predictions](output/backtest_predictions.csv)
- [November forecast](output/future_booking_forecast.csv)
- [Demand planning scenarios](output/demand_planning_scenarios.csv)
- [Executive decision report](output/reports/executive_decision_report.md)
- [Final analytical QA](output/final_qa_report.json)

Developed as a Business Analytics, Time Series Forecasting,
Deep Learning and Operations Intelligence portfolio project.
