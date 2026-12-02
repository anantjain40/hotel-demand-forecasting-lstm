# Hotel Demand Forecast & Operations Intelligence

## 1. Executive summary

This analysis uses 1,461 daily observations from a synthetic
hotel reservation dataset covering November 2022 through
October 2026.

The target is new reservations received per calendar day,
not hotel occupancy, occupied room nights or realized revenue.

The validation-selected SARIMA(0,0,1)(0,1,1,7) model
estimates **3,431.52 new reservations** for
November 2026, using a fixed historical forecast origin
of 31 October 2026.

Expected daily demand is
114.38 bookings.

The forecast represents a
-4.57% monthly change
relative to October 2026 and a
+6.24% change relative
to November 2025.

The expected average daily change is
-1.39%.
The different number of calendar days explains part
of the difference between monthly and daily growth.

The principal operational risks are concentrated peak demand,
systematic historical underforecasting and prediction
interval undercoverage.

This is a historical-origin forecasting exercise.
November actual outcomes are not present in the dataset.

## 2. Historical and forecast demand

| date | bookings | status |
| --- | --- | --- |
| May 2026 | 2,973.00 | Actual |
| June 2026 | 2,585.00 | Actual |
| July 2026 | 2,814.00 | Actual |
| August 2026 | 3,150.00 | Actual |
| September 2026 | 3,399.00 | Actual |
| October 2026 | 3,596.00 | Actual |
| November 2026 | 3,431.52 | Forecast |

The forecast is lower than October's observed monthly volume,
but the decline in average daily bookings is substantially
smaller than the decline in total monthly reservations.

Management should distinguish calendar-length effects
from material changes in underlying reservation demand.

![Historical demand and final forecast](../figures/08_future_forecast_uncertainty.png)

## 3. Forecast model performance

Four forecasting families were compared:
Seasonal Naive, ARIMA, SARIMA and LSTM.

All models were evaluated using identical complete-month
forecast horizons and expanding historical windows.

The validation period contained 92 observations across
May-July 2026. The independent test contained 92 observations
across August-October 2026.

| model | Validation MAE | Test MAE | Test RMSE | Test WAPE % | Test daily bias | Monthly MAE |
| --- | --- | --- | --- | --- | --- | --- |
| SARIMA | 11.7728 | 12.9579 | 15.6810 | 11.7509 | -10.4189 | 319.5136 |
| Seasonal Naive | 12.6196 | 13.7500 | 17.4428 | 12.4692 | -7.6848 | 274.3333 |
| LSTM | 15.1870 | 12.9650 | 15.9422 | 11.7574 | -8.2246 | 252.2209 |
| ARIMA | 15.9552 | 15.7415 | 19.7496 | 14.2751 | -9.4254 | 289.0471 |

SARIMA was selected before independent testing using
the lowest pooled daily validation MAE of
11.7728 bookings.

Its independent test MAE was
12.9579, improving on Seasonal Naive
by 5.76%.

Test MAE changed by
+10.07%
relative to validation.

LSTM achieved a test MAE of 12.9650,
which is very close to SARIMA. LSTM also achieved
monthly aggregate MAE of
252.22, compared with
SARIMA's 319.51.

This demonstrates that daily forecast accuracy and
monthly aggregate planning accuracy need not produce
the same model ranking.

The small difference between SARIMA and LSTM test MAE
does not independently establish statistically
significant superiority.

The original model selection remains frozen.
No test-based reselection was performed.

![Validation comparison](../figures/06_validation_model_comparison.png)

![LSTM training history](../figures/05_lstm_training_history.png)

![Independent backtesting](../figures/07_actual_vs_predicted_backtest.png)

## 4. Demand concentration and operational readiness

The historical high-demand threshold is
116 daily bookings, derived from the original
training period's 90th percentile.

November contains
13 predicted high-demand days,
representing 43.33%
of calendar days.

These dates account for
1,660.62 bookings,
or 48.39%
of total expected reservations.

The nine weekend days contribute
1,179.98 expected bookings,
representing 34.39%
of monthly demand.

Average weekend demand is
131.11 bookings compared
with 107.22 on weekdays,
a premium of 22.28%.

The highest point forecast is
135.23 bookings on
2026-11-07, 2026-11-14, 2026-11-21, 2026-11-28.

### Peak-date planning table

