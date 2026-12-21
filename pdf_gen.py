import json
from datetime import datetime
from pathlib import Path
from oicana import Template
from CSV_to_JSON import convert

BASE = Path(__file__).resolve().parent

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

dumps_dir = BASE / "PDF-ref" / "Dumps"
dumps_dir.mkdir(parents=True, exist_ok=True)

pdf_dir = BASE / "PDF_dumps"
pdf_dir.mkdir(parents=True, exist_ok=True)

out_json = dumps_dir / f"out_{stamp}.json"
out_pdf = pdf_dir / f"output_report_{stamp}.pdf"

template_bytes = (BASE / "report-0.1.0.zip").read_bytes()

report_data = convert(
    BASE / "in.csv",
    BASE / "PDF-ref" / "pdf-base" / "data.json",
    out_json,
)

with Template(template_bytes) as template:
    pdf_bytes = template.export(
        json_inputs={
            "report_data": json.dumps(report_data, ensure_ascii=False)
        }
    )

out_pdf.write_bytes(pdf_bytes)

print(f"JSON: {out_json}")
print(f"PDF:  {out_pdf}")