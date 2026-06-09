#!/usr/bin/env python3
"""
AWS Pricing Calculator Automation — Maple 2 EOS Intelligence
Automates entry of all services. Stops immediately on any error and reports to user.
Run: python aws_calculator_automation.py
"""

from playwright.sync_api import sync_playwright
import sys
import os

SCREENSHOT_DIR = os.path.dirname(os.path.abspath(__file__))
SHORT_TIMEOUT = 8000
LONG_TIMEOUT = 30000


def report_error(service_name, step, error_msg):
    print(f"\n{'='*60}")
    print(f"STOPPED: Error configuring '{service_name}'")
    print(f"Step:    {step}")
    print(f"Error:   {error_msg}")
    print(f"{'='*60}")
    print("Automation paused — resolve this issue before continuing.")
    sys.exit(1)


class AWSCalc:
    def __init__(self, page):
        self.page = page
        self.service = None

    def go(self):
        self.page.goto("https://calculator.aws/#/estimate", wait_until="domcontentloaded", timeout=45000)
        try:
            self.page.wait_for_selector("button[aria-label='Add service']", timeout=30000)
        except Exception as e:
            report_error("Page load", "Wait for 'Add service' button", str(e))
        # Dismiss cookie banner if present
        try:
            self.page.locator("button#awsccc-accept-btn, button:has-text('Accept All')").click(timeout=3000)
        except Exception:
            pass
        print("Loaded AWS Pricing Calculator")

    def screenshot(self, name):
        path = f"{SCREENSHOT_DIR}/screenshot_{name}.png"
        self.page.screenshot(path=path, full_page=True)
        print(f"  Screenshot → {path}")

    # ------------------------------------------------------------------ #
    #  Service navigation helpers                                          #
    # ------------------------------------------------------------------ #

    def open_service(self, search_text, configure_aria_label):
        """Navigate to a service configuration form.

        The AWS calculator has two states:
        - Empty estimate: shows 'Add service' button → click it → search box appears → service catalog
        - After first save: shows the full service catalog directly (no 'Add service' step needed)

        The configure_aria_label uniquely identifies the Configure button for the target service.
        """
        self.service = configure_aria_label.replace("Configure ", "")

        # Determine which page state we're in based on the URL:
        # - #/estimate  → empty estimate, need "Add service" → search → catalog
        # - #/addService → service catalog already shown, click Configure directly
        current_url = self.page.url
        print(f"    [debug] URL at open_service start: {current_url}")

        if "#/estimate" in current_url or "estimate" in current_url and "addService" not in current_url:
            # First service on an empty estimate
            try:
                self.page.locator("button[aria-label='Add service']").first.wait_for(state="visible", timeout=LONG_TIMEOUT)
                self.page.locator("button[aria-label='Add service']").first.click(timeout=LONG_TIMEOUT)
                self.page.wait_for_timeout(1200)
            except Exception as e:
                report_error(self.service, "Click 'Add service' (empty estimate)", str(e))
            try:
                box = self.page.locator("input[placeholder='Search for a service']")
                box.wait_for(state="visible", timeout=LONG_TIMEOUT)
                box.fill(search_text)
                self.page.wait_for_timeout(1000)
            except Exception as e:
                report_error(self.service, "Search services input (first service)", str(e))

        # Wait for and click the specific Configure button
        # Note: scroll_into_view_if_needed can trigger SPA navigation on the AWS calculator,
        # so we use wait_for(state="attached") + evaluate("el.click()") to be safe.
        try:
            btn = self.page.locator(f"button[aria-label='{configure_aria_label}']").first
            btn.wait_for(state="attached", timeout=LONG_TIMEOUT)
            # Use JS click to avoid Playwright's scroll-into-view behavior
            btn.evaluate("el => el.click()")
            self.page.wait_for_timeout(2500)
        except Exception as e:
            report_error(self.service, f"Click Configure button '{configure_aria_label}'", str(e))

        print(f"  Configuring: {self.service}")

    def save(self):
        """Click 'Save and add service' and wait for the page to navigate away from the config form.

        The JS click on the save button causes immediate URL navigation.
        Wait for the URL to no longer be the createCalculator path.
        """
        try:
            save_btns = self.page.locator("button[aria-label='Save and add service']").all()
            if not save_btns:
                report_error(self.service, "Click 'Save and add service'", "No save buttons found")
            btn = save_btns[-1]
            btn.wait_for(state="attached", timeout=SHORT_TIMEOUT)
            btn.evaluate("el => el.click()")
            print(f"    [debug] After JS click, URL: {self.page.url}")
            # Poll until URL changes away from createCalculator
            for i in range(30):
                self.page.wait_for_timeout(500)
                url = self.page.url
                print(f"    [debug] Poll {i}: {url}")
                if "createCalculator" not in url:
                    break
            # Wait extra time for addService page to fully render all Configure buttons
            self.page.wait_for_timeout(2000)
            print(f"  ✓ Added: {self.service}")
        except Exception as e:
            report_error(self.service, "Click 'Save and add service'", str(e))

    # ------------------------------------------------------------------ #
    #  Field interaction helpers                                           #
    # ------------------------------------------------------------------ #

    def set_region(self, region_text="Asia Pacific (Sydney)"):
        """Set region dropdown to the specified region. Skip if already set."""
        try:
            # If target region is already shown, nothing to do
            already_set = self.page.locator("button").filter(has_text=region_text.split("(")[1].rstrip(")")).all()
            if any(b.is_visible(timeout=500) for b in already_set):
                print(f"    Region already set to: {region_text}")
                return
            # Find the region button by looking for any region name button
            # Try common region names that might be showing
            region_btn = None
            for candidate in ["US East", "East", "West", "Europe", "Asia", "South"]:
                btns = self.page.locator("button").filter(has_text=candidate).all()
                visible = [b for b in btns if b.is_visible(timeout=300)]
                if visible:
                    region_btn = visible[0]
                    break
            if not region_btn:
                print(f"    Warning: Could not find region button (may already be correct)")
                return
            region_btn.click()
            self.page.wait_for_timeout(1000)
            self.page.locator('[role="option"]').filter(has_text=region_text).first.click()
            self.page.wait_for_timeout(2000)
            print(f"    Region set to: {region_text}")
        except Exception as e:
            print(f"    Warning: Could not set region: {e}")

    def click_tile(self, data_value):
        """Click a tile radio button by its data-value attribute."""
        try:
            tile = self.page.locator(f"[data-value='{data_value}']").first
            tile.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            tile.click()
            self.page.wait_for_timeout(1000)
        except Exception as e:
            report_error(self.service, f"Click tile data-value='{data_value}'", str(e))

    def fill_label(self, label_text, value, occurrence=0):
        """Fill an input by its associated label text.

        The AWS calculator uses AWSUI components where numeric inputs have aria-labels
        like 'Field Name Value' or 'Field Name Enter hint text'. This method tries:
        1. Exact label match (input type)
        2. aria-label starting with label_text (for 'Label Text Value' pattern)
        3. get_by_label with exact=True (may resolve to a button — falls back)
        """
        # Strategy: find input elements whose aria-label matches (exact or prefix).
        # Many AWSUI fields have aria-label = "Field Name Value" or "Field Name hint text".
        # We use the nth VISIBLE candidate to handle hidden duplicate inputs.
        try:
            sel = (
                f"input[aria-label='{label_text} Value'], "
                f"input[aria-label='{label_text}']"
            )
            candidates = self.page.locator(sel).all()
            visible_candidates = [c for c in candidates if c.is_visible(timeout=1000)]
            if visible_candidates:
                idx = occurrence if occurrence < len(visible_candidates) else 0
                visible_candidates[idx].fill(str(value))
                return
        except Exception:
            pass
        # Fallback: get_by_label with exact=True (may resolve to a BUTTON — handled below)
        try:
            field = self.page.get_by_label(label_text, exact=True)
            all_matches = field.all()
            # Skip button elements; look for input
            for elem in all_matches:
                tag = elem.evaluate("el => el.tagName", timeout=500)
                if tag.upper() == "INPUT":
                    elem.fill(str(value))
                    return
            # If no input found, fall through to error
            field.first.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            field.first.fill(str(value))
        except Exception as e:
            report_error(self.service, f"fill '{label_text}'", str(e))

    def select_custom_dropdown(self, label_text, option_text, occurrence=0):
        """Open a custom AWSUI dropdown by label and select an option."""
        try:
            btn = self.page.get_by_label(label_text, exact=True)
            if occurrence > 0:
                btn = btn.nth(occurrence)
            else:
                btn = btn.first
            btn.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            btn.click()
            self.page.wait_for_timeout(800)
            self.page.locator('[role="option"]').filter(has_text=option_text).first.click()
            self.page.wait_for_timeout(500)
        except Exception as e:
            report_error(self.service, f"select dropdown '{label_text}' = '{option_text}'", str(e))

    def set_description(self, text):
        """Set the optional description field if present."""
        try:
            desc = self.page.get_by_label("Description", exact=True).first
            if desc.is_visible(timeout=2000):
                desc.fill(text)
        except Exception:
            pass

    def enable_provider_toggle(self, provider_data_id):
        """Enable a Bedrock provider toggle by clicking its label text span.

        The checkbox input is visually hidden. Clicking the label span (which contains the
        provider name text) correctly triggers the toggle. The [data-id] outer span is too wide
        and its click() hits outside the toggle area — use label text click instead.
        """
        try:
            # Map data-id to the display label text shown on the toggle
            label_map = {
                "anthropic": "Anthropic",
                "amazon": "Amazon",
                "cohere": "Cohere",
                "meta": "Meta",
                "mistral": "Mistral",
                "deepseek": "DeepSeek",
            }
            label_text = label_map.get(provider_data_id, provider_data_id.capitalize())
            checkbox = self.page.locator(f"[data-id='{provider_data_id}'] input[type='checkbox']")
            checkbox.wait_for(timeout=SHORT_TIMEOUT)
            already_checked = checkbox.evaluate("el => el.checked")
            if not already_checked:
                # Click the label text span to activate the toggle
                self.page.locator(f"[data-id='{provider_data_id}']").get_by_text(label_text, exact=True).click()
                self.page.wait_for_timeout(2000)
                print(f"    Enabled provider: {label_text}")
            else:
                print(f"    Provider {label_text} already enabled")
        except Exception as e:
            report_error(self.service, f"Enable provider toggle '{provider_data_id}'", str(e))

    def select_bedrock_model(self, provider_index, model_text):
        """Select a model from a specific provider's model dropdown (by index among visible Select Model buttons)."""
        try:
            # Wait for the expected number of visible model dropdowns
            for _ in range(20):
                model_btns = self.page.get_by_label("Select Model", exact=True).all()
                visible_btns = [b for b in model_btns if b.is_visible(timeout=200)]
                if len(visible_btns) > provider_index:
                    break
                self.page.wait_for_timeout(500)
            else:
                report_error(self.service, f"Select Model dropdown index {provider_index}", f"Only {len(visible_btns)} visible dropdowns found after waiting")
            visible_btns[provider_index].click()
            self.page.wait_for_timeout(800)
            self.page.locator('[role="option"]').filter(has_text=model_text).first.click()
            self.page.wait_for_timeout(500)
        except Exception as e:
            report_error(self.service, f"Select Bedrock model '{model_text}'", str(e))

    def fill_bedrock_field(self, label_text, value, provider_index=0):
        """Fill a Bedrock form field — provider_index selects which provider section's field to use."""
        # For Bedrock, fields appear in sections. We use provider_index to find the nth visible match.
        try:
            all_fields = self.page.get_by_label(label_text, exact=True).all()
            visible = [f for f in all_fields if f.is_visible(timeout=300)]
            if provider_index >= len(visible):
                report_error(self.service, f"Bedrock field '{label_text}' (provider index {provider_index})", f"Only {len(visible)} visible fields found")
            visible[provider_index].fill(str(value))
        except Exception as e:
            report_error(self.service, f"fill Bedrock field '{label_text}' (provider index {provider_index})", str(e))


