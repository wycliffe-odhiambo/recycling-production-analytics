# ♻️ Recycling Plant Production & Quality Analytics

**Tools:** Python · pandas · matplotlib · seaborn · statsmodels

A plastic-recycling plant makes fencing posts on three lines over day and night shifts. This project answers: **where is output being lost, and what drives rejected posts?**

> The dataset is **simulated** (see `data/generate_data.py`) so it can be shared publicly. It mirrors the shift-level production logs a manufacturing plant keeps.

## Key findings
| Finding | Evidence |
|---|---|
| Line C is the bottleneck | ~56–70 min downtime per shift vs ~30–46 on A/B; ~12,500 posts lost to downtime in 2025 |
| Night shifts reject more posts | 5.5% vs 3.4% reject rate; +2.0 pts after controlling for moisture & line (p < 0.001) |
| Wet feedstock drives rejects | +0.6 pts reject rate per 1% moisture (OLS, p < 0.001) |

![Output by line](images/output_by_line.png)
![Moisture vs rejects](images/moisture_vs_rejects.png)

## Recommendations
1. Maintenance review on Line C.
2. Audit night-shift procedures and supervision.
3. Cost covered storage or a drying step for feedstock in rainy months.

## Run it
```bash
pip install pandas matplotlib seaborn statsmodels jupyter
python data/generate_data.py      # recreate the data
jupyter notebook notebooks/production_analysis.ipynb
```
