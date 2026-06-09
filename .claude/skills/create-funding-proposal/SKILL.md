# create-funding-proposal

Run the complete AWS funding proposal pipeline end-to-end across all 5 phases, skipping any phases whose outputs already exist in scratch/.

## Purpose

This skill consolidates the five individual phase prompts (initial_prompt_phase1.md through initial_prompt_phase5.md) into a single end-to-end pipeline. It supports resuming mid-run: at the start of each phase, Claude checks whether that phase's scratch outputs already exist and skips the phase if they do.

---

## Shared Preamble

The following context applies to all phases.

**Project goal:** Create a funding proposal for an AI use case to be submitted to AWS for approval.

**Reference documentation:** Best practices for Generative AI, agentic AI, RAG, etc. are in `@/docs/reference_summary.md`.

**Input folder:** `@/input` contains files explaining the AI use case — meeting transcripts (.docx, .pdf), notes (.md, .txt), and other relevant documents. Look for a `project.md` file in `@/input`; if present it contains a summary of the project and use case, a rough timeline, the compute to use in the solution architecture, and the expected input and output token consumption for Amazon Bedrock.

**Folder structure:**
- `@/input` — source documents describing the AI use case (meeting transcripts, notes, project.md, etc.)
- `@/docs` — reference documentation; use `docs/reference_summary.md` for AWS best practices context
- `@/examples` — example output files for each document type (use for structure and format guidance)
- `@/scratch` — draft versions of output files created during the pipeline
- `@/output` — final generated output files

**Markdown formatting rules:**
- Omit emdashes and horizontal lines (---) from all produced markdown documents.
- When making function calls using tools that accept array or object parameters, ensure those are structured using JSON.

**Weasel word prohibition:** Avoid the following words and any similar terms that do not provide specific information: "delves," "showcasing," "underscores," "leverage," "testament," "catalyst," "transformative," "tapestry," "pivotal," "comprehensive," "unwavering," "unprecedented," "cutting-edge," "state-of-the-art," "world-class," "best-in-class," "innovative," "groundbreaking," "revolutionary," "game-changing," "disruptive," "next-generation," "leading-edge," "breakthrough," "unparalleled," "unmatched," "unrivaled," "unbeatable," "unsurpassed." Replace these with concrete details and evidence.

---

## Phase Skip Logic

At the start of each phase, check whether the listed files already exist in `@/scratch` (or `@/output` for Phase 5). If all listed files for a phase exist, skip that phase entirely and proceed to the next one.

| Phase | Skip if ALL these files exist |
|-------|-------------------------------|
| 0 | `@/input/project.md` contains all 6 required fields (see Phase 0 below) |
| 1 | `@/scratch/project_success_criteria.md`, `@/scratch/executive_summary.md`, `@/scratch/assumptions.md` |
| 2 | `@/scratch/solution_design.md`, `@/scratch/architecture_diagram.eraser` |
| 3 | `@/scratch/scope.md`, `@/scratch/deliverables.md` |
| 4 | `@/scratch/bedrock_token_calculations.md`, `@/scratch/production_ramp_up_plan.md`, `@/scratch/bedrock_token_usage_1styear.md`, `@/scratch/aws_pricing_calculator_inputs.md`, `@/scratch/ARRurl.txt` |
| 5 | `@/output/funding_proposal.md` |

If all phases are already complete, report that the pipeline is complete and no work is needed.

---

## Phase 0: Information Gathering

Before any other work begins, read all files in `@/input` (including `project.md` if it exists, meeting transcripts, notes, and any other documents). Then check whether each of the following 6 required fields can be determined from those files. A field is satisfied if the information is clearly stated or can be unambiguously inferred — do not mark it satisfied based on vague or implied content.

**Required fields:**

| # | Field | Satisfied if the input files clearly state... |
|---|-------|-----------------------------------------------|
| 1 | **Anticipated Bedrock usage** | Expected monthly input token volume and output token volume (both in the billions, e.g. "5B input / 1.2B output per month") |
| 2 | **Preferred agent compute** | The compute platform for AI agents: EKS, ECS, or Lambda |
| 3 | **Preferred agent framework/runtime** | The framework or runtime for AI agents, e.g. AgentCore, Google ADK, LangGraph, LangChain, custom Python, etc. |
| 4 | **Preferred foundation model(s)** | Which model(s) to use, e.g. Claude Sonnet 4.6, Claude Haiku 4.5, Amazon Titan, etc. |
| 5 | **User interface requirement** | Whether a UI is needed, and if so whether it is internally facing or publicly accessible (public-facing UIs require CloudFront, WAF, and related services) |
| 6 | **Project success criteria** | At least 2-3 measurable metrics or outcomes the project must achieve to be considered successful |

