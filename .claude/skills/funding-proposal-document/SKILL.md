---
name: funding-proposal-document
description: Use when populating the PoC-Project-Plan.docx Word template with completed scratch markdown files — replacing {{placeholders}} with formatted content from scratch/ and saving to output/.
---

# funding-proposal-document

## Overview

Populate `template/PoC-Project-Plan.docx` with content from completed scratch markdown files, then save the result to `output/`. Uses `populate_template.py` which handles all formatting, tables, and Word styles.

## Prerequisites

All scratch files must exist before running:

| File | Source section |
|------|----------------|
| `scratch/executive_summary.md` | `{{executive_summary}}` |
| `scratch/project_success_criteria.md` | `{{project_success_criteria}}` |
| `scratch/assumptions.md` | `{{assumptions}}` |
| `scratch/scope.md` | `{{scope}}` |
| `scratch/solution_design.md` | `{{solution_design}}` |
| `scratch/deliverables.md` | `{{deliverables}}` |
| `scratch/bedrock_token_calculations.md` | `{{bedrock_token_calculations}}` |
| `scratch/bedrock_token_usage_1styear.md` | `{{bedrock_token_usage_1styear}}` |
| `scratch/production_ramp_up_plan.md` | `{{production_ramp_up_plan}}` |

## Running the Script

```bash
uv run python .claude/skills/funding-proposal-document/scripts/populate_template.py
```

Output: `output/PoC-Project-Plan-Populated.docx`

## Placeholder Formatting Rules

| Placeholder | Format | Special handling |
|-------------|--------|-----------------|
| `{{month}}` / `{{year}}` | Calibri Light 28pt | Auto-populated from current date |
| `{{executive_summary}}` | Calibri 11pt | No headings, paragraphs only |
| `{{project_success_criteria}}` | Calibri 11pt | Bullet points only, no headings |
| `{{assumptions}}` | Calibri 11pt | Bullet points only, no headings |
| `{{scope}}` | Calibri 11pt | Rendered as 2-column table: Week(s) / Project Phase |
| `{{solution_design}}` | Calibri 11pt | Heading 2 for `##`, numbered lists preserved |
| `{{deliverables}}` | Calibri 11pt | Rendered as 3-column table: Project Phase / Est. Completion Date / Deliverables |
| `{{bedrock_token_calculations}}` | Calibri 11pt | Heading 4 for all headings |
| `{{bedrock_token_usage_1styear}}` | Calibri 11pt | Heading 4 for all headings |
| `{{production_ramp_up_plan}}` | Calibri 11pt | Heading 3 for `##`, Heading 4 for `###` |

## Scope Markdown Format

`scope.md` must use this exact structure for the table parser:

```markdown
Week(s): 1
Phase 0: Environment Setup

Week(s): 2 - 5
Phase 1: Feature Development
- Sub-task one
- Sub-task two
```

## Deliverables Markdown Format

`deliverables.md` must use this exact structure for the table parser:

```markdown
Phase 1: Discovery
Est. Completion Date: Week 4
Deliverables:
- Architecture design document
- Initial prototype

Phase 2: Build
Est. Completion Date: Week 10
Deliverables:
- Working solution
```

## Troubleshooting

**Script errors on missing scratch file** — run the `create-funding-proposal` skill first to generate all scratch files.

**Placeholder not replaced** — confirm the placeholder text in the .docx exactly matches (e.g. `{{scope}}` not `{{ scope }}`).

**Wrong heading level** — check `heading_style_map` in `.claude/skills/funding-proposal-document/scripts/populate_template.py` for that section; the map converts markdown heading levels to Word styles.

**Table not rendering** — verify `scope.md` uses `Week(s):` prefix and `deliverables.md` uses `Phase` prefix exactly as shown above.
