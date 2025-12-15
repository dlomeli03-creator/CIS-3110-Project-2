import csv
import random
from pathlib import Path

random.seed(42)

BASE = Path(__file__).parent
DATA_DIR = BASE / "data"
DATA_DIR.mkdir(exist_ok=True)

# 1) monthly_sales.csv (line chart)
months = [
    "2024-01","2024-02","2024-03","2024-04","2024-05","2024-06",
    "2024-07","2024-08","2024-09","2024-10","2024-11","2024-12"
]
monthly_sales = []
base_rev = 42000
for i, m in enumerate(months):
    seasonal = 1.0 + (0.08 if m.endswith("-06") or m.endswith("-07") else 0.0)
    trend = 1.0 + (i * 0.015)
    noise = random.randint(-2500, 2500)
    revenue = int(base_rev * seasonal * trend + noise)
    monthly_sales.append((m, revenue))

with open(DATA_DIR / "monthly_sales.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["month", "revenue"])
    w.writerows(monthly_sales)

# 2) fish_sales.csv (bar chart)
fish_types = ["Clownfish", "Yellow Tang", "Royal Gramma", "Firefish", "Watchman Goby", "Chromis"]
fish_rows = [(ft, random.randint(80, 260)) for ft in fish_types]

with open(DATA_DIR / "fish_sales.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["fish_type", "units_sold"])
    w.writerows(fish_rows)

# 3) coral_revenue.csv (pie chart)
coral_types = ["Zoanthids", "Frogspawn", "Hammer", "Torch", "Mushrooms", "Acans"]
coral_rows = [(ct, random.randint(5000, 18000)) for ct in coral_types]

with open(DATA_DIR / "coral_revenue.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["coral_type", "revenue"])
    w.writerows(coral_rows)

# 4) tank_sizes.csv (scatter chart distribution)
tank_sizes = []
for _ in range(180):
    r = random.random()
    if r < 0.18:
        size = random.choice([10, 15, 20])
    elif r < 0.75:
        size = random.choice([29, 32, 40, 45, 55])
    else:
        size = random.choice([65, 75, 90, 120, 150])
    tank_sizes.append(size)

with open(DATA_DIR / "tank_sizes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["tank_size_gallons"])
    for s in tank_sizes:
        w.writerow([s])

# 5) livestock_health.csv (radar chart)
health_categories = ["Fish Survival", "Coral Survival", "Water Quality", "Customer Satisfaction", "Returns Rate"]
health_scores = [
    random.randint(70, 95),
    random.randint(65, 92),
    random.randint(72, 98),
    random.randint(75, 97),
    random.randint(55, 85)
]

with open(DATA_DIR / "livestock_health.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["category", "score"])
    for c, s in zip(health_categories, health_scores):
        w.writerow([c, s])

print("✅ Generated 5 CSV files in /data")
