import json
from pathlib import Path
from oicana import Template
template_bytes = Path("report-0.1.0.zip").read_bytes()
report_data = {
    "title": "Отчет работы КИП",
    "date": "11.12.2026",
    "items": [
        { "ID": "111111", "InDate": "01.01.1970", "BrDate": "11.12.26" },
        {"ID": "111111", "InDate": "01.01.1970", "BrDate": "11.12.26"},
        { "ID": "111112", "InDate": "01.01.1970", "BrDate": "11.11.26" },
        { "ID": "111113", "InDate": "01.01.1970", "BrDate": "11.10.26" }
    ]
}
with Template(template_bytes) as template:
    pdf_bytes = template.export(
        json_inputs={
            "report_data": json.dumps(report_data, ensure_ascii=False)
        }
    )
Path("output_report.pdf").write_bytes(pdf_bytes)
print("PDF создан: output_report.pdf")