| forecast_date | day_of_week | predicted_bookings | lower_bound | upper_bound | assumed_base_agent_shifts |
| --- | --- | --- | --- | --- | --- |
| 2026-11-01 | Sunday | 127.66 | 102.39 | 152.92 | 3 |
| 2026-11-06 | Friday | 120.16 | 94.36 | 145.96 | 3 |
| 2026-11-07 | Saturday | 135.23 | 109.43 | 161.04 | 3 |
| 2026-11-08 | Sunday | 127.85 | 101.29 | 154.41 | 3 |
| 2026-11-13 | Friday | 120.16 | 93.57 | 146.75 | 3 |
| 2026-11-14 | Saturday | 135.23 | 108.64 | 161.83 | 3 |
| 2026-11-15 | Sunday | 127.85 | 100.52 | 155.17 | 3 |
| 2026-11-20 | Friday | 120.16 | 92.80 | 147.52 | 3 |
| 2026-11-21 | Saturday | 135.23 | 107.88 | 162.59 | 3 |
| 2026-11-22 | Sunday | 127.85 | 99.78 | 155.92 | 3 |
| 2026-11-27 | Friday | 120.16 | 92.06 | 148.26 | 3 |
| 2026-11-28 | Saturday | 135.23 | 107.13 | 163.34 | 3 |
| 2026-11-29 | Sunday | 127.85 | 99.05 | 156.65 | 3 |

These are booking-receipt dates and must not be interpreted
as dates of physical occupancy or hotel stays.

Reservation-processing schedules should prioritize
the expected concentration of demand, subject to actual
staff availability and verified handling requirements.

## 5. Forecast risk investigation

Actual test bookings totalled
10,145.

SARIMA produced a net aggregate underforecast of
958.54 bookings, with signed daily bias
of -10.4189 and percentage bias of
-9.45%.

It underestimated demand on 76 of
92 test days, representing
82.61% of observations.

High-demand MAE was 17.4118, compared
with 10.3470 on regular-demand days.

High-demand errors were therefore
68.28% greater.

High-demand days accounted for
61.29% of net underforecasting.

Of 34 actual high-demand days,
the model identified 17 and
missed 17.

Peak precision was 77.27%,
while peak recall was 50.00%.

### Largest daily forecasting errors

| forecast_date | day_of_week | forecast_lead | actual | predicted | error | absolute_error |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-09-19 | Saturday | 19 | 153 | 117.45 | -35.55 | 35.55 |
| 2026-09-04 | Friday | 4 | 134 | 101.86 | -32.14 | 32.14 |
| 2026-09-25 | Friday | 25 | 134 | 101.86 | -32.14 | 32.14 |
| 2026-09-17 | Thursday | 17 | 120 | 87.99 | -32.01 | 32.01 |
| 2026-10-28 | Wednesday | 28 | 129 | 97.97 | -31.03 | 31.03 |
| 2026-10-17 | Saturday | 17 | 157 | 128.26 | -28.74 | 28.74 |
| 2026-08-06 | Thursday | 6 | 113 | 84.27 | -28.73 | 28.73 |
| 2026-08-23 | Sunday | 23 | 134 | 105.56 | -28.44 | 28.44 |
| 2026-09-24 | Thursday | 24 | 116 | 87.99 | -28.01 | 28.01 |
| 2026-09-07 | Monday | 7 | 109 | 82.18 | -26.82 | 26.82 |

Management should not rely exclusively on point-forecast
peak flags when allocating operational resources.

The observed net underforecast is a forecasting volume
difference. It does not represent actual lost reservations,
confirmed service failures or measured financial losses.

## 6. Forecast uncertainty

The final SARIMA model provides nominal 95% daily
model-based prediction intervals.

Independent test coverage was
89.13%:
82 of
92 observations.

There were 10 upper-bound misses
and 0 lower-bound misses.

Observed coverage was 5.87 percentage
points below the nominal level.

All misses being above the upper bound reinforces the
observed underforecasting concern, but does not establish
its external causes.

November's average daily interval width is
54.13 bookings.

An additional 17
regular point-forecast days have upper bounds reaching
the high-demand threshold.

These intervals are model-dependent and do not guarantee
future coverage. Remaining residual serial dependence
and structural demand changes may weaken reliability.

Daily lower and upper bounds must not be summed and
reported as a statistically valid monthly 95% interval.

