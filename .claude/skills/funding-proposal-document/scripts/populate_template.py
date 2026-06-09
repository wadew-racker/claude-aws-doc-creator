#!/usr/bin/env python3
"""Populate PoC-Project-Plan.docx template with content from markdown files."""

import re
import copy
from pathlib import Path
from datetime import datetime
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree

# ── Constants ────────────────────────────────────────────────────────────────
# Project root: scripts/ → funding-proposal-document/ → skills/ → .claude/ → project root
PROJECT_ROOT  = Path(__file__).resolve().parents[3]
TEMPLATE_PATH = str(PROJECT_ROOT / "template" / "PoC-Project-Plan.docx")
OUTPUT_PATH   = str(PROJECT_ROOT / "output" / "PoC-Project-Plan-Populated.docx")

NOW = datetime(2026, 3, 6)           # from environment_details
MONTH = NOW.strftime("%B")           # March
YEAR  = str(NOW.year)                # 2026

CALIBRI_BODY    = "Calibri"
CALIBRI_HEADING = "Calibri Light"
BODY_SIZE       = Pt(11)

# ── Helpers ──────────────────────────────────────────────────────────────────

def read_md(path):
    with open(PROJECT_ROOT / path, encoding="utf-8") as f:
        return f.read()

def strip_title(text):
    """Remove the first # heading line from markdown text."""
    lines = text.splitlines()
    # drop first non-empty heading line
    for i, line in enumerate(lines):
        if line.startswith("# "):
            lines.pop(i)
            break
    # strip leading blank lines
    while lines and not lines[0].strip():
        lines.pop(0)
    return "\n".join(lines)

def set_run_font(run, font_name, size, bold=False):
    run.font.name = font_name
    run.font.size = size
    run.bold = bold
    # Force theme font override
    r = run._r
    rPr = r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)
    existing = rPr.find(qn("w:rFonts"))
    if existing is not None:
        rPr.remove(existing)
    rPr.insert(0, rFonts)

def para_insert_after(ref_para, new_para):
    """Insert new_para XML immediately after ref_para XML."""
    ref_para._p.addnext(new_para._p)

def para_insert_before(ref_para, new_para):
    """Insert new_para XML immediately before ref_para XML."""
    ref_para._p.addprevious(new_para._p)

def remove_para(para):
    p = para._p
    p.getparent().remove(p)

def add_paragraph_after(doc, ref_para, text="", style="Normal"):
    """Create a new paragraph with given style and insert after ref_para."""
    new_p = OxmlElement("w:p")
    # We'll build it properly via docx API then move it
    new_para = doc.add_paragraph(text, style=style)
    ref_para._p.addnext(new_para._p)
    return new_para

def insert_table_after(doc, ref_para, rows, cols):
    """Insert a table after ref_para. Returns the table."""
    tbl = doc.add_table(rows=rows, cols=cols)
    ref_para._p.addnext(tbl._tbl)
    return tbl

def style_table_cell(cell, text, font_name=CALIBRI_BODY, size=BODY_SIZE,
                     bold=False, bg_color=None):
    """Set text and formatting in a table cell."""
    cell.text = ""
    para = cell.paragraphs[0]
    run = para.add_run(text)
    set_run_font(run, font_name, size, bold=bold)
    if bg_color:
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), bg_color)
        tcPr.append(shd)

def set_table_style(table, style="Table Grid"):
    try:
        table.style = style
    except Exception:
        pass

# ── Markdown parsers ──────────────────────────────────────────────────────────

def parse_bullet_list(md_text):
    """Return list of bullet strings (stripping leading '- ')."""
    bullets = []
    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith("- "):
            bullets.append(s[2:])
    return bullets

def parse_scope_table(md_text):
    """Parse scope.md into list of (week_range, phase_description) tuples."""
    rows = []
    lines = md_text.splitlines()
    i = 0
    current_week = None
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("Week(s):"):
            current_week = line.replace("Week(s):", "").strip()
            # next non-empty line is the phase name
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines):
                phase_name = lines[i].strip()
                # collect bullet details
                details = []
                i += 1
                while i < len(lines):
                    s = lines[i].strip()
                    if s.startswith("Week(s):") or s.startswith("Phase ") and not s.startswith("- "):
                        break
                    if s.startswith("- "):
                        details.append(s[2:])
                    i += 1
                phase_text = phase_name
                if details:
                    phase_text += "\n" + "\n".join(f"• {d}" for d in details)
                rows.append((current_week, phase_text))
        else:
            i += 1
    return rows

