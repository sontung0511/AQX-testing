"""
Base page class for page object model using Playwright
"""
from playwright.sync_api import Page, expect
from config import EXPLICIT_WAIT


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = EXPLICIT_WAIT * 1000  # Convert to milliseconds
    
    def find_element(self, selector, timeout=None):
        """Find element with explicit wait"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        return self.page.locator(selector).first
    
    def find_elements(self, selector, timeout=None):
        """Find elements with explicit wait"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        return self.page.locator(selector)
    
    def click_element(self, selector, timeout=None):
        """Click element with explicit wait"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        self.page.locator(selector).first.click(timeout=timeout_ms)
    
    def send_keys(self, selector, text, timeout=None):
        """Send keys to element with explicit wait"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        element = self.page.locator(selector).first
        element.fill("", timeout=timeout_ms)  # Clear first
        element.fill(text, timeout=timeout_ms)
    
    def get_text(self, selector, timeout=None):
        """Get text from element"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        return self.page.locator(selector).first.inner_text(timeout=timeout_ms)
    
    def is_element_present(self, selector, timeout=5):
        """Check if element is present"""
        try:
            timeout_ms = timeout * 1000
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
            return True
        except Exception:
            return False
    
    def wait_for_element_visible(self, selector, timeout=None):
        """Wait for element to be visible"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
        except Exception as e:
            print(f"Timeout waiting for element: {selector}")
            print(f"Error: {e}")
            raise
    
    def select_option(self, selector, value, timeout=None):
        """Select option from dropdown"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        self.page.locator(selector).first.select_option(value, timeout=timeout_ms)
    
    def get_attribute(self, selector, attribute, timeout=None):
        """Get attribute value from element"""
        timeout_ms = (timeout or EXPLICIT_WAIT) * 1000
        return self.page.locator(selector).first.get_attribute(attribute, timeout=timeout_ms)
    
    def wait_for_load_state(self, state="load"):
        """Wait for page load state"""
        self.page.wait_for_load_state(state)
