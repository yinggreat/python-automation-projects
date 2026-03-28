from __future__ import annotations

from pathlib import Path


ACTION_KEYWORDS = ("需要", "安排", "确认", "跟进", "补一版", "prepare", "follow")
RISK_KEYWORDS = ("风险", "问题", "延迟", "待修复", "blocked", "issue")


def read_notes(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def classify_notes(lines: list[str]) -> dict[str, list[str] | str]:
    title = lines[0]
    items = [line.lstrip("- ").strip() for line in lines[1:]]

    actions = [item for item in items if any(keyword in item for keyword in ACTION_KEYWORDS)]
    risks = [item for item in items if any(keyword in item for keyword in RISK_KEYWORDS)]
    highlights = [item for item in items if item not in actions and item not in risks]

    return {
        "title": title,
        "actions": actions,
        "risks": risks,
        "highlights": highlights,
    }


def build_minutes_markdown(summary: dict[str, list[str] | str]) -> str:
    lines = [
        f"# {summary['title']}",
        "",
        "## 本周重点",
    ]

    for item in summary["highlights"]:
        lines.append(f"- {item}")

    lines.extend(["", "## 待跟进事项"])
    for item in summary["actions"]:
        lines.append(f"- {item}")

    lines.extend(["", "## 风险与阻塞"])
    if summary["risks"]:
        for item in summary["risks"]:
            lines.append(f"- {item}")
    else:
        lines.append("- 暂无显著风险，建议人工复核。")

    lines.extend(
        [
            "",
            "## 讲师提示",
            "- 这个案例适合讲解文本清洗、规则提取和 Markdown 输出。",
        ]
    )
    return "\n".join(lines) + "\n"


def write_minutes(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