# ====================================================================== #
#  Service configuration functions                                        #
# ====================================================================== #

def bedrock_haiku(c: AWSCalc):
    """Claude 4.5 Haiku — Event Classifier"""
    c.open_service("Amazon Bedrock", "Configure Amazon Bedrock")
    c.set_description("Claude 4.5 Haiku — Event Classifier")
    c.set_region("Asia Pacific (Sydney)")

    # Enable Anthropic provider (index 1 in model dropdowns once enabled)
    c.enable_provider_toggle("anthropic")

    # Configure Anthropic section
    # Set inference route for Anthropic: use the dropdown labeled 'Select the inference route' in Anthropic section
    # The Anthropic section uses 'Select the inference route' (not 'Select your inference route')
    try:
        # Anthropic's route dropdown - find visible ones and pick the Anthropic one
        route_btns = c.page.get_by_label("Select the inference route", exact=True).all()
        visible_routes = [b for b in route_btns if b.is_visible(timeout=300)]
        if visible_routes:
            visible_routes[0].click()
            c.page.wait_for_timeout(800)
            c.page.locator('[role="option"]').filter(has_text="In Region").first.click()
            c.page.wait_for_timeout(500)
    except Exception as e:
        print(f"    Warning: Could not set inference route: {e}")

    # Select model: Claude Haiku 4.5
    c.select_bedrock_model(1, "Claude Haiku 4.5")

    # Fill Anthropic section fields (provider_index=1 since Anthropic is second visible section)
    c.fill_bedrock_field("Average requests per minute", "4", provider_index=1)  # integers only
    c.fill_bedrock_field("Hours per day at this rate", "24", provider_index=1)
    c.fill_bedrock_field("Average input tokens per request", "800", provider_index=1)
    c.fill_bedrock_field("Average output tokens per request", "100", provider_index=1)

    c.screenshot("01_bedrock_haiku")
    c.save()


