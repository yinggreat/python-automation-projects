from __future__ import annotations

from collections import defaultdict
from csv import DictReader
from pathlib import Path


def read_sales_rows(csv_path: Path) -> list[dict]:
    with csv_path.open("r", encoding="utf-8", newline="") as file:
        return list(DictReader(file))


def summarize_sales(rows: list[dict]) -> dict:
    revenue_by_region: dict[str, float] = defaultdict(float)
    revenue_by_product: dict[str, float] = defaultdict(float)
    total_units = 0
    total_revenue = 0.0

    for row in rows:
        quantity = int(row["quantity"])
        unit_price = float(row["unit_price"])
        revenue = quantity * unit_price

        revenue_by_region[row["region"]] += revenue
        revenue_by_product[row["product"]] += revenue
        total_units += quantity
        total_revenue += revenue

    return {
        "total_units": total_units,
        "total_revenue": round(total_revenue, 2),
        "revenue_by_region": dict(sorted(revenue_by_region.items())),
        "revenue_by_product": dict(sorted(revenue_by_product.items())),
        "top_region": max(revenue_by_region, key=revenue_by_region.get),
        "top_product": max(revenue_by_product, key=revenue_by_product.get),
    }


def build_markdown_report(summary: dict) -> str:
    lines = [
        "# Sales Automation Report",
        "",
        f"- Total units sold: {summary['total_units']}",
        f"- Total revenue: {summary['total_revenue']:.2f}",
        f"- Top region: {summary['top_region']}",
        f"- Top product: {summary['top_product']}",
        "",
        "## Revenue By Region",
    ]

    for region, revenue in summary["revenue_by_region"].items():
        lines.append(f"- {region}: {revenue:.2f}")

    lines.append("")
    lines.append("## Revenue By Product")
    for product, revenue in summary["revenue_by_product"].items():
        lines.append(f"- {product}: {revenue:.2f}")

    return "\n".join(lines) + "\n"


def write_markdown_report(output_path: Path, report: str) -> None:
    output_path.write_text(report, encoding="utf-8")
