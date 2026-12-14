"""Generate a SIMULATED dataset of daily production at a plastic-recycling
plant that turns recycled plastic into fencing posts. The data is synthetic
(made for practice) and does not describe any real company."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
lines = ["Line A", "Line B", "Line C"]
shifts = ["Day", "Night"]
rows = []
for d in dates:
    if d.dayofweek == 6:  # closed Sundays
        continue
    rainy = d.month in (3, 4, 5, 10, 11, 12) and rng.random() < 0.45
    for line in lines:
        for shift in shifts:
            age_factor = {"Line A": 1.0, "Line B": 0.92, "Line C": 0.80}[line]
            feed_kg = rng.normal(2400, 250) * (0.9 if rainy else 1.0)
            moisture = np.clip(rng.normal(6 + (4 if rainy else 0), 1.5), 1, 18)
            downtime = max(0, rng.gamma(1.4, 22) + (25 if line == "Line C" else 0)
                           + (15 if shift == "Night" else 0))
            run_hours = max(4, 11 - downtime / 60)
            posts = int(max(0, run_hours * 21 * age_factor + rng.normal(0, 8)))
            reject_rate = np.clip(0.03 + 0.006 * (moisture - 6)
                                  + (0.02 if shift == "Night" else 0)
                                  + rng.normal(0, 0.01), 0, 0.4)
            rejects = int(round(posts * reject_rate))
            rows.append(dict(date=d.date(), line=line, shift=shift,
                             feedstock_kg=round(feed_kg, 1),
                             moisture_pct=round(moisture, 2),
                             downtime_min=round(downtime, 1),
                             posts_produced=posts, posts_rejected=rejects,
                             rainy_day=int(rainy)))
pd.DataFrame(rows).to_csv("data/production_2025.csv", index=False)
print(len(rows), "rows written")
