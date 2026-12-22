import csv
import json
from datetime import datetime
from pathlib import Path


def convert(csv_path, template_path, output_path):
    csv_path = Path(csv_path)
    template_path = Path(template_path)
    output_path = Path(output_path)

    with template_path.open(encoding="utf-8") as f:
        data = json.load(f)

    data["date"] = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        data["items"] = list(csv.DictReader(f))

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return data