def parse_deliverables_table(md_text):
    """Parse deliverables.md into list of (phase, est_date, deliverables_text)."""
    rows = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("Phase"):
            phase = line
            est_date = ""
            deliverables = []
            i += 1
            while i < len(lines):
                s = lines[i].strip()
                if s.startswith("Est. Completion Date:"):
                    est_date = s.replace("Est. Completion Date:", "").strip()
                elif s == "Deliverables:":
                    pass
                elif s.startswith("- "):
                    deliverables.append(s[2:])
                elif s.startswith("Phase") and s != line:
                    break
                i += 1
            rows.append((phase, est_date, deliverables))
        else:
            i += 1
    return rows

def parse_md_sections(md_text, heading_prefix="##"):
    """
    Parse markdown into list of (heading_level, heading_text, body_text) tuples.
    heading_prefix controls which level headings to break on.
    Returns list of dicts: {type: 'heading'|'body'|'table', ...}
    """
    blocks = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        # Detect heading
        heading_match = re.match(r'^(#{1,6})\s+(.*)', line)
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2).strip()
            blocks.append({"type": "heading", "level": level, "text": text})
            i += 1
        # Detect markdown table
        elif line.strip().startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            blocks.append({"type": "table", "lines": table_lines})
        # Detect bullet
        elif line.strip().startswith("- "):
            bullets = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                bullets.append(lines[i].strip()[2:])
                i += 1
            blocks.append({"type": "bullets", "items": bullets})
        # Detect numbered list
        elif re.match(r'^\d+\.', line.strip()):
            items = []
            while i < len(lines) and re.match(r'^\d+\.', lines[i].strip()):
                items.append(re.sub(r'^\d+\.\s*', '', lines[i].strip()))
                i += 1
            blocks.append({"type": "numbered", "items": items})
        # Normal paragraph text (group consecutive lines)
        elif line.strip():
            para_lines = []
            while i < len(lines):
                s = lines[i].strip()
                if not s:
                    break
                if (s.startswith("|") or s.startswith("- ") or
                        re.match(r'^#{1,6}\s', s) or re.match(r'^\d+\.', s)):
                    break
                para_lines.append(lines[i])
                i += 1
            blocks.append({"type": "para", "text": " ".join(para_lines)})
        else:
            i += 1
    return blocks

def parse_md_table(lines):
    """Parse markdown table lines into (headers, rows)."""
    headers = []
    rows = []
    for line in lines:
        if re.match(r'^\s*\|[-: |]+\|\s*$', line):
            continue  # separator
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not headers:
            headers = cells
        else:
            rows.append(cells)
    return headers, rows

# ── Inline markdown (bold **text**) ─────────────────────────────────────────

def add_runs_with_inline_bold(para, text, font_name=CALIBRI_BODY, size=BODY_SIZE):
    """Add runs to para, handling **bold** markdown inline."""
    parts = re.split(r'(\*\*[^*]+\*\*)', text)
    for part in parts:
        bold_match = re.match(r'\*\*([^*]+)\*\*', part)
        if bold_match:
            run = para.add_run(bold_match.group(1))
            set_run_font(run, font_name, size, bold=True)
        else:
            if part:
                run = para.add_run(part)
                set_run_font(run, font_name, size, bold=False)

# ── Block renderer ───────────────────────────────────────────────────────────

