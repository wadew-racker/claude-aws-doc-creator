#!/usr/bin/env python3
"""
Reusable AWS Pricing Calculator helper class.

Discovered through live testing against the real calculator UI.
The service-specific functions that call these helpers are project-specific
and should live in the project's scratch folder, not here.

Usage:
    from aws_calc_helper import AWSCalc
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=50)
        page = browser.new_page(viewport={"width": 1400, "height": 8000})
        c = AWSCalc(page)
        c.go()

        # First service — adds via "Add service" → search → catalog
        c.open_service("Amazon Bedrock", "Configure Amazon Bedrock")
        c.set_description("My Bedrock entry")
        c.set_region("Asia Pacific (Sydney)")
        c.save()

        # Subsequent services — catalog is already shown
        c.open_service("Amazon DynamoDB", "Configure Amazon DynamoDB")
        c.fill_label("Data storage size", "10")
        c.save()

        browser.close()
"""

import sys
import os

# --- Constants ---
SHORT_TIMEOUT = 8000
LONG_TIMEOUT = 30000
SCREENSHOT_DIR = os.path.dirname(os.path.abspath(__file__))


def report_error(service_name: str, step: str, error_msg: str):
    """Stop automation and print a clear error for the user to resolve."""
    print(f"\n{'='*60}")
    print(f"STOPPED: Error configuring '{service_name}'")
    print(f"Step:    {step}")
    print(f"Error:   {error_msg}")
    print(f"{'='*60}")
    print("Automation paused — resolve this issue before continuing.")
    sys.exit(1)


