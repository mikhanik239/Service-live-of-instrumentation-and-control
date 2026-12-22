import json
from datetime import datetime
from pathlib import Path
from oicana import Template
from CSV_to_JSON import convert
from chart import make_lifetime_chart


class BlobInput:
    def __init__(self, data: bytes, metadata: dict):
        self.data = data
        self.metadata = metadata


BASE = Path(__file__).resolve().parent

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

dumps_dir = BASE / "PDF-ref" / "Dumps"
pdf_dir = BASE / "PDF_dumps"
images_dir = BASE / "DIA_dumps"

for d in (dumps_dir, pdf_dir, images_dir):
    d.mkdir(parents=True, exist_ok=True)

out_json = dumps_dir / f"out_{stamp}.json"
out_pdf = pdf_dir / f"output_report_{stamp}.pdf"
stamp_image_path = images_dir / f"stamp_{stamp}.png"

template_bytes = (BASE / "report-0.1.0.zip").read_bytes()

report_data = convert(
    BASE / "in.csv",
    BASE / "PDF-ref" / "pdf-base" / "data.json",
    out_json,
)

make_lifetime_chart(out_json, stamp_image_path)

with Template(template_bytes) as template:
    pdf_bytes = template.export(
        json_inputs={
            "report_data": json.dumps(report_data, ensure_ascii=False)
        },
        blob_inputs={
            "stamp_image": BlobInput(
                stamp_image_path.read_bytes(),
                {"image_format": stamp_image_path.suffix.lstrip(".").lower()}
            )
        }
    )

out_pdf.write_bytes(pdf_bytes)

print(f"JSON:        {out_json}")
print(f"PDF:         {out_pdf}")
print(f"Stamp image: {stamp_image_path}")