def render_blocks_after(doc, anchor_para, blocks, heading_style_map,
                         body_font=CALIBRI_BODY, body_size=BODY_SIZE):
    """
    Render parsed blocks as docx paragraphs/tables inserted after anchor_para.
    heading_style_map: dict mapping markdown heading level (int) → docx style name
    Returns the last inserted paragraph/element reference for chaining.
    Inserts in reverse order after anchor so final order is correct.
    """
    # We collect elements to insert, then insert them in reverse order after anchor
    # so that the final sequence is correct.
    insert_elements = []  # list of lxml elements in desired final order

    for block in blocks:
        if block["type"] == "heading":
            level = block["level"]
            style = heading_style_map.get(level, "Heading 2")
            # Skip h1 (title already in doc, and we strip titles)
            if level == 1:
                continue
            new_para = doc.add_paragraph(style=style)
            run = new_para.add_run(block["text"])
            # headings keep their theme font; just set size
            run.font.size = body_size
            insert_elements.append(new_para._p)

        elif block["type"] == "para":
            new_para = doc.add_paragraph(style="Normal")
            add_runs_with_inline_bold(new_para, block["text"], body_font, body_size)
            insert_elements.append(new_para._p)

        elif block["type"] == "bullets":
            for item in block["items"]:
                new_para = doc.add_paragraph(style="List Paragraph")
                add_runs_with_inline_bold(new_para, "• " + item, body_font, body_size)
                insert_elements.append(new_para._p)

        elif block["type"] == "numbered":
            for idx, item in enumerate(block["items"], 1):
                new_para = doc.add_paragraph(style="List Paragraph")
                add_runs_with_inline_bold(new_para, f"{idx}. {item}", body_font, body_size)
                insert_elements.append(new_para._p)

        elif block["type"] == "table":
            headers, rows = parse_md_table(block["lines"])
            tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
            set_table_style(tbl)
            # header row
            for j, h in enumerate(headers):
                cell = tbl.cell(0, j)
                style_table_cell(cell, h, body_font, body_size, bold=True,
                                 bg_color="BFBFBF")
            # data rows
            for r_idx, row in enumerate(rows):
                for c_idx, cell_text in enumerate(row):
                    if c_idx < len(headers):
                        cell = tbl.cell(r_idx + 1, c_idx)
                        style_table_cell(cell, cell_text, body_font, body_size)
            insert_elements.append(tbl._tbl)

    # Insert all elements after anchor_para in correct order
    # We do this by inserting each element after anchor_para, then updating
    # anchor to be the last inserted element.
    current_anchor = anchor_para._p
    for elem in insert_elements:
        current_anchor.addnext(elem)
        current_anchor = elem


# ── Main population function ─────────────────────────────────────────────────

