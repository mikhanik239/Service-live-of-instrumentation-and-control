import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "in.csv"

random.seed(42)

N = 1800
START_ID = 111111
ID_STEP = 1

# InDate: случайная дата с 1970 по 2020
start_in = datetime(1970, 1, 1)
end_in = datetime(2020, 12, 31)

# BrDate: InDate + случайный срок жизни (от 1 дня до ~40 лет)
min_life_days = 1
max_life_days = 40 * 365

rows = []
for i in range(N):
    item_id = START_ID + i * ID_STEP

    in_date = start_in + timedelta(
        days=random.randint(0, (end_in - start_in).days)
    )
    life_days = random.randint(min_life_days, max_life_days)
    br_date = in_date + timedelta(days=life_days)

    rows.append({
        "ID": str(item_id),
        "InDate": in_date.strftime("%d.%m.%Y"),
        "BrDate": br_date.strftime("%d.%m.%y"),
    })

with OUT.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["ID", "InDate", "BrDate"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Создан {OUT.name}: {len(rows)} строк")