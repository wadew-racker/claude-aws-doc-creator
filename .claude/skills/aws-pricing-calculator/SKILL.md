---
name: aws-pricing-calculator
description: Use when the user explicitly asks to create, estimate, or compare AWS infrastructure costs and wants to build a concrete cost estimate — not for general pricing questions.
---

# AWS Pricing Calculator

Automate https://calculator.aws/#/estimate using Playwright to build shareable AWS cost estimates from a user-supplied markdown spec. Use `aws_calc_helper.py` (in the scripts subfolder of this skill folder) for all reusable interaction logic.

## Workflow

**Step 1 — Create `aws_pricing_calculator_inputs.md`:** Before opening the browser, prepare a markdown document listing all services and their field values. Include VPC endpoints for private-network deployments, KMS for CMKs, and all supporting services (CloudTrail, X-Ray, Secrets Manager, etc.). Consult `references/aws_calculator_fields.md` for field names and `references/aws_calculator_services.md` for single vs multiple entry decisions.

**Step 2 — Run automation:** Copy `aws_calc_helper.py` to the project, then write project-specific service functions that call the helper. Run headed (`headless=False`) by default so that the user can watch progress, headless otherwise.

**Step 3 — On any error, STOP and report to user.** Do not silently skip errors — incomplete estimates mislead. Wait for user guidance before continuing.

**Step 4 — Screenshot the final estimate.** Return the shareable URL (Share button → copy URL).

## Critical UI Facts (Verified by Live Testing)

### Page states and navigation
- **Empty estimate** (`#/estimate`): click "Add service" → search box → catalog
- **After first save** (`#/addService`): full catalog shown; click Configure directly
- Save button aria-label: **"Save and add service"** — not "Add to my estimate"
- After saving, page navigates to `#/addService`; poll `page.url` until `createCalculator` absent
- After URL changes, wait **2+ extra seconds** for catalog to render all 159 Configure buttons
- Do NOT use `scroll_into_view_if_needed` — it triggers SPA navigation; use JS click instead
- Do NOT use `wait_for_url()` when using `slow_mo` — the URL may have already changed

### Form fields
- AWSUI inputs have aria-labels like `"Field Name Value"` or `"Field Name Enter hint text"` — **not the label text itself**
- Many forms have hidden duplicate inputs for different billing modes — filter by `is_visible()`
- `get_by_label(text, exact=True)` often resolves to a BUTTON (the unit dropdown), not the input — scan for INPUT elements explicitly
- Region button has **no aria-label** — find by visible text (e.g. `button.filter(has_text="US East")`)

### Bedrock
- One section per provider; sections collapsed/hidden until provider toggle is enabled
- Amazon is enabled by default; **Anthropic is OFF by default** — must click the Anthropic label text
- `[data-id='anthropic']` span is too wide; click the inner label span: `get_by_text("Anthropic", exact=True)`
- Anthropic inference route option is **"In Region"**; Amazon is **"In-Region"** (with hyphen)
- Titan Text Embeddings uses **"Number of documents per month"** + **"Average tokens per document"** — NOT requests/minute
- "Average requests per minute" must be an **integer** — decimals (e.g. 3.3) cause validation errors

### Serverless prerequisites (must click tile FIRST)
- **Aurora PostgreSQL Serverless v2:** click `data-value="auroraServerlessPostgreSQLv2"` tile first; ACU field aria-label is `"Number of Aurora Capacity Units (ACUs)"` on an INPUT (there's also a disabled BUTTON with the same label — target INPUT only)
- **OpenSearch Serverless:** click `data-value="elasticSearchService-serverlesss"` tile first; OCU fields aria-label includes hint text — use `input[aria-label*='How many Indexing OCUs']`
- **Fargate:** after selecting vCPU ≥ 2, memory field disappears from the DOM; select vCPU first, then handle memory as optional

### Private network deployments
Always add a VPC entry when the customer uses private networks only. Use `Configure Amazon Virtual Private Cloud (VPC)` and fill:
- `Number of VPC Interface endpoints per AWS region` (count all: Bedrock, CloudWatch, Logs, X-Ray, SNS, EventBridge, Step Functions, KMS, Secrets Manager, ECR API, ECR Docker, STS = 13 minimum)
- `Number of Availability Zones an Interface endpoint is deployed in` (2 for HA)
- `Total data processed by all VPCE Interface endpoints in the AWS region`
- S3 and DynamoDB use Gateway Endpoints — no charge, no VPC entry needed

## `aws_calc_helper.py` Quick Reference

```python
from aws_calc_helper import AWSCalc
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, slow_mo=50)
    page = browser.new_page(viewport={"width": 1400, "height": 8000})  # 8000px avoids scroll issues
    c = AWSCalc(page)
    c.go()

    # First service
    c.open_service("Amazon Bedrock", "Configure Amazon Bedrock")
    c.set_description("Claude 4.5 Haiku")
    c.set_region("Asia Pacific (Sydney)")
    c.enable_provider_toggle("anthropic")     # Bedrock only
    c.select_bedrock_model(1, "Claude Haiku 4.5")  # 1 = Anthropic section
    c.fill_bedrock_field("Average requests per minute", "4", provider_index=1)
    c.save()

    # Subsequent services
    c.open_service("Amazon DynamoDB", "Configure Amazon DynamoDB")
    c.fill_label("Data storage size", "10")   # finds "Data storage size Value" input
    c.click_tile("auroraServerlessPostgreSQLv2")  # for tile-gated forms
    c.select_custom_dropdown("Amount of vCPU allocated", "2")
    c.save()
```

## Common Issues

| Symptom | Fix |
|---------|-----|
| `fill()` error: element not input | Use `fill_label()` which skips BUTTON elements |
| Save button not navigating | Check for form validation errors; fix invalid field values |
| Configure button not found within timeout | Add `wait_for_timeout(2000)` after save; catalog takes time to render |
| Region dropdown error | Region already set — `set_region()` auto-skips if target shown |
| Bedrock model not in list | Check region — Anthropic models vary by region; Sydney has Claude Haiku 4.5 and Sonnet 4.6 |
| "cannot be in decimal" error | Round requests/minute to integer |
| SPA navigates unexpectedly | Replace `scroll_into_view_if_needed` + `click()` with `.evaluate("el => el.click()")` |

## Multiple-Entry Services

Check `references/aws_calculator_services.md`. Services like Bedrock (one entry per model), EC2 (one per instance type), and RDS (one per instance class) need multiple entries. Run `open_service` → configure → `save` in a loop.
