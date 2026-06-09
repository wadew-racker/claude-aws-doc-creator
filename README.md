# AWS Doc Creator

A structured framework for creating comprehensive AI project funding proposals for AWS approval.

## Purpose

This project generates funding proposals for AI use cases by transforming input documents (meeting transcripts, notes, specifications) into structured deliverables including executive summaries, solution designs, architecture diagrams, and project plans.

## Usage

This project is designed to work with:

- **VSCode** - Development environment
- **Claude Code** - AI coding assistant (CLI or extension)
- **Anthropic Claude 4.6 models**

Run the full pipeline end-to-end with a single Claude Code skill invocation:

```bash
/create-funding-proposal
```

The skill executes all 6 phases in sequence, skipping any phase whose scratch outputs already exist (resume-friendly).

**Phase 0** gathers required project details before any documents are written. If a required field is missing from the input files, Claude asks for it interactively before proceeding. Once all fields are confirmed, `input/project.md` is updated and the pipeline continues automatically.

The only other required human interaction is at the AWS Pricing Calculator step (Task 12), where the `aws-pricing-calculator` skill uses browser automation to generate a cost estimate URL and saves it to `scratch/ARRurl.txt`.

## Project Structure

```text
aws-doc-creator/
├── input/           # Source documents (transcripts, notes, specifications)
├── examples/        # Reference templates for output format
├── docs/            # Reference AWS documentation, PDFs, and utility scripts
│   ├── refresh_reference.py  # Regenerates docs/reference_summary.md from PDFs
│   └── reference_summary.md  # Distilled summary of all PDFs (auto-generated)
├── .claude/skills/
│   ├── create-funding-proposal/    # Main pipeline skill (all 5 phases)
│   ├── aws-pricing-calculator/     # Browser automation for AWS cost estimate
│   │   ├── references/             # Field and service reference guides
│   │   └── scripts/                # aws_calc_helper.py, example_automation.py
│   └── funding-proposal-document/  # Populates the Word template from scratch/
│       └── scripts/populate_template.py
├── template/        # PoC-Project-Plan.docx Word template
├── scratch/         # Working drafts and iterations
└── output/          # Final generated deliverables
```

## Skills

### /create-funding-proposal

Runs the complete 6-phase pipeline end-to-end, generating all scratch files and assembling `output/funding_proposal.md`. Supports resuming mid-run.

Phase 0 checks for 6 required fields before any documents are written:

| # | Field                             | Example                                  |
|---|-----------------------------------|------------------------------------------|
| 1 | Anticipated Bedrock usage         | 5B input / 1.2B output tokens per month  |
| 2 | Preferred agent compute           | EKS, ECS, or Lambda                      |
| 3 | Preferred agent framework/runtime | AgentCore, LangGraph, LangChain, etc.    |
| 4 | Preferred foundation model(s)     | Claude Sonnet 4.6                        |
| 5 | User interface requirement        | None / internal / public-facing          |
| 6 | Project success criteria          | 2-3 measurable outcomes                  |

Any missing fields are requested interactively before Phase 1 begins.

### /aws-pricing-calculator

Invoked automatically by Task 12 of the pipeline. Uses browser automation to enter services into the AWS Pricing Calculator and saves the resulting estimate URL to `scratch/ARRurl.txt`.

### /funding-proposal-document

Populates `template/PoC-Project-Plan.docx` with content from completed scratch markdown files and saves the result to `output/PoC-Project-Plan-Populated.docx`.

```bash
uv run python .claude/skills/funding-proposal-document/scripts/populate_template.py
```

## Scripts

### refresh_reference.py

Reads every PDF in `docs/` and uses Claude to distil them into a single
`docs/reference_summary.md` file. Use this file in place of `@/docs` in your
prompts to reduce context load without losing the key frameworks and checklists.

#### Setup (one-time)

[uv](https://docs.astral.sh/uv/) is the recommended way to manage the virtual environment.

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment and install dependencies
uv venv
uv pip install -r requirements.txt
```

#### Running the script

**Option A — AWS Bedrock with bearer token** (recommended if `AWS_BEARER_TOKEN_BEDROCK` is set):

```bash
USE_BEDROCK=1 uv run python docs/refresh_reference.py
```

**Option B — AWS Bedrock with IAM credentials:**

```bash
export AWS_ACCESS_KEY_ID=your_key_here
export AWS_SECRET_ACCESS_KEY=your_secret_here
export AWS_DEFAULT_REGION=us-east-1
USE_BEDROCK=1 uv run python docs/refresh_reference.py
```

**Option C — Anthropic API directly:**

```bash
export ANTHROPIC_API_KEY=your_key_here
uv run python docs/refresh_reference.py
```

To process a single PDF (useful when you add a new document):

```bash
USE_BEDROCK=1 uv run python docs/refresh_reference.py bedrock-agentcore-dg.pdf
```

Re-run the script whenever you add new PDFs to `docs/` or want to refresh the summary with updated documents.

## Deliverables

The framework produces the following documents across 6 phases:

### Phase 0 — Information Gathering

Reads all files in `@/input` and verifies the 6 required fields are present. Any missing fields are requested interactively. Results are written to `input/project.md` before Phase 1 begins.

### Phase 1 — Narrative Documents

1. **Project Success Criteria** - Specific, measurable goals and metrics
2. **Executive Summary** - Concise project overview for stakeholders
3. **Assumptions** - Conditions and factors assumed for project execution

### Phase 2 — Technical Design

1. **Solution Design** - Detailed technical description with numbered data flow
2. **Architecture Diagram** - AWS architecture visualization (eraser.io format)

### Phase 3 — Planning Documents

1. **Scope** - High-level technical project plan with timeline
2. **Deliverables** - Project phases and phase-specific deliverables

### Phase 4 — Token Calculations and Cost Analysis

1. **Bedrock Token Calculations** - Estimated input/output token usage at steady state
2. **Production Ramp-Up Plan** - Month-by-month ramp to full token usage
3. **First Year Token Usage** - Monthly Bedrock token estimates for Year 1
4. **AWS Pricing Calculator Inputs** - Detailed service inputs for cost estimation
5. **ARRurl.txt** - AWS Pricing Calculator estimate URL (standalone artefact)

### Phase 5 — Final Assembly

- `output/funding_proposal.md` — Sections 1–10 combined into a single markdown document

Note: `architecture_diagram.eraser`, `aws_pricing_calculator_inputs.md`, and `ARRurl.txt` are retained as standalone artefacts in `scratch/` and are not embedded in `funding_proposal.md`.

## Workflow

1. Add input documents to `/input`. Optionally include `project.md` with timeline, compute preferences, and token estimates.
2. Run `/create-funding-proposal` in Claude Code.
3. **Phase 0** checks for the 6 required fields. If any are missing, Claude asks for them interactively and updates `input/project.md` before continuing.
4. Phases 1-3 generate all narrative, technical, and planning documents automatically.
5. At Task 12 (Phase 4), the `aws-pricing-calculator` skill runs automatically. Verify that `scratch/ARRurl.txt` is present and contains a valid URL, then confirm to Claude to continue.
6. Phase 5 assembles `output/funding_proposal.md` automatically.
7. Once satisfied with the output, run `/funding-proposal-document` to populate the Word template and produce `output/PoC-Project-Plan-Populated.docx`.

## Writing Guidelines for the AI

- Use SMART criteria (Specific, Measurable, Achievable, Relevant, Time-bound)
- Avoid weasel words and vague terminology
- Provide concrete details and evidence
- Align all outputs with input document information
- Follow example formats precisely
