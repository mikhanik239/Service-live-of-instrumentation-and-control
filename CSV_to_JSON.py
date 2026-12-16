import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path
def convert(csv_path: Path, template_path: Path, output_path: Path) -> None:
    with template_path.open("r", encoding="utf-8") as f:
        template = json.load(f)
    now = datetime.now()
    template["date"] = now.strftime("%d.%m.%Y %H:%M:%S")
    items = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"CSV пустой или без заголовка: {csv_path}")
        template_keys = list(template["items"][0].keys()) if template.get("items") else []
        for row in reader:
            if template_keys:
                items.append({k: row.get(k, "") for k in template_keys})
            else:
                items.append(dict(row))
    template["items"] = items
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(template, f, ensure_ascii=False, indent=2)
    print(f"OK: {len(items)} записей -> {output_path}")