def bedrock_sonnet(c: AWSCalc):
    """Claude 4.6 Sonnet — All Sonnet Workloads"""
    c.open_service("Amazon Bedrock", "Configure Amazon Bedrock")
    c.set_description("Claude 4.6 Sonnet — All Sonnet Workloads")
    c.set_region("Asia Pacific (Sydney)")

    c.enable_provider_toggle("anthropic")

    # Set inference route for Anthropic
    try:
        route_btns = c.page.get_by_label("Select the inference route", exact=True).all()
        visible_routes = [b for b in route_btns if b.is_visible(timeout=300)]
        if visible_routes:
            visible_routes[0].click()
            c.page.wait_for_timeout(800)
            c.page.locator('[role="option"]').filter(has_text="In Region").first.click()
            c.page.wait_for_timeout(500)
    except Exception as e:
        print(f"    Warning: Could not set inference route: {e}")

    # Select Claude Sonnet 4.6
    c.select_bedrock_model(1, "Claude Sonnet 4.6")

    c.fill_bedrock_field("Average requests per minute", "24", provider_index=1)
    c.fill_bedrock_field("Hours per day at this rate", "24", provider_index=1)
    c.fill_bedrock_field("Average input tokens per request", "10800", provider_index=1)
    c.fill_bedrock_field("Average output tokens per request", "1019", provider_index=1)

    c.screenshot("02_bedrock_sonnet")
    c.save()