For each field that is **not** satisfied, you must ask the user using the `AskUserQuestion` tool. Group all unsatisfied fields into a single call with up to 4 questions (if more than 4 fields are missing, make two sequential calls). Use the question formats and option sets below as a guide — adapt wording to the specific project context.

**Question formats by field:**

- **Field 1 (Bedrock usage):** Ask as a free-text question: "What is the anticipated monthly Amazon Bedrock usage for this project? Please specify both input and output token volumes (e.g. '6 billion input tokens and 1.5 billion output tokens per month')."
- **Field 2 (Compute):** Single-select with options: EKS (managed Kubernetes), ECS (managed containers), Lambda (serverless functions), Not sure / use best practice default.
- **Field 3 (Framework/runtime):** Single-select with options: AgentCore (AWS native), LangGraph, LangChain, Google ADK, Custom Python, Not sure / use best practice default.
- **Field 4 (Foundation model):** Single-select with options: Claude Sonnet 4.6 (Recommended), Claude Haiku 4.5 (cost-optimised), Claude Opus 4.8 (highest capability), Multiple models / unsure.
- **Field 5 (UI requirement):** Single-select with options: No user interface required, Internally facing (private network only), Publicly accessible (requires CloudFront + WAF), Not yet decided.
- **Field 6 (Success criteria):** Ask as a free-text question: "What are the key success criteria for this project? Please describe 2-3 measurable outcomes (e.g. 'reduce document processing time by 60%', 'achieve 95% accuracy on extraction tasks', 'save 20 FTE hours per week')."

After all required fields are gathered (either from input files or from user answers), write or update `@/input/project.md` to include any new information provided by the user. Use the following format for the section headings — append to the file if it already exists, or create it if it does not:

```
## Bedrock Token Usage
[value]

## Agent Compute Platform
[value]

## Agent Framework / Runtime
[value]

## Foundation Models
[value]

## User Interface
[value]

## Project Success Criteria
[value]
```

Once `@/input/project.md` is up to date with all 6 fields, confirm Phase 0 complete and proceed to Phase 1.

---

## Phase 1: Narrative Documents

Begin by reviewing the files in `@/input` to understand the context and details of the AI use case. These documents provide the necessary information to create a funding proposal that addresses the goals, metrics, assumptions, solution design, architecture, scope, and deliverables for the project.

### Task 1: Project Success Criteria

Create a file named `project_success_criteria.md` in `@/scratch`. This file should outline the specific metrics and goals that will be used to evaluate the success of the project. Consider factors such as performance improvements, cost savings, time savings, user satisfaction, and any other relevant criteria that align with the objectives of the AI use case. In the first instance, use the information from the input documents to ensure that the success criteria are aligned with the information received from the customer. If there are insufficient details in the input documents, make reasonable assumptions based on industry standards and best practices for similar AI projects. Refer to the example in `@/examples/project_success_criteria.md` for guidance on how to structure and format the success criteria. Do not work on any other documents just yet.

Once the draft is complete and present in `@/scratch`, review it for completeness, clarity, and alignment with the project goals and example format. Ensure that the metrics are specific, measurable, achievable, relevant, and time-bound (SMART), and that the format aligns with the example provided. Make any necessary revisions to remove weasel words and improve the quality and clarity of the success criteria before proceeding.

### Task 2: Executive Summary

Create a file named `executive_summary.md` in `@/scratch`. The executive summary should provide a clear and compelling summary of the project that can be easily understood by stakeholders and decision-makers. It should highlight the key objectives, expected outcomes, and the significance of the project in addressing the identified use case. Refer to the example in `@/examples/executive_summary.md` for guidance on how to structure and format the executive summary.

