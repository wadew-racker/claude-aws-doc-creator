#!/usr/bin/env python3
"""
Refresh docs/reference_summary.md by extracting key frameworks, checklists,
and best practices from every PDF in the docs/ folder using Claude.

Usage:
    python scripts/refresh_reference.py           # process all PDFs
    python scripts/refresh_reference.py foo.pdf   # process one file (name only)

Output: docs/reference_summary.md (overwritten)

Backend selection (set in environment):
    Anthropic API (default):
        ANTHROPIC_API_KEY=sk-ant-...

    AWS Bedrock:
        USE_BEDROCK=1
        AWS_ACCESS_KEY_ID=...
        AWS_SECRET_ACCESS_KEY=...
        AWS_DEFAULT_REGION=us-east-1   (or whichever region has Bedrock access)

Requirements:
    pip install anthropic pymupdf boto3
"""

import os
import sys
import time
import fitz  # PyMuPDF
import anthropic

# ── Config ────────────────────────────────────────────────────────────────────

DOCS_DIR    = os.path.join(os.path.dirname(__file__), "..", "docs")
OUTPUT_FILE = os.path.join(DOCS_DIR, "reference_summary.md")

# Anthropic API model ID
ANTHROPIC_MODEL = "claude-sonnet-4-6"

# Bedrock cross-region inference profile ID — update if your region/version differs
BEDROCK_MODEL = "global.anthropic.claude-sonnet-4-6"

USE_BEDROCK = os.environ.get("USE_BEDROCK", "").lower() in ("1", "true", "yes")

# Pages to read per PDF. Reading every page is slow and expensive; sampling
# the first N pages (intro/TOC + early content) plus a mid-section slice
# captures the vast majority of actionable frameworks.
MAX_PAGES_PER_PDF = 100

EXTRACTION_PROMPT = """\
You are helping build a concise reference sheet for an AI assistant that writes
AWS Generative AI funding proposals. These proposals include: project success
criteria, executive summaries, solution designs, architecture diagrams, scope,
deliverables, and token/cost estimates.

From the document text below, extract ONLY the most actionable content:
- Decision frameworks and selection matrices
- Named patterns, pattern catalogs, workflow types
- Design principles and architectural best practices
- Checklists (security, governance, deployment, testing)
- Anti-patterns to avoid
- Key AWS service recommendations and when to use each
- Maturity models or adoption stages
- ROI / success metric frameworks

Rules:
- Output structured markdown with a ## heading for each major topic
- Use tight bullet points — no narrative prose
- Omit background, history, marketing language, and repeated definitions
- If the document covers a topic already obvious from the title, skip the obvious; focus on non-obvious specifics
- Aim for 80–120 lines total
"""

# ── Helpers ───────────────────────────────────────────────────────────────────

def extract_text(pdf_path: str, max_pages: int = MAX_PAGES_PER_PDF) -> str:
    """Extract plain text from the first max_pages pages of a PDF."""
    doc = fitz.open(pdf_path)
    total = len(doc)
    pages_to_read = min(max_pages, total)

    # Always include first 20 pages (intro/TOC/core content) plus a
    # mid-document slice if the doc is longer than 30 pages.
    page_indices = list(range(min(20, total)))
    if total > 30 and max_pages > 20:
        mid_start = total // 3
        mid_end = min(mid_start + (max_pages - 20), total)
        page_indices += list(range(mid_start, mid_end))

    page_indices = sorted(set(page_indices))[:max_pages]

    parts = []
    for i in page_indices:
        text = doc[i].get_text()
        if text.strip():
            parts.append(text)

    doc.close()
    return "\n".join(parts)


def extract_key_content(client, pdf_name: str, text: str) -> str:
    """Call Claude to distill a PDF's text into actionable bullet points."""
    print(f"  Extracting: {pdf_name} ({len(text):,} chars) ...", end="", flush=True)

    model = BEDROCK_MODEL if USE_BEDROCK else ANTHROPIC_MODEL
    message = client.messages.create(
        model=model,
        max_tokens=2048,
        messages=[
            {
                "role": "user",
                "content": f"{EXTRACTION_PROMPT}\n\n---\nDocument: {pdf_name}\n\n{text[:120_000]}",
            }
        ],
    )

    content = message.content[0].text
    print(f" done ({message.usage.output_tokens} tokens out)")
    return content


def build_summary(sections: list[tuple[str, str]]) -> str:
    """Combine per-PDF extractions into the final reference_summary.md."""
    header = (
        "# AWS GenAI Reference Summary\n\n"
        "Distilled from AWS whitepapers and prescriptive guidance documents.\n"
        "Use this file instead of `@/docs` to reduce context load while retaining\n"
        "the key frameworks, checklists, and design principles needed for funding proposals.\n\n"
        "---\n\n"
    )
    body_parts = []
    for name, content in sections:
        # Ensure each section is clearly separated
        body_parts.append(f"<!-- Source: {name} -->\n\n{content.strip()}\n")

    return header + "\n\n---\n\n".join(body_parts)


# ── Main ──────────────────────────────────────────────────────────────────────

def make_client():
    if USE_BEDROCK:
        region = os.environ.get("AWS_DEFAULT_REGION", "us-east-1")
        bearer_token = os.environ.get("AWS_BEARER_TOKEN_BEDROCK")
        if bearer_token:
            # Bearer token auth (used by Kiro and other AWS-managed environments)
            return anthropic.AnthropicBedrock(
                aws_region=region,
                default_headers={"Authorization": f"Bearer {bearer_token}"},
            )
        # Fall back to SigV4 signing with explicit or ambient AWS credentials
        return anthropic.AnthropicBedrock(
            aws_access_key=os.environ.get("AWS_ACCESS_KEY_ID"),
            aws_secret_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
            aws_session_token=os.environ.get("AWS_SESSION_TOKEN"),
            aws_region=region,
        )
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Error: ANTHROPIC_API_KEY environment variable is not set.")
    return anthropic.Anthropic(api_key=api_key)


def main():
    client = make_client()
    backend = f"Bedrock ({os.environ.get('AWS_DEFAULT_REGION', 'us-east-1')})" if USE_BEDROCK else "Anthropic API"
    print(f"Backend: {backend}")

    # Determine which PDFs to process
    all_pdfs = sorted(
        f for f in os.listdir(DOCS_DIR) if f.lower().endswith(".pdf")
    )

    if len(sys.argv) > 1:
        requested = sys.argv[1:]
        pdfs = [p for p in requested if p in all_pdfs]
        missing = [p for p in requested if p not in all_pdfs]
        if missing:
            print(f"Warning: not found in {DOCS_DIR}: {', '.join(missing)}")
        if not pdfs:
            sys.exit("No matching PDFs found.")
    else:
        pdfs = all_pdfs

    print(f"Processing {len(pdfs)} PDF(s) from {DOCS_DIR}/\n")

    sections = []
    for pdf_name in pdfs:
        pdf_path = os.path.join(DOCS_DIR, pdf_name)
        text = extract_text(pdf_path)
        content = extract_key_content(client, pdf_name, text)
        sections.append((pdf_name, content))
        # Brief pause to stay within API rate limits
        time.sleep(1)

    print(f"\nWriting {OUTPUT_FILE} ...")
    summary = build_summary(sections)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(summary)

    lines = summary.count("\n")
    print(f"Done. {lines:,} lines written to docs/reference_summary.md")


if __name__ == "__main__":
    main()