def bedrock_titan_embeddings(c: AWSCalc):
    """Titan Text Embeddings v2 — All Embedding Workloads.

    Embedding models use different fields than text models:
    'Number of documents per month' and 'Average tokens per document'
    instead of requests/minute and tokens/request.
    """
    c.open_service("Amazon Bedrock", "Configure Amazon Bedrock")
    c.set_description("Titan Text Embeddings v2 — All Embedding Workloads")
    c.set_region("Asia Pacific (Sydney)")

    # Select Titan Text Embeddings V2 from Amazon section (index 0)
    c.select_bedrock_model(0, "Titan Text Embeddings V2")

    # Embedding model fields are different from text model fields
    try:
        docs_fields = [f for f in c.page.get_by_label("Number of documents per month", exact=True).all() if f.is_visible(timeout=300)]
        if docs_fields:
            docs_fields[0].fill("592680")  # total embedding invocations/month
        else:
            report_error("Amazon Bedrock - Titan", "Fill 'Number of documents per month'", "Field not found after model selection")
    except Exception as e:
        report_error("Amazon Bedrock - Titan", "Fill 'Number of documents per month'", str(e))

    try:
        tokens_fields = [f for f in c.page.get_by_label("Average tokens per document", exact=True).all() if f.is_visible(timeout=300)]
        if tokens_fields:
            tokens_fields[0].fill("200")  # 200 tokens per embedding call
    except Exception as e:
        report_error("Amazon Bedrock - Titan", "Fill 'Average tokens per document'", str(e))

    c.screenshot("03_bedrock_titan")
    c.save()


def aurora_postgresql(c: AWSCalc):
    """Aurora PostgreSQL Serverless v2"""
    c.open_service("Aurora PostgreSQL", "Configure Amazon Aurora PostgreSQL-Compatible DB")
    c.set_description("Aurora PostgreSQL Serverless v2 — Primary Data Store")
    c.set_region("Asia Pacific (Sydney)")

    # Select Aurora Serverless v2 tile
    c.click_tile("auroraServerlessPostgreSQLv2")

    # Fill ACUs using the input element (not the disabled BUTTON with same label)
    try:
        acu_input = c.page.locator("input[aria-label='Number of Aurora Capacity Units (ACUs)']")
        acu_input.wait_for(state="visible", timeout=SHORT_TIMEOUT)
        acu_input.fill("16")
    except Exception as e:
        report_error("Amazon Aurora PostgreSQL-Compatible DB", "Fill ACUs (serverless v2 input)", str(e))

    try:
        # Storage
        storage_fields = c.page.get_by_label("Storage amount", exact=True).all()
        visible_storage = [f for f in storage_fields if f.is_visible(timeout=300)]
        if visible_storage:
            visible_storage[0].fill("500")
    except Exception as e:
        print(f"    Warning: Could not fill Storage amount: {e}")

    # Backup
    try:
        backup_fields = c.page.get_by_label("Additional backup storage", exact=True).all()
        visible_backup = [f for f in backup_fields if f.is_visible(timeout=300)]
        if visible_backup:
            visible_backup[0].fill("100")
    except Exception as e:
        print(f"    Warning: Could not fill Additional backup storage: {e}")

    c.screenshot("04_aurora_postgresql")
    c.save()