def populate():
    doc = Document(TEMPLATE_PATH)

    # ── 1. month / year in title paragraph ──────────────────────────────────
    for para in doc.paragraphs:
        if "{{month}}" in para.text or "{{year}}" in para.text:
            for run in para.runs:
                if "{{month}}" in run.text or "{{year}}" in run.text:
                    run.text = run.text.replace("{{month}}", MONTH).replace("{{year}}", YEAR)
                    set_run_font(run, CALIBRI_HEADING, Pt(28))
            # Also handle case where placeholder spans merged text in one run
            if "{{month}}" in para.text or "{{year}}" in para.text:
                full = para.text.replace("{{month}}", MONTH).replace("{{year}}", YEAR)
                for run in para.runs:
                    run.text = ""
                if para.runs:
                    para.runs[0].text = full
                    set_run_font(para.runs[0], CALIBRI_HEADING, Pt(28))
                else:
                    run = para.add_run(full)
                    set_run_font(run, CALIBRI_HEADING, Pt(28))

    # ── Helper: find placeholder paragraph ──────────────────────────────────
    def find_placeholder(placeholder):
        for para in doc.paragraphs:
            if placeholder in para.text:
                return para
        return None

    # ── 2. executive_summary ─────────────────────────────────────────────────
    md = strip_title(read_md("scratch/executive_summary.md"))
    placeholder_para = find_placeholder("{{executive_summary}}")
    if placeholder_para:
        blocks = parse_md_sections(md)
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={},  # no headings expected
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 3. project_success_criteria (bullet points) ──────────────────────────
    md = strip_title(read_md("scratch/project_success_criteria.md"))
    placeholder_para = find_placeholder("{{project_success_criteria}}")
    if placeholder_para:
        # Parse entire content; render only as bullets (ignore sub-headings per spec)
        bullets = []
        for line in md.splitlines():
            s = line.strip()
            if s.startswith("- "):
                bullets.append(s[2:])
        blocks = [{"type": "bullets", "items": bullets}] if bullets else []
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 4. assumptions (bullet points) ──────────────────────────────────────
    md = strip_title(read_md("scratch/assumptions.md"))
    placeholder_para = find_placeholder("{{assumptions}}")
    if placeholder_para:
        bullets = [line.strip()[2:] for line in md.splitlines()
                   if line.strip().startswith("- ")]
        blocks = [{"type": "bullets", "items": bullets}] if bullets else []
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 5. scope — table with Week(s) / Project Phase ────────────────────────
    md = read_md("scratch/scope.md")
    placeholder_para = find_placeholder("{{scope}}")
    if placeholder_para:
        scope_rows = parse_scope_table(md)
        # Build table: header + data rows
        tbl = doc.add_table(rows=1 + len(scope_rows), cols=2)
        set_table_style(tbl)
        # Header
        style_table_cell(tbl.cell(0, 0), "Week(s)", CALIBRI_BODY, BODY_SIZE,
                         bold=True, bg_color="BFBFBF")
        style_table_cell(tbl.cell(0, 1), "Project Phase", CALIBRI_BODY, BODY_SIZE,
                         bold=True, bg_color="BFBFBF")
        for i, (week, phase) in enumerate(scope_rows):
            style_table_cell(tbl.cell(i + 1, 0), week, CALIBRI_BODY, BODY_SIZE)
            # Phase cell with potential bullet sub-items
            phase_lines = phase.split("\n")
            cell = tbl.cell(i + 1, 1)
            cell.text = ""
            for idx, pline in enumerate(phase_lines):
                if idx == 0:
                    p = cell.paragraphs[0]
                else:
                    p = cell.add_paragraph()
                run = p.add_run(pline)
                set_run_font(run, CALIBRI_BODY, BODY_SIZE, bold=(idx == 0))
        # Insert table after placeholder
        placeholder_para._p.addnext(tbl._tbl)
        remove_para(placeholder_para)

    # ── 6. solution_design — headings as Heading 2 ──────────────────────────
    md = strip_title(read_md("scratch/solution_design.md"))
    placeholder_para = find_placeholder("{{solution_design}}")
    if placeholder_para:
        blocks = parse_md_sections(md)
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={2: "Heading 2", 3: "Heading 3",
                                               4: "Heading 4"},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 7. deliverables — table ──────────────────────────────────────────────
    md = read_md("scratch/deliverables.md")
    placeholder_para = find_placeholder("{{deliverables}}")
    if placeholder_para:
        deliv_rows = parse_deliverables_table(strip_title(md))
        tbl = doc.add_table(rows=1 + len(deliv_rows), cols=3)
        set_table_style(tbl)
        for j, h in enumerate(["Project Phase", "Est. Completion Date", "Deliverables"]):
            style_table_cell(tbl.cell(0, j), h, CALIBRI_BODY, BODY_SIZE,
                             bold=True, bg_color="BFBFBF")
        for i, (phase, est_date, deliverables) in enumerate(deliv_rows):
            style_table_cell(tbl.cell(i + 1, 0), phase, CALIBRI_BODY, BODY_SIZE)
            style_table_cell(tbl.cell(i + 1, 1), est_date, CALIBRI_BODY, BODY_SIZE)
            # Deliverables as bullet list in cell
            cell = tbl.cell(i + 1, 2)
            cell.text = ""
            for d_idx, d in enumerate(deliverables):
                if d_idx == 0:
                    p = cell.paragraphs[0]
                else:
                    p = cell.add_paragraph()
                run = p.add_run(f"• {d}")
                set_run_font(run, CALIBRI_BODY, BODY_SIZE)
        placeholder_para._p.addnext(tbl._tbl)
        remove_para(placeholder_para)

    # ── 8. bedrock_token_calculations — headings as Heading 4 ───────────────
    md = strip_title(read_md("scratch/bedrock_token_calculations.md"))
    placeholder_para = find_placeholder("{{bedrock_token_calculations}}")
    if placeholder_para:
        blocks = parse_md_sections(md)
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={2: "Heading 4", 3: "Heading 4",
                                               4: "Heading 4"},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 9. bedrock_token_usage_1styear — headings as Heading 4 ──────────────
    md = strip_title(read_md("scratch/bedrock_token_usage_1styear.md"))
    placeholder_para = find_placeholder("{{bedrock_token_usage_1styear}}")
    if placeholder_para:
        blocks = parse_md_sections(md)
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={2: "Heading 4", 3: "Heading 4",
                                               4: "Heading 4"},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    # ── 10. production_ramp_up_plan — headings as Heading 3 ─────────────────
    md = strip_title(read_md("scratch/production_ramp_up_plan.md"))
    placeholder_para = find_placeholder("{{production_ramp_up_plan}}")
    if placeholder_para:
        blocks = parse_md_sections(md)
        render_blocks_after(doc, placeholder_para, blocks,
                            heading_style_map={2: "Heading 3", 3: "Heading 3",
                                               4: "Heading 4"},
                            body_font=CALIBRI_BODY, body_size=BODY_SIZE)
        remove_para(placeholder_para)

    doc.save(OUTPUT_PATH)
    print(f"✅  Saved → {OUTPUT_PATH}")


if __name__ == "__main__":
    populate()
