"""
Login page object using Playwright
"""
from pages.base_page import BasePage
from config import ACCOUNT_ID, PASSWORD
import time


class LoginPage(BasePage):
    """Page object for login page"""
    
    # Locators - Flexible locators for login form
    ACCOUNT_ID_INPUT = "input[type='text'][name*='account'], input[id*='account'], input[placeholder*='account'], input[name='account_id'], input[id='account_id']"
    PASSWORD_INPUT = "input[type='password'][name*='password'], input[id*='password'], input[name='password'], input[id='password']"
    LOGIN_BUTTON = "button:has-text('Login'), button:has-text('Sign In'), button:has-text('Log In'), button[type='submit']"
    
    def __init__(self, page):
        super().__init__(page)
    
    def login(self, account_id=ACCOUNT_ID, password=PASSWORD):
        """Login to the trading platform"""
        try:
            print("Waiting for login form...")
            
            # Try multiple selectors for account ID input
            account_selectors = [
                "input[type='text'][name*='account']",
                "input[id*='account']",
                "input[placeholder*='account']",
                "input[name='account_id']",
                "input[id='account_id']",
                "input[type='text']",
            ]
            
            account_found = False
            for selector in account_selectors:
                try:
                    if self.is_element_present(selector, timeout=3):
                        print(f"Found account input with selector: {selector}")
                        self.send_keys(selector, account_id)
                        account_found = True
                        break
                except:
                    continue
            
            if not account_found:
                raise Exception("Could not find account ID input field")
            
            time.sleep(0.5)
            
            # Try multiple selectors for password input
            password_selectors = [
                "input[type='password'][name*='password']",
                "input[id*='password']",
                "input[name='password']",
                "input[id='password']",
                "input[type='password']",
            ]
            
            password_found = False
            for selector in password_selectors:
                try:
                    if self.is_element_present(selector, timeout=3):
                        print(f"Found password input with selector: {selector}")
                        self.send_keys(selector, password)
                        password_found = True
                        break
                except:
                    continue
            
            if not password_found:
                raise Exception("Could not find password input field")
            
            time.sleep(0.5)
            
            # Try multiple selectors for login button
            button_selectors = [
                "button:has-text('Login')",
                "button:has-text('Sign In')",
                "button:has-text('Log In')",
                "button[type='submit']",
                "button.submit",
                "input[type='submit']",
            ]
            
            button_found = False
            for selector in button_selectors:
                try:
                    if self.is_element_present(selector, timeout=3):
                        print(f"Found login button with selector: {selector}")
                        self.click_element(selector)
                        button_found = True
                        break
                except:
                    continue
            
            if not button_found:
                raise Exception("Could not find login button")
            
            # Wait for page to load after login (with timeout)
            print("Waiting for page to load after login...")
            try:
                self.page.wait_for_load_state("networkidle", timeout=15000)  # 15 seconds max
            except:
                print("Network idle timeout, continuing anyway...")
                pass
            
            time.sleep(3)  # Additional wait for redirect
            print("Login completed")
        except Exception as e:
            print(f"Error during login: {e}")
            import traceback
            traceback.print_exc()
            raise
