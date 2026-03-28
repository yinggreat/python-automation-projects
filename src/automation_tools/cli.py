from __future__ import annotations

import argparse
from pathlib import Path

from file_tools import organize_files
from note_tools import build_minutes_markdown, classify_notes, read_notes, write_minutes
from report_tools import build_markdown_report, read_sales_rows, summarize_sales, write_markdown_report


def handle_organize(args: argparse.Namespace) -> None:
    moves = organize_files(Path(args.source), dry_run=args.dry_run)
    if not moves:
        print("No files found to organize.")
        return

    label = "Planned moves" if args.dry_run else "Completed moves"
    print(label)
    for source, target in moves:
        print(f"- {source.name} -> {target}")


def handle_sales_report(args: argparse.Namespace) -> None:
    rows = read_sales_rows(Path(args.csv_path))
    summary = summarize_sales(rows)
    report = build_markdown_report(summary)

    output_path = Path(args.output)
    write_markdown_report(output_path, report)
    print(f"Markdown report written to {output_path.resolve()}")


def handle_format_notes(args: argparse.Namespace) -> None:
    lines = read_notes(Path(args.input_path))
    summary = classify_notes(lines)
    markdown = build_minutes_markdown(summary)

    output_path = Path(args.output)
    write_minutes(output_path, markdown)
    print(f"Meeting minutes written to {output_path.resolve()}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Python automation demos")
    subparsers = parser.add_subparsers(dest="command", required=True)

    organize_parser = subparsers.add_parser("organize", help="Organize files by extension")
    organize_parser.add_argument("source", help="Folder to organize")
    organize_parser.add_argument("--dry-run", action="store_true", help="Preview moves without changing files")
    organize_parser.set_defaults(func=handle_organize)

    report_parser = subparsers.add_parser("sales-report", help="Generate a sales report from CSV")
    report_parser.add_argument("csv_path", help="Path to the sales CSV file")
    report_parser.add_argument("--output", default="sales_report.md", help="Markdown report output path")
    report_parser.set_defaults(func=handle_sales_report)

    notes_parser = subparsers.add_parser("format-notes", help="Convert raw notes into Markdown meeting minutes")
    notes_parser.add_argument("input_path", help="Path to the raw notes text file")
    notes_parser.add_argument("--output", default="meeting_minutes.md", help="Markdown output path")
    notes_parser.set_defaults(func=handle_format_notes)

    return parser


def main() -> None:
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
