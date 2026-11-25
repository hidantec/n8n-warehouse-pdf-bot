#!/usr/bin/env python3
"""
Standalone CSV -> Automated PDF Pricelist generator using local Gotenberg 8.
Can be executed directly or invoked from an n8n workflow / Telegram Bot pipeline.
"""
from __future__ import annotations

import csv
import html
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from uuid import uuid4

GOTENBERG_URL = "http://127.0.0.1:3000/forms/chromium/convert/html"


def build_html(csv_path: Path, template_path: Path) -> str:
    rows_html: list[str] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        items = list(reader)

    for row in items:
        stock = int(row.get("stock", 0) or 0)
        price = int(float(row.get("price", 0) or 0))
        if stock <= 0:
            badge = '<span class="badge-out">OUT OF STOCK</span>'
        elif stock <= 10:
            badge = '<span class="badge-low">LOW STOCK</span>'
        else:
            badge = '<span class="badge-ok">READY</span>'

        rows_html.append(
            "<tr>"
            f"<td><strong>{html.escape(row.get('sku', ''))}</strong></td>"
            f"<td>{html.escape(row.get('name', ''))}</td>"
            f"<td>{html.escape(row.get('category', ''))}</td>"
            f'<td class="num">{stock:,}</td>'
            f'<td class="num">Rp {price:,}</td>'
            f"<td>{badge}</td>"
            "</tr>"
        )

    template = template_path.read_text(encoding="utf-8")
    return (
        template.replace("{{GENERATED_AT}}", datetime.now().strftime("%Y-%m-%d %H:%M"))
        .replace("{{TOTAL_ITEMS}}", str(len(items)))
        .replace("{{TABLE_ROWS}}", "\n".join(rows_html))
    )


def render_pdf(html_content: str, output_pdf: Path, url: str = GOTENBERG_URL) -> None:
    boundary = f"----GotenbergBoundary{uuid4().hex}"
    parts = [
        (
            f"--{boundary}\r\n"
            'Content-Disposition: form-data; name="files"; filename="index.html"\r\n'
            "Content-Type: text/html; charset=utf-8\r\n\r\n"
        ).encode("utf-8")
        + html_content.encode("utf-8")
        + b"\r\n",
        (
            f"--{boundary}\r\n"
            'Content-Disposition: form-data; name="printBackground"\r\n\r\ntrue\r\n'
        ).encode("utf-8"),
        (
            f"--{boundary}\r\n"
            'Content-Disposition: form-data; name="preferCssPageSize"\r\n\r\ntrue\r\n'
        ).encode("utf-8"),
        f"--{boundary}--\r\n".encode("utf-8"),
    ]
    body = b"".join(parts)
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        output_pdf.write_bytes(resp.read())


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "samples" / "sample_stock.csv"
    out_pdf = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "pricelist_output.pdf"
    template_path = root / "templates" / "pricelist.html"

    html_doc = build_html(csv_path, template_path)
    render_pdf(html_doc, out_pdf)
    print(f"Generated PDF successfully: {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
