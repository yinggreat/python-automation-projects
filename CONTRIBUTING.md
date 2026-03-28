# Contributing

Thanks for helping improve this automation teaching repository.

## Good Contributions

- new office workflow examples
- clearer CLI help text
- safer file handling logic
- README improvements and screenshots

## Contribution Rules

- prioritize practical business scenarios over toy demos
- keep the code readable for learners seeing automation for the first time
- do not add destructive filesystem behavior without careful safeguards
- update `CHANGELOG.md` for visible changes

## Local Checks

```bash
python src/automation_tools/cli.py sales-report sample_data/sales.csv --output examples/sales_report.md
python src/automation_tools/cli.py format-notes sample_data/meeting_notes.txt --output examples/meeting_minutes.md
```
