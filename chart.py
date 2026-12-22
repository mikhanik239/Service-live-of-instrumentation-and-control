import json
from datetime import datetime
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def lifetime_days(item):
    in_date = datetime.strptime(item["InDate"], "%d.%m.%Y")
    br_date = datetime.strptime(item["BrDate"], "%d.%m.%y")
    return (br_date - in_date).days


def make_lifetime_chart(json_path, output_png):
    json_path = Path(json_path)
    output_png = Path(output_png)

    with json_path.open(encoding="utf-8") as f:
        data = json.load(f)

    lifetimes = [lifetime_days(item) for item in data["items"]]
    lifetimes = [round(d / 1000) * 100 for d in lifetimes]

    counts = Counter(lifetimes)
    sorted_days = sorted(counts)

    output_png.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(10, 6))
    plt.bar([str(d) for d in sorted_days], [counts[d] for d in sorted_days])
    plt.xlabel("Время жизни, дней")
    plt.ylabel("Количество элементов")
    plt.title("Распределение времени жизни элементов")
    plt.tight_layout()
    plt.savefig(output_png)
    plt.close()

    return output_png