The test observations were not used to recalibrate
the intervals.

## 7. Demand sensitivity and capacity scenarios

The following are operational assumptions rather than
estimated statistical prediction intervals.

Low demand assumes a 10% reduction from the point forecast.
High demand assumes a 10% increase. The additional stress
scenario assumes a 20% increase.

Assume 6 minutes of manual handling
per reservation, a 8-hour paid shift,
75% productive time and
INR 300 per paid labour hour.

The resulting capacity is
60 bookings per agent-shift.

Daily shift requirements are rounded upward, while
forecast values remain unrounded.

### Monthly planning scenarios

| scenario | Bookings | Handling hours | Agent-shifts | Roster cost INR | Extra shifts vs base |
| --- | --- | --- | --- | --- | --- |
| Low demand | 3,088.37 | 308.84 | 64 | 153,600.00 | -9 |
| Base forecast | 3,431.52 | 343.15 | 73 | 175,200.00 | 0 |
| High demand | 3,774.67 | 377.47 | 77 | 184,800.00 | 4 |
| Stress demand | 4,117.83 | 411.78 | 90 | 216,000.00 | 17 |

### Contingency capacity requirements

| scenario | Days exceeding base capacity | Modeled shortfall bookings | Roster cost change INR | Planned capacity utilization % |
| --- | --- | --- | --- | --- |
| Low demand | 0 | 0.00 | -21,600.00 | 80.43 |
| Base forecast | 0 | 0.00 | 0.00 | 78.35 |
| High demand | 4 | 1.57 | 9,600.00 | 81.70 |
| Stress demand | 17 | 85.09 | 40,800.00 | 76.26 |

Under the high-demand scenario, expected reservations
increase by 343.15
relative to base.

This adds 34.32
productive handling hours and
4 agent-shifts.

The illustrative additional roster expenditure is
INR 9,600.00.

Under the stress scenario, an additional
17 agent-shifts
and INR 40,800.00
of illustrative expenditure would be required.

If the base roster were retained, the high-demand scenario
would exceed daily planned capacity on
4 days.

The stress scenario would exceed base daily capacity on
17 days.

The nominal upper forecast bound exceeds the base
daily roster capacity on 17 dates.

This is a daily exposure indicator, not the probability
of a monthly staffing shortage.

The base roster's available capacity cannot necessarily
be transferred from quiet dates to busy dates. Accordingly,
daily capacity requirements are evaluated separately before
aggregating monthly assignments.

### Weekday staffing profile

| day_of_week | days | predicted_bookings | daily_average | monthly_agent_shifts | maximum_daily_shifts |
| --- | --- | --- | --- | --- | --- |
| Monday | 5 | 507.07 | 101.41 | 10 | 2 |
| Tuesday | 4 | 400.91 | 100.23 | 8 | 2 |
| Wednesday | 4 | 425.14 | 106.28 | 8 | 2 |
| Thursday | 4 | 437.79 | 109.45 | 8 | 2 |
| Friday | 4 | 480.63 | 120.16 | 12 | 3 |
| Saturday | 4 | 540.94 | 135.23 | 12 | 3 |
| Sunday | 5 | 639.04 | 127.81 | 15 | 3 |

## 8. Financial and workload implications

October's estimated productive reservation-handling
workload was 359.60 staff-hours under
the stated assumptions.

November's base workload is 343.15
staff-hours, a change of -16.45 hours.

The corresponding illustrative handling-time cost
equivalent is INR -4,934.32
if each productive handling hour is valued at INR
300.

This is a simplified valuation using the assumed hourly
rate, not an estimate of the change in paid payroll hours.
Existing paid staff commitments may remain unchanged.

The whole-shift base roster requires
73 agent-shifts and
584 paid staff-hours,
with illustrative expenditure of
INR 175,200.00.

The modeled monthly reservation-processing capacity is
4,380 bookings.

Forecast demand represents
78.35%
of that capacity.

This is a hypothetical processing-capacity utilization
measure, not measured employee utilization or occupancy.

An agent-shift is one staffing assignment, not a
unique employee. The simplified model does not account
for labour rules, leave, intraday peaks, minimum staffing,
parallel duties or actual employee availability.

If bookings are largely automated, manual workload
could be substantially lower.

All costs and staffing values require operational
validation before implementation.

No occupancy, realized revenue, confirmed financial loss
or actual cost savings are estimated.

## 9. Ranked business issues and management action plan

Priorities, owners and timelines are proposed planning
recommendations, not actual management commitments.

| priority | issue | evidence | recommended_action | proposed_owner | proposed_timeline | success_indicator |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Systematic underforecasting | 958.54 net bookings underforecast; 76/92 test days underestimated. | Review capacity weekly and maintain flexible contingency resources. | Operations Manager | Before planning cycle; weekly review | Absolute forecast bias <= 5% |
| 2 | Missed high-demand days | Peak recall 50.00%; 17 missed peaks. | Review Friday-Sunday coverage and investigate alternative peak alerts. | Reservations Manager | Before peak periods | Peak recall >= 70%; precision >= 70% |
| 3 | Concentrated workload | 13 dates represent 48.39% of forecast demand. | Prioritize booking-support coverage and confirm real employee productivity. | Reservations Manager | Before each monthly roster | Reservation backlog and response SLA |
| 4 | Interval undercoverage | Observed coverage 89.13%; 10 upper-bound misses. | Monitor coverage and investigate recalibration using new validation data. | Analytics Lead | Monthly | Coverage >= 90% initially; monitor interval width |
| 5 | Daily versus monthly accuracy | SARIMA daily MAE 12.9579; LSTM monthly MAE 252.22. | Retain frozen SARIMA selection and monitor LSTM and Seasonal Naive challengers. | Business Analytics Team | Monthly | MAE <= 12; monthly total MAE <= 275 |
| 6 | Unobserved external demand drivers | Synthetic univariate data and remaining residual serial dependence. | Collect verified events, promotions, holidays and channel-level demand data. | Revenue Management Team | Within 30 days of adoption | Completeness of candidate demand-driver data |

## 10. Management success tracking

| kpi | current_test_result | proposed_target | frequency |
| --- | --- | --- | --- |
| Daily MAE | 12.9579 | <= 12 bookings/day | Weekly |
| WAPE | 11.7509 | <= 10% | Weekly |
| Absolute bias percentage | 9.4484 | <= 5% | Weekly |
| Monthly total MAE | 319.5136 | <= 275 bookings | Monthly |
| Peak recall | 50.0000 | >= 70% | Monthly |
| Peak precision | 77.2727 | >= 70% | Monthly |
| Prediction interval coverage | 89.1304 | >= 90% initially | Monthly |

These targets are proposed improvement objectives,
not guaranteed model performance.

Operational response SLA, booking-support backlog,
handling time, actual staff utilization and overtime
should also be measured once reliable operational
data is available.

Future peak-alert improvements should be evaluated on
new validation observations rather than optimized
against the completed independent test.

## 11. Model limitations and reproducibility

- The dataset is synthetic and univariate.
- November actual observations are unavailable.
- Weekly seasonality is explicitly represented, but holidays,
  promotions and special events are not separately modeled.
- The selected SARIMA retains residual serial dependence.
- The LSTM uses one-step training followed by recursive
  monthly forecasts, with potential error accumulation.
- The three-month test period is relatively short.
- Forecast intervals are conditional on model assumptions.
- Scenario costs and staffing requirements are hypothetical.
- Additional model experiments should use new validation
  periods rather than repeatedly optimizing against this test.

### Validation evidence recovery

Three validation JSON reports were regenerated following
an accidental rerun of earlier development cells.

All four original validation prediction CSVs retained
their original SHA-256 fingerprints.

The regenerated reports passed configuration verification
and 66 metric comparisons against the original selection
evidence and independently recalculated forecast metrics.

The original model-selection lock was preserved.
The final forecasting model fingerprint was verified.
No model reselection was performed.

The original JSON byte content was not reconstructed.
The separate selection_evidence_recovery.json records
the accepted regenerated report fingerprints and the
scope of analytical equivalence verification.

## 12. Management decision required

Approve a forecasting-informed operational planning
approach using the SARIMA point forecast as a base
planning input.

Prioritize high-demand dates, verify the stated workload
and labour assumptions, and assess flexible capacity for
the high and stress scenarios.

Monitor incoming reservations and signed forecast errors
weekly. Reassess model suitability monthly against
Seasonal Naive and other retained challengers.

Investigate material changes in demand using verified
operational evidence rather than attributing forecast
errors to unobserved events.

The forecasting system supports management judgment.
It does not replace operational or financial controls.