Once the draft is complete and present in `@/scratch`, review it for clarity, conciseness, and alignment with the project goals and success criteria. Ensure that it includes a reference to the metrics and goals outlined in the project success criteria, and that it effectively communicates the value and impact of the project without using weasel words. Ensure that the format aligns with the example provided in `@/examples/executive_summary.md`. Make any necessary revisions before proceeding.

### Task 3: Assumptions

Create a file named `assumptions.md` in `@/scratch`. The assumptions should clearly state any conditions or factors that are assumed to be true for the successful execution of the project. These could include assumptions about the availability of data, the capabilities of the AI technology, the resources required, and any other relevant factors that could impact the project. Refer to the example in `@/examples/assumptions.md` for guidance on how to structure and format the assumptions.

Once the draft is complete and present in `@/scratch`, review it for clarity, relevance, and alignment with the project goals. Ensure that the assumptions are clearly stated, that they provide a realistic foundation for the project, and that the format aligns with the example provided in `@/examples/assumptions.md`. Make any necessary revisions before proceeding.

Confirm Phase 1 complete before continuing to Phase 2.

---

## Phase 2: Technical Design

The `@/scratch` folder now contains drafts from Phase 1: `project_success_criteria.md`, `executive_summary.md`, and `assumptions.md`. These documents provide important context for the tasks in this phase.

### Task 4: Solution Design

Create a file named `solution_design.md` in `@/scratch`. The solution design should provide a comprehensive description of the proposed AI solution, including the architecture, components, data flow, and any relevant technical details. It should clearly explain how the AI solution will address the identified use case and achieve the project goals. Refer to the example in `@/examples/solution_design.md` for guidance on how to structure and format the solution design, noting that the focus is on the flow of information and data through the system and must feature a numbered list. Consider whether the customer has indicated a preference for compute resources in the solution architecture. If a preference is indicated in the input documents, incorporate this into the solution design and ensure that all references to compute resources are aligned with this preference. If no preference is indicated, make a reasonable assumption based on industry standards and best practices for similar AI projects, and clearly state this assumption in `@/scratch/assumptions.md`.

Once the draft is complete and present in `@/scratch`, review it for technical accuracy, clarity, and alignment with the project goals. Ensure that the solution design effectively communicates how the proposed AI solution will work, that it includes all necessary technical details, and that the format aligns with the example provided in `@/examples/solution_design.md`, including the numbered list. Make any necessary revisions before proceeding.

### Task 5: Architecture Diagram

Create a file named `architecture_diagram.eraser` in `@/scratch` using the eraser.io code format. The architecture diagram should visually represent the components of the proposed AI solution, their interactions, and the overall structure of the system, using the latest AWS icons where available. It should clearly illustrate how data flows through the system and how the different components work together to achieve the project goals. Use groupings in the architecture diagram to visually separate different layers or components of the system, such as data sources, processing components, storage, and user interfaces. Refer to the example in `@/examples/architecture_diagram.eraser` for guidance on how to structure and format the architecture diagram. Label connectors with numbers that correspond to the numbered list in the solution design document to ensure that solution architects are able to cross-reference the solution design numbered list with the diagram. Refrain from including any unnecessary details such as notes.

Once the architecture diagram is complete and present in `@/scratch`, review it for technical accuracy and alignment with the solution design. In particular, make sure that the numbered connectors correspond correctly to the numbered list in the solution design document, and that the correct icons have been used for the compute option identified for this project (EKS, ECS, or Lambda). Ensure that the diagram effectively communicates the structure and data flow of the proposed AI solution, and that it is accurate, clear, and easy to understand. Make any necessary revisions before proceeding.

Confirm Phase 2 complete before continuing to Phase 3.

---

## Phase 3: Planning Documents

The `@/scratch` folder now contains drafts from Phases 1 and 2: `project_success_criteria.md`, `executive_summary.md`, `assumptions.md`, `solution_design.md`, and `architecture_diagram.eraser`. The solution design in particular provides important context for the scope and deliverables in this phase.

### Task 6: Scope

Define the scope of the project. Take into consideration any timeline outlined in the files from `@/input`. If that has not been specified, assume that the project will run for 24 weeks. Refer to the example in `@/examples/scope.md` for guidance on how to structure and format the scope of work. Note that the scope is very concise and high-level, and is not meant to be a detailed project plan. It should outline the major phases of the project and the weeks in which these phases will occur over the period defined. Create this in a file named `scope.md` in `@/scratch`.

