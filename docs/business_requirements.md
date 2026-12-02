# Business Requirements — Hotel Demand Forecasting

**Business:** A fictional hotel reservation operation. Managers rely on averages and judgment; recurring weekly and annual patterns and unexpected fluctuations can undermine workload plans.

**Objective:** Forecast daily new reservations received for the next complete calendar month, compare statistical and neural forecasting methods against a weekly Seasonal Naive benchmark, and translate findings into reservation-support plans.

**Stakeholders:** Reservations Manager (workload), Operations Manager (resource planning), Analytics Lead (model governance), Revenue Management (demand-driver review).

**Business questions:** What are the expected monthly volume, daily average and peak dates? How do weekday/weekend patterns differ? Which model gives the lowest comparable validation MAE? How large are held-out errors, directional bias and monthly errors? What contingency workload might be needed?

**Data and scope:** One synthetic CSV, `hotel_bookings_daily.csv`; one row per calendar day, 2022-11-01 through 2026-10-31 (1,461 days); `date` and nonnegative integer `bookings`. Forecast origin 2026-10-31; horizon 2026-11-01–2026-11-30, a historical simulation relative to the cutoff. No future actuals supplied.

**Method:** Audit, clean, validate and freeze. Training through April 2026; validation May–July 2026; test August–October 2026. Use training-only diagnostics (STL, stationarity, ACF/PACF), limited ARIMA/SARIMA configurations, weekly Seasonal Naive and a small CPU LSTM (initial 28-day lookback). Compare full-calendar-month fixed-origin forecasts at three expanding validation and three held-out origins. Freeze model/configuration based on validation before test; no future values within forecast horizons. Fit scaler only to fitting history; use inner training validation for early stopping.

**Acceptance criteria:** Valid daily frequency and unique dates; reproducible model training and aligned forecasts; evaluate daily MAE (primary), RMSE, WAPE, bias and monthly aggregate MAE on common horizons; quantify improvement vs baseline without requiring a particular winner. Final selected model refit on eligible history; export all 30 forecast dates, nonnegative predictions, defensible uncertainty or labeled sensitivity scenarios, peak-day flags and a reconciled executive report.

**Operational success:** Reservations Manager reviews peak dates and contingency staffing before the simulated planning period; Analytics Lead proposes weekly error/bias monitoring and monthly benchmark review. Track response SLA and backlog if real operational data becomes available; targets to be proposed, not fabricated.

**Limitations:** Synthetic data demonstrate methodology, not real hotel patterns. Booking receipt is not occupancy, room nights, guest count, revenue or unconstrained demand. Staffing and cost estimates require explicit assumptions. Forecasts are uncertain; no unsupported causal or financial conclusions.

**Deliverables:** Notebook, QA reports, model comparisons and predictions, compact LSTM/scaler artifacts, reproducible statistical configuration, eight analytical figures, future forecast, scenario analysis, executive report, README, interview guide and GitHub repository.