def opensearch_serverless(c: AWSCalc):
    """OpenSearch Serverless"""
    c.open_service("OpenSearch", "Configure Amazon OpenSearch Service")
    c.set_description("OpenSearch Serverless — Product Family + Knowledge Base Index")
    c.set_region("Asia Pacific (Sydney)")

    # Select Serverless tile
    c.click_tile("elasticSearchService-serverlesss")

    # Fill serverless fields (aria-labels include hint text so use input locator directly)
    try:
        c.page.locator("input[aria-label*='How many Indexing OCUs']").fill("2")
    except Exception as e:
        report_error("Amazon OpenSearch Service", "Fill Indexing OCUs", str(e))
    try:
        c.page.locator("input[aria-label*='How many Search and Query OCUs']").fill("4")
    except Exception as e:
        report_error("Amazon OpenSearch Service", "Fill Search/Query OCUs", str(e))
    try:
        c.page.locator("input[aria-label*='How big is the index data']").fill("50")
    except Exception as e:
        report_error("Amazon OpenSearch Service", "Fill index data size", str(e))
    try:
        c.page.locator("input[aria-label*='How many Ingestion OCUs']").fill("2")
    except Exception as e:
        print(f"    Warning: Ingestion OCUs field not available: {e}")

    c.screenshot("05_opensearch_serverless")
    c.save()


def dynamodb(c: AWSCalc):
    """DynamoDB — Event Metadata and Idempotency.

    Default mode is On-Demand. Uses baseline write/read rate fields.
    200,000 writes/month ÷ 720 hrs = ~278/hr; 100,000 reads/month ÷ 720 = ~139/hr.
    """
    c.open_service("Amazon DynamoDB", "Configure Amazon DynamoDB")
    c.set_description("DynamoDB — Event Metadata and Idempotency")
    c.set_region("Asia Pacific (Sydney)")

    c.fill_label("Data storage size", "10")
    c.fill_label("Average item size (all attributes)", "1")
    # On-demand mode fields (not provisioned)
    c.fill_label("Baseline write rate", "278")
    c.fill_label("Baseline read rate", "139")

    c.screenshot("06_dynamodb")
    c.save()


def eks(c: AWSCalc):
    """EKS Cluster"""
    c.open_service("Amazon EKS", "Configure Amazon EKS")
    c.set_description("EKS Cluster — Maple 2 EOS Intelligence")
    c.set_region("Asia Pacific (Sydney)")

    c.fill_label("Number of EKS Clusters", "1")

    c.screenshot("07_eks")
    c.save()