Once the draft is complete and present in `@/scratch`, review it for clarity, completeness, and alignment with the project goals and the format of `@/examples/scope.md`. Ensure that the scope effectively outlines the major phases of the project and provides a clear timeline. Make any necessary revisions before proceeding.

### Task 7: Deliverables

Define the deliverables for the project in a file named `deliverables.md` in `@/scratch`. The deliverables should clearly outline the specific outputs that will be produced at each phase of the project, noting that the phases should align with the phases in the scope document. The deliverables could include reports, models, code, documentation, and any other relevant outputs. Refer to the example in `@/examples/deliverables.md` for guidance on how to structure and format the deliverables.

Once the draft is complete and present in `@/scratch`, review it for alignment with the project goals and the format of `@/examples/deliverables.md`. Ensure that the deliverables effectively outline the specific outputs that will be produced at each phase of the project, and that they align with the phases defined in the scope document. Make any necessary revisions before proceeding.

Confirm Phase 3 complete before continuing to Phase 4.

---

## Phase 4: Token Calculations and Cost Analysis

The `@/scratch` folder now contains drafts from Phases 1-3: `project_success_criteria.md`, `executive_summary.md`, `assumptions.md`, `solution_design.md`, `architecture_diagram.eraser`, `scope.md`, and `deliverables.md`. The solution design is the primary reference for the token calculations and cost estimates in this phase. The `project.md` file in `@/input` may specify target token counts for the solution.

### Task 8: Bedrock Token Calculations

Create a document named `bedrock_token_calculations.md` in `@/scratch`. This document is intended to provide a detailed breakdown of the total input and output tokens that will be used in the solution once it has been implemented in Production. The document should include all assumptions about the contribution of different components of the solution to the total token count, and should provide a clear explanation of how the total token calculations were derived. Note that the target expected token count for this solution may have been specified by the user in the `@/input` folder files. If not, assume that the target expected token count for this solution is over 5,000,000,000 input tokens per month and over 1,200,000,000 output tokens per month. Of utmost importance: the output documentation MUST NOT mention that there is any target token amount. It is not necessary to calculate the cost of the Bedrock usage as only the input and output token counts are required.

Once the draft is complete and present in `@/scratch`, review it for accuracy, clarity, and completeness. Ensure that the document provides a concise and clear list of assumptions used as input to the token calculations, and that it effectively explains how the total token counts were calculated. Make any necessary revisions before proceeding.

### Task 9: Production Ramp-Up Plan

Create a document named `production_ramp_up_plan.md` in `@/scratch` that outlines a proposed ramp-up plan for the solution over the first 12 months following go-live. This is important to help estimate the expected Year 1 costs for the solution, which is an integral part of the funding application. Keep in mind that the project should ramp up as quickly as possible in order to achieve the expected benefits and impact of the solution, while being realistic about the time it will take to fully implement and optimize the solution in a production environment. The ramp-up plan should be very concise and high-level with maximum token usage reached within 3 months after go-live.

Once the draft of the production ramp-up plan is complete and present in the `@/scratch` folder, review it for clarity and realism. Ensure that the ramp-up timeline is achievable and that maximum token usage is reached within 3 months after go-live. Make any necessary revisions before moving on.

### Task 10: First Year Token Usage

Using the production ramp-up plan, create an estimate of the Bedrock token usage for each month over the first 12 months following go-live. Apply the expected ramp-up of the solution to the total token calculations already completed in `bedrock_token_calculations.md`. Create a new document named `bedrock_token_usage_1styear.md` in `@/scratch` that outlines the estimated Bedrock token usage for each month over the first 12 months following go-live. This will be used by the human to calculate the average input and output tokens per month over the first year following go-live, which is an important input into the AWS pricing calculator to estimate the expected costs for the solution in Year 1.

Once the draft is complete and present in the `@/scratch` folder, review it for accuracy and alignment with the production ramp-up plan and token calculations. Ensure the monthly figures correctly apply the ramp-up percentages to the steady-state totals from `bedrock_token_calculations.md`. Make any necessary revisions before moving on.

### Task 11: AWS Pricing Calculator Inputs