class AWSCalc:
    """
    Helper class for automating https://calculator.aws/#/estimate

    Key discoveries about the AWS calculator UI:
    - Save button aria-label is "Save and add service" (not "Add to my estimate")
    - After saving, page navigates to #/addService showing full service catalog
    - AWSUI inputs have aria-labels like "Field Name Value" — NOT the label text
    - Many forms have hidden duplicate inputs for different billing modes
    - Bedrock has one section per provider; Anthropic is off by default
    - Titan Embeddings uses "Number of documents per month" not requests/minute
    - scroll_into_view_if_needed triggers SPA navigation — use JS click instead
    - All Configure buttons use aria-label="Configure [Service Name]" exactly
    - Region button has no aria-label; find by text content
    """

    def __init__(self, page):
        self.page = page
        self.service = None

    # ------------------------------------------------------------------ #
    #  Page navigation                                                      #
    # ------------------------------------------------------------------ #

    def go(self):
        """Load the AWS Pricing Calculator and wait for it to be ready."""
        self.page.goto(
            "https://calculator.aws/#/estimate",
            wait_until="domcontentloaded",
            timeout=45000,
        )
        try:
            self.page.wait_for_selector("button[aria-label='Add service']", timeout=30000)
        except Exception as e:
            report_error("Page load", "Wait for 'Add service' button", str(e))
        try:
            self.page.locator("button#awsccc-accept-btn, button:has-text('Accept All')").click(timeout=3000)
        except Exception:
            pass
        print("Loaded AWS Pricing Calculator")

    def screenshot(self, name: str):
        path = f"{SCREENSHOT_DIR}/screenshot_{name}.png"
        self.page.screenshot(path=path, full_page=True)
        print(f"  Screenshot → {path}")

    # ------------------------------------------------------------------ #
    #  Service navigation                                                   #
    # ------------------------------------------------------------------ #

    def open_service(self, search_text: str, configure_aria_label: str):
        """
        Navigate to a service configuration form.

        Two page states:
        - #/estimate (empty): click "Add service" → search box → catalog
        - #/addService (after first save): catalog already shown, click Configure directly

        Uses JS click on Configure to avoid scroll-into-view SPA navigation side effects.
        """
        self.service = configure_aria_label.replace("Configure ", "")
        current_url = self.page.url

        if "#/estimate" in current_url and "addService" not in current_url:
            try:
                self.page.locator("button[aria-label='Add service']").first.wait_for(
                    state="visible", timeout=LONG_TIMEOUT
                )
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
                report_error(self.service, "Search services input", str(e))

        # JS click avoids Playwright's scroll-into-view which triggers SPA navigation
        try:
            btn = self.page.locator(f"button[aria-label='{configure_aria_label}']").first
            btn.wait_for(state="attached", timeout=LONG_TIMEOUT)
            btn.evaluate("el => el.click()")
            self.page.wait_for_timeout(2500)
        except Exception as e:
            report_error(self.service, f"Click Configure button '{configure_aria_label}'", str(e))

        print(f"  Configuring: {self.service}")

    def save(self):
        """
        Click 'Save and add service' (the actual button label — NOT 'Add to my estimate').

        The form is very tall; the button may be off-screen. Uses JS click.
        Polls page URL until it leaves the createCalculator path.
        Adds a 2s settling wait for the addService catalog to render all buttons.
        """
        try:
            save_btns = self.page.locator("button[aria-label='Save and add service']").all()
            if not save_btns:
                report_error(self.service, "Click 'Save and add service'", "No save buttons found")
            btn = save_btns[-1]
            btn.wait_for(state="attached", timeout=SHORT_TIMEOUT)
            btn.evaluate("el => el.click()")
            for _ in range(30):
                self.page.wait_for_timeout(500)
                if "createCalculator" not in self.page.url:
                    break
            # Extra settling time for the addService catalog to fully render
            self.page.wait_for_timeout(2000)
            print(f"  ✓ Added: {self.service}")
        except Exception as e:
            report_error(self.service, "Click 'Save and add service'", str(e))

    # ------------------------------------------------------------------ #
    #  Field helpers                                                        #
    # ------------------------------------------------------------------ #

    def set_region(self, region_text: str = "Asia Pacific (Sydney)"):
        """
        Set the region dropdown. Skips if already set.

        Region button has no aria-label — find by visible text matching the current region.
        Short region name extracted from parentheses: "Asia Pacific (Sydney)" → "Sydney".
        """
        try:
            short = region_text.split("(")[-1].rstrip(")")
            already = self.page.locator("button").filter(has_text=short).all()
            if any(b.is_visible(timeout=500) for b in already):
                print(f"    Region already set to: {region_text}")
                return
            region_btn = None
            for candidate in ["US East", "East", "West", "Europe", "Asia", "South"]:
                visible = [
                    b for b in self.page.locator("button").filter(has_text=candidate).all()
                    if b.is_visible(timeout=300)
                ]
                if visible:
                    region_btn = visible[0]
                    break
            if not region_btn:
                print(f"    Warning: region button not found (may already be correct)")
                return
            region_btn.click()
            self.page.wait_for_timeout(1000)
            self.page.locator('[role="option"]').filter(has_text=region_text).first.click()
            self.page.wait_for_timeout(2000)
            print(f"    Region set to: {region_text}")
        except Exception as e:
            print(f"    Warning: Could not set region: {e}")

    def click_tile(self, data_value: str):
        """
        Click a tile radio by data-value attribute.

        Used for service configuration options like Aurora Serverless v2
        (data-value="auroraServerlessPostgreSQLv2") and OpenSearch Serverless
        (data-value="elasticSearchService-serverlesss").
        """
        try:
            tile = self.page.locator(f"[data-value='{data_value}']").first
            tile.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            tile.click()
            self.page.wait_for_timeout(1000)
        except Exception as e:
            report_error(self.service, f"Click tile data-value='{data_value}'", str(e))

    def fill_label(self, label_text: str, value: str, occurrence: int = 0):
        """
        Fill a form input by label.

        AWSUI numeric inputs have aria-labels like "Field Name Value" or
        "Field Name Enter hint text" — NOT the label text itself. This method tries
        both exact and prefix patterns, selecting the nth visible match.

        Falls back to get_by_label scanning for INPUT elements (skips BUTTON elements
        that share the same label, common in AWSUI compound fields).

        When there are multiple hidden inputs for different billing modes (e.g. DynamoDB
        On-Demand vs Provisioned), only visible ones are considered.
        """
        try:
            sel = f"input[aria-label='{label_text} Value'], input[aria-label='{label_text}']"
            candidates = self.page.locator(sel).all()
            visible = [c for c in candidates if c.is_visible(timeout=1000)]
            if visible:
                idx = occurrence if occurrence < len(visible) else 0
                visible[idx].fill(str(value))
                return
        except Exception:
            pass
        # Fallback: scan get_by_label matches for an INPUT element
        try:
            for elem in self.page.get_by_label(label_text, exact=True).all():
                tag = elem.evaluate("el => el.tagName", timeout=500)
                if tag.upper() == "INPUT":
                    elem.fill(str(value))
                    return
            self.page.get_by_label(label_text, exact=True).first.wait_for(
                state="visible", timeout=SHORT_TIMEOUT
            )
            self.page.get_by_label(label_text, exact=True).first.fill(str(value))
        except Exception as e:
            report_error(self.service, f"fill '{label_text}'", str(e))

    def select_custom_dropdown(self, label_text: str, option_text: str, occurrence: int = 0):
        """
        Open a custom AWSUI dropdown by label and select an option by visible text.

        Dropdown options are rendered as [role="option"] elements.
        """
        try:
            btn = self.page.get_by_label(label_text, exact=True)
            btn = btn.nth(occurrence) if occurrence > 0 else btn.first
            btn.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            btn.click()
            self.page.wait_for_timeout(800)
            self.page.locator('[role="option"]').filter(has_text=option_text).first.click()
            self.page.wait_for_timeout(500)
        except Exception as e:
            report_error(self.service, f"select dropdown '{label_text}' = '{option_text}'", str(e))

    def set_description(self, text: str):
        """Set the optional Description field. Non-fatal if absent."""
        try:
            desc = self.page.get_by_label("Description", exact=True).first
            if desc.is_visible(timeout=2000):
                desc.fill(text)
        except Exception:
            pass

    # ------------------------------------------------------------------ #
    #  Bedrock-specific helpers                                             #
    # ------------------------------------------------------------------ #

    def enable_provider_toggle(self, provider_data_id: str):
        """
        Enable a Bedrock model provider toggle.

        The checkbox input is visually hidden. Click the visible label text span.
        The outer [data-id] span is too wide — clicking it misses the toggle area.

        provider_data_id: "anthropic", "amazon", "meta", etc.

        After region is set to Sydney, only Amazon and Anthropic are available.
        Amazon is enabled by default; Anthropic is OFF by default.
        """
        label_map = {
            "anthropic": "Anthropic",
            "amazon": "Amazon",
            "cohere": "Cohere",
            "meta": "Meta",
            "mistral": "Mistral",
            "deepseek": "DeepSeek",
        }
        label_text = label_map.get(provider_data_id, provider_data_id.capitalize())
        try:
            checkbox = self.page.locator(f"[data-id='{provider_data_id}'] input[type='checkbox']")
            checkbox.wait_for(timeout=SHORT_TIMEOUT)
            if not checkbox.evaluate("el => el.checked"):
                self.page.locator(f"[data-id='{provider_data_id}']").get_by_text(label_text, exact=True).click()
                self.page.wait_for_timeout(2000)
                print(f"    Enabled provider: {label_text}")
            else:
                print(f"    Provider {label_text} already enabled")
        except Exception as e:
            report_error(self.service, f"Enable provider toggle '{provider_data_id}'", str(e))

    def select_bedrock_model(self, provider_index: int, model_text: str):
        """
        Select a model from a Bedrock provider section.

        provider_index: index among VISIBLE "Select Model" dropdowns.
        - 0 = Amazon section (default, always visible)
        - 1 = Anthropic section (visible after enable_provider_toggle("anthropic"))

        Models confirmed available in ap-southeast-2 (Sydney):
        Amazon: Nova Lite, Nova Micro, Nova Pro, Titan Text Embeddings V2
        Anthropic: Claude Haiku 4.5, Claude Opus 4.6, Claude Sonnet 4, 4.5, 4.6

        Embedding models (Titan): use fill_label("Number of documents per month", ...)
        and fill_label("Average tokens per document", ...) — NOT requests/minute.
        """
        try:
            for _ in range(20):
                all_btns = self.page.get_by_label("Select Model", exact=True).all()
                visible = [b for b in all_btns if b.is_visible(timeout=200)]
                if len(visible) > provider_index:
                    break
                self.page.wait_for_timeout(500)
            else:
                report_error(
                    self.service,
                    f"Select Model dropdown index {provider_index}",
                    f"Only {len(visible)} visible dropdowns found",
                )
            visible[provider_index].click()
            self.page.wait_for_timeout(800)
            self.page.locator('[role="option"]').filter(has_text=model_text).first.click()
            self.page.wait_for_timeout(500)
        except Exception as e:
            report_error(self.service, f"Select Bedrock model '{model_text}'", str(e))

    def fill_bedrock_field(self, label_text: str, value: str, provider_index: int = 0):
        """
        Fill a Bedrock field in a specific provider section.

        The form renders one section per provider; fields repeat with same labels.
        provider_index selects which visible section's field to fill.

        IMPORTANT: "Average requests per minute" must be an INTEGER (no decimals).
        """
        try:
            all_fields = self.page.get_by_label(label_text, exact=True).all()
            visible = [f for f in all_fields if f.is_visible(timeout=300)]
            if provider_index >= len(visible):
                report_error(
                    self.service,
                    f"Bedrock field '{label_text}' (provider index {provider_index})",
                    f"Only {len(visible)} visible fields found",
                )
            visible[provider_index].fill(str(value))
        except Exception as e:
            report_error(
                self.service,
                f"fill Bedrock field '{label_text}' (provider index {provider_index})",
                str(e),
            )