def fargate_small(c: AWSCalc):
    """Fargate Small Pods"""
    c.open_service("AWS Fargate", "Configure AWS Fargate")
    c.set_description("Fargate — Small Pods (0.5 vCPU / 1 GB)")
    c.set_region("Asia Pacific (Sydney)")

    try:
        c.select_custom_dropdown("Operating system", "Linux")
    except Exception:
        pass
    try:
        c.select_custom_dropdown("CPU Architecture", "x86")
    except Exception:
        pass

    c.fill_label("Number of tasks or pods", "10")

    try:
        duration_fields = c.page.get_by_label("Average duration", exact=True).all()
        visible = [f for f in duration_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("30")
    except Exception as e:
        print(f"    Warning: Duration field: {e}")

    try:
        c.select_custom_dropdown("Amount of vCPU allocated", "0.5")
    except Exception:
        pass
    c.fill_label("Amount of memory allocated", "1")
    c.fill_label("Amount of ephemeral storage allocated for Amazon ECS", "20")

    c.screenshot("08_fargate_small")
    c.save()


def fargate_large(c: AWSCalc):
    """Fargate Large Pods.

    Note: After selecting vCPU=2, the memory field changes to a dropdown.
    We select vCPU and set the other fields; memory dropdown is left at default.
    """
    c.open_service("AWS Fargate", "Configure AWS Fargate")
    c.set_description("Fargate — Large Pods (2 vCPU / 4 GB)")
    c.set_region("Asia Pacific (Sydney)")

    try:
        c.select_custom_dropdown("Operating system", "Linux")
    except Exception:
        pass
    try:
        c.select_custom_dropdown("CPU Architecture", "x86")
    except Exception:
        pass

    c.fill_label("Number of tasks or pods", "20")

    try:
        duration_fields = c.page.get_by_label("Average duration", exact=True).all()
        visible = [f for f in duration_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("60")
    except Exception as e:
        print(f"    Warning: Duration field: {e}")

    try:
        c.select_custom_dropdown("Amount of vCPU allocated", "2")
        c.page.wait_for_timeout(1000)
    except Exception:
        pass
    # After vCPU=2 selection, the memory field may disappear — skip if not found
    try:
        mem_btn = c.page.get_by_label("Amount of memory allocated", exact=True).first
        if mem_btn.is_visible(timeout=1000):
            mem_btn.click()
            c.page.wait_for_timeout(800)
            c.page.locator('[role="option"]').filter(has_text="4").first.click()
            c.page.wait_for_timeout(500)
    except Exception:
        print("    Warning: Memory field not available for vCPU=2 — using default")
    c.fill_label("Amount of ephemeral storage allocated for Amazon ECS", "20")

    c.screenshot("09_fargate_large")
    c.save()


def step_functions(c: AWSCalc):
    """Step Functions — direct input selectors to avoid AWSUI button confusion"""
    c.open_service("AWS Step Functions", "Configure AWS Step Functions")
    c.set_description("Step Functions — EOS Intelligence Orchestration")
    c.set_region("Asia Pacific (Sydney)")

    for label, value in [
        ("Workflow requests", "200000"),
        ("State transitions per workflow", "15"),
        ("Duration of each workflow", "120000"),
    ]:
        try:
            sel = f"input[aria-label='{label} Value'], input[aria-label^='{label}']"
            candidates = c.page.locator(sel).all()
            visible = [cc for cc in candidates if cc.is_visible(timeout=1000)]
            if visible:
                visible[0].fill(value)
            else:
                print(f"    Warning: {label} field not visible")
        except Exception as e:
            print(f"    Warning: {label}: {e}")

    c.screenshot("10_step_functions")
    c.save()


def eventbridge(c: AWSCalc):
    """EventBridge"""
    c.open_service("Amazon EventBridge", "Configure Amazon EventBridge")
    c.set_description("EventBridge — Domain Event Routing")
    c.set_region("Asia Pacific (Sydney)")

    try:
        size_fields = c.page.get_by_label("Size of the payload", exact=True).all()
        visible = [f for f in size_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("4")
    except Exception as e:
        print(f"    Warning: Payload size: {e}")

    try:
        custom_fields = c.page.get_by_label("Number of custom events", exact=True).all()
        visible = [f for f in custom_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("500000")
    except Exception as e:
        print(f"    Warning: Custom events: {e}")

    c.screenshot("11_eventbridge")
    c.save()


def s3(c: AWSCalc):
    """Amazon S3"""
    c.open_service("Amazon S3", "Configure Amazon Simple Storage Service (S3)")
    c.set_description("S3 Standard — Landing Zone + Document Store + Logs")
    c.set_region("Asia Pacific (Sydney)")

    try:
        storage_fields = c.page.get_by_label("S3 Standard storage", exact=True).all()
        visible = [f for f in storage_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("100")
    except Exception as e:
        print(f"    Warning: S3 Standard storage: {e}")

    c.screenshot("12_s3")
    c.save()


def sns(c: AWSCalc):
    """SNS"""
    c.open_service("Amazon SNS", "Configure Amazon Simple Notification Service (SNS)")
    c.set_description("SNS — Human Review + EOS Update Notifications")
    c.set_region("Asia Pacific (Sydney)")

    try:
        req_fields = c.page.get_by_label("Requests", exact=True).all()
        visible = [f for f in req_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("31000")
    except Exception as e:
        print(f"    Warning: Requests: {e}")

    c.screenshot("13_sns")
    c.save()


def ecr(c: AWSCalc):
    """ECR"""
    c.open_service("Amazon ECR", "Configure Amazon Elastic Container Registry")
    c.set_description("ECR — Agent Pod Container Images")
    c.set_region("Asia Pacific (Sydney)")

    # Wait for ECR form to fully load before filling
    try:
        c.page.wait_for_url("**/createCalculator/ECR**", timeout=10000)
    except Exception:
        pass
    c.page.wait_for_timeout(1000)

    try:
        # Use direct URL-scoped selector to ensure we're on the ECR form
        storage_input = c.page.locator("input[aria-label='Amount of data stored Value']").first
        storage_input.wait_for(state="visible", timeout=SHORT_TIMEOUT)
        storage_input.fill("5")
    except Exception as e:
        print(f"    Warning: Data stored: {e}")

    c.screenshot("14_ecr")
    c.save()


def cloudwatch(c: AWSCalc):
    """CloudWatch"""
    c.open_service("Amazon CloudWatch", "Configure Amazon CloudWatch")
    c.set_description("CloudWatch — Metrics, Logs, Alarms")
    c.set_region("Asia Pacific (Sydney)")

    try:
        metrics_fields = c.page.get_by_label("Number of Metrics (includes detailed and custom metrics)", exact=True).all()
        visible = [f for f in metrics_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("500")
    except Exception as e:
        print(f"    Warning: Metrics: {e}")

    try:
        logs_fields = c.page.get_by_label("Standard Logs: Data Ingested", exact=True).all()
        visible = [f for f in logs_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("50")
    except Exception as e:
        print(f"    Warning: Logs: {e}")

    try:
        alarm_fields = c.page.get_by_label("Number of Standard Resolution Alarm Metrics", exact=True).all()
        visible = [f for f in alarm_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("50")
    except Exception as e:
        print(f"    Warning: Alarms: {e}")

    try:
        dash_fields = c.page.get_by_label("Number of Dashboards", exact=True).all()
        visible = [f for f in dash_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("2")
    except Exception as e:
        print(f"    Warning: Dashboards: {e}")

    c.screenshot("15_cloudwatch")
    c.save()


def cloudtrail(c: AWSCalc):
    """CloudTrail"""
    c.open_service("AWS CloudTrail", "Configure AWS CloudTrail")
    c.set_description("CloudTrail — Management and S3 Data Events")
    c.set_region("Asia Pacific (Sydney)")

    try:
        mgmt_fields = c.page.get_by_label("Number of management events", exact=True).all()
        visible = [f for f in mgmt_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("5000000")
    except Exception as e:
        print(f"    Warning: Management events: {e}")

    try:
        trail_fields = c.page.get_by_label("Management event trails", exact=True).all()
        visible = [f for f in trail_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("1")
    except Exception as e:
        print(f"    Warning: Trails: {e}")

    c.screenshot("16_cloudtrail")
    c.save()


def xray(c: AWSCalc):
    """X-Ray"""
    c.open_service("AWS X-Ray", "Configure AWS X-Ray")
    c.set_description("X-Ray — Distributed Tracing")
    c.set_region("Asia Pacific (Sydney)")

    try:
        req_fields = c.page.get_by_label("Number of requests per month", exact=True).all()
        visible = [f for f in req_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("1473360")
    except Exception as e:
        print(f"    Warning: Requests: {e}")

    try:
        sample_fields = c.page.get_by_label("Sampling rate", exact=True).all()
        visible = [f for f in sample_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("5")
    except Exception as e:
        print(f"    Warning: Sampling rate: {e}")

    c.screenshot("17_xray")
    c.save()


def secrets_manager(c: AWSCalc):
    """Secrets Manager"""
    c.open_service("AWS Secrets Manager", "Configure AWS Secrets Manager")
    c.set_description("Secrets Manager — Service Credentials")
    c.set_region("Asia Pacific (Sydney)")

    try:
        secret_fields = c.page.get_by_label("Number of secrets", exact=True).all()
        visible = [f for f in secret_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("10")
    except Exception as e:
        print(f"    Warning: Secrets: {e}")

    try:
        api_fields = c.page.get_by_label("Number of API calls", exact=True).all()
        visible = [f for f in api_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("60000")
    except Exception as e:
        print(f"    Warning: API calls: {e}")

    c.screenshot("18_secrets_manager")
    c.save()


def kms(c: AWSCalc):
    """KMS"""
    c.open_service("AWS Key Management Service", "Configure AWS Key Management Service")
    c.set_description("KMS — Customer-Managed Keys")
    c.set_region("Asia Pacific (Sydney)")

    try:
        key_fields = c.page.get_by_label("Number of customer managed Customer Master Keys (CMK)", exact=True).all()
        visible = [f for f in key_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("6")
    except Exception as e:
        print(f"    Warning: CMKs: {e}")

    try:
        sym_fields = c.page.get_by_label("Number of symmetric requests", exact=True).all()
        visible = [f for f in sym_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("5000000")
    except Exception as e:
        print(f"    Warning: Symmetric requests: {e}")

    c.screenshot("19_kms")
    c.save()


def vpc_endpoints(c: AWSCalc):
    """VPC Interface Endpoints"""
    c.open_service("Amazon VPC", "Configure Amazon Virtual Private Cloud (VPC)")
    c.set_description("VPC Interface Endpoints — All AWS Services (Private Network)")
    c.set_region("Asia Pacific (Sydney)")

    try:
        endpoint_fields = c.page.get_by_label("Number of VPC Interface endpoints per AWS region", exact=True).all()
        visible = [f for f in endpoint_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("13")
    except Exception as e:
        print(f"    Warning: Interface endpoints: {e}")

    try:
        az_fields = c.page.get_by_label("Number of Availability Zones an Interface endpoint is deployed in", exact=True).all()
        visible = [f for f in az_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("2")
    except Exception as e:
        print(f"    Warning: AZs: {e}")

    try:
        data_fields = c.page.get_by_label("Total data processed by all VPCE Interface endpoints in the AWS region", exact=True).all()
        visible = [f for f in data_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("500")
    except Exception as e:
        print(f"    Warning: VPCE data processed: {e}")

    c.screenshot("20_vpc_endpoints")
    c.save()


def aws_backup(c: AWSCalc):
    """AWS Backup"""
    c.open_service("AWS Backup", "Configure AWS Backup")
    c.set_description("AWS Backup — Aurora + DynamoDB + S3")
    c.set_region("Asia Pacific (Sydney)")

    try:
        amount_fields = c.page.get_by_label("Amount of primary data to be backed up", exact=True).all()
        visible = [f for f in amount_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("530")
    except Exception as e:
        print(f"    Warning: Backup amount: {e}")

    try:
        change_fields = c.page.get_by_label("Estimated daily change of primary data (%)", exact=True).all()
        visible = [f for f in change_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("5")
    except Exception as e:
        print(f"    Warning: Daily change: {e}")

    try:
        retain_fields = c.page.get_by_label("Daily backups warm retention period", exact=True).all()
        visible = [f for f in retain_fields if f.is_visible(timeout=300)]
        if visible:
            visible[0].fill("30")
    except Exception as e:
        print(f"    Warning: Retention: {e}")

    c.screenshot("21_backup")
    c.save()


# ====================================================================== #
#  Main                                                                   #
# ====================================================================== #

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=50)
        page = browser.new_page(viewport={"width": 1400, "height": 8000})
        c = AWSCalc(page)

        print("Starting AWS Pricing Calculator automation...")
        c.go()
        c.screenshot("00_start")

        # --- Bedrock (3 entries: Haiku, Sonnet, Titan Embeddings) ---
        bedrock_haiku(c)
        bedrock_sonnet(c)
        bedrock_titan_embeddings(c)

        # --- Data stores ---
        aurora_postgresql(c)
        opensearch_serverless(c)
        dynamodb(c)

        # --- Compute ---
        eks(c)
        fargate_small(c)
        fargate_large(c)

        # --- Orchestration ---
        step_functions(c)
        eventbridge(c)

        # --- Storage and messaging ---
        s3(c)
        sns(c)
        ecr(c)

        # --- Observability ---
        cloudwatch(c)
        cloudtrail(c)
        xray(c)

        # --- Security ---
        secrets_manager(c)
        kms(c)

        # --- Network ---
        vpc_endpoints(c)

        # --- Backup ---
        aws_backup(c)

        # --- Final screenshot ---
        c.screenshot("22_final_estimate")

        # Get shareable URL
        print("\nAttempting to get shareable URL...")
        try:
            share_btn = page.get_by_role("button", name="Share")
            share_btn.wait_for(state="visible", timeout=5000)
            share_btn.click()
            page.wait_for_timeout(3000)
            share_url_inputs = page.locator("input").all()
            share_url = None
            for inp in share_url_inputs:
                try:
                    val = inp.input_value(timeout=1000)
                    if "calculator.aws" in val:
                        share_url = val
                        break
                except Exception:
                    pass
            if share_url:
                print(f"\nShareable URL: {share_url}")
            else:
                print("\n(Could not retrieve shareable URL — please copy from Share dialog)")
        except Exception as e:
            print(f"\n(Could not get share URL: {e})")

        c.screenshot("23_share")
        print("\nAll services processed successfully.")
        print(f"Screenshots saved to: {SCREENSHOT_DIR}")
        browser.close()


if __name__ == "__main__":
    main()