Create a new document named `aws_pricing_calculator_inputs.md` in `@/scratch` that lists the AWS services expected to be used in the solution, along with relevant details about the expected usage of each service. This will be used to enter the correct details into the AWS pricing calculator. Note that when services such as OpenSearch, Aurora, and ElastiCache are part of the architecture, it is important to ensure that the serverless options for these services are selected in the AWS pricing calculator. Include all components of the solution including CloudWatch, CloudTrail, X-Ray, etc. Do not forget to include data transfer costs where relevant, VPC endpoints for all services (as the customer only deploys to private networks), and KMS for customer managed keys. Take care not to underestimate the expected usage of any AWS services.

Note that there are some services that will need multiple AWS Calculator entries; these have been detailed in the skill references file located at `@/.claude/skills/aws-pricing-calculator/references/aws_calculator_services.md`. For each service, list all details that will be entered into the online calculator. A guide for these entry fields is provided in the skill references file located at `@/.claude/skills/aws-pricing-calculator/references/aws_calculator_fields.md`. Reference this guide to help the human with their data entry.

Once `aws_pricing_calculator_inputs.md` is complete and present in `@/scratch`, proceed to Task 12.

### Task 12: AWS Pricing Calculator Estimate — PAUSE GATE

**STOP. Do not proceed to Phase 5 until the human has confirmed that `ARRurl.txt` is present and correct.**

Before running the AWS Pricing Calculator estimate, follow these steps:

1. Invoke the `aws-pricing-calculator` skill. Inform it that `@/scratch/aws_pricing_calculator_inputs.md` has already been prepared by Task 11 and should be used directly — the skill should skip its own Step 1 and proceed straight to entering the services into the online AWS calculator. The `aws-pricing-calculator` skill handles the browser automation and is responsible for saving the resulting estimate URL to `@/scratch/ARRurl.txt`.
2. If there are any errors while using the calculator, stop immediately and let the user know so they can help resolve the problem (which may require updating the skill).
3. After the skill completes, notify the human that the `aws-pricing-calculator` skill has finished and ask them to verify that `@/scratch/ARRurl.txt` is present and contains a valid AWS Pricing Calculator URL.
4. **Claude must NOT proceed to Phase 5 on its own. Wait for the human to explicitly confirm that `@/scratch/ARRurl.txt` is present and the URL is correct before continuing.**

Once the human confirms that `@/scratch/ARRurl.txt` is present and correct, confirm Phase 4 complete and proceed to Phase 5.

---

## Phase 5: Final Assembly

The `@/scratch` folder contains all documents produced in Phases 1-4:
- `project_success_criteria.md`
- `executive_summary.md`
- `assumptions.md`
- `solution_design.md`
- `scope.md`
- `production_ramp_up_plan.md`
- `deliverables.md`
- `bedrock_token_calculations.md`
- `bedrock_token_usage_1styear.md`

Review all documents in `@/scratch` to ensure they are complete, accurate, and aligned with the project goals and expectations. Make any necessary revisions to improve the quality and clarity of these documents before combining them.

Note that `architecture_diagram.eraser` and `aws_pricing_calculator_inputs.md` are NOT included in `funding_proposal.md`. They are retained as standalone deliverables in `@/scratch/` only. The AWS Pricing Calculator estimate URL from `@/scratch/ARRurl.txt` is also not embedded in the proposal — it is a separate reference artefact for the human to include in any covering communication to AWS.

Then combine the following documents from `@/scratch` into a single document named `funding_proposal.md` in `@/output`. The combined document should include the following sections in the order listed below:

1. Executive Summary (from `executive_summary.md`)
2. Project Success Criteria (from `project_success_criteria.md`)
3. Assumptions (from `assumptions.md`)
4. Solution Design (from `solution_design.md`)
5. Scope of Work (from `scope.md`)
6. Project Ramp-Up Plan (from `production_ramp_up_plan.md`)
7. Deliverables (from `deliverables.md`)
8. Bedrock Token Calculations (from `bedrock_token_calculations.md`)
9. Bedrock Token Usage in 1st Year (from `bedrock_token_usage_1styear.md`)

The final document should be well-structured and effectively communicate the value and impact of the proposed AI solution to stakeholders and decision-makers. It should be formatted in a clear and professional manner suitable for submission to AWS for approval.

Confirm Phase 5 complete. Report to the user that the pipeline is complete and that `@/output/funding_proposal.md` is ready for review.
