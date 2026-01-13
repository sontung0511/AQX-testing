"""
Helper utility functions for test automation
"""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_for_page_load(driver, timeout=10):
    """Wait for page to fully load"""
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script('return document.readyState') == 'complete'
    )


def scroll_to_element(driver, element):
    """Scroll to element to make it visible"""
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    time.sleep(0.5)


def safe_click(driver, by, value, timeout=10):
    """Safely click element with retry"""
    try:
        wait = WebDriverWait(driver, timeout)
        element = wait.until(EC.element_to_be_clickable((by, value)))
        scroll_to_element(driver, element)
        element.click()
        return True
    except Exception as e:
        print(f"Failed to click element: {e}")
        return False


def safe_send_keys(driver, by, value, text, timeout=10):
    """Safely send keys to element"""
    try:
        wait = WebDriverWait(driver, timeout)
        element = wait.until(EC.presence_of_element_located((by, value)))
        element.clear()
        element.send_keys(text)
        return True
    except Exception as e:
        print(f"Failed to send keys: {e}")
        return False


def get_element_text_safe(driver, by, value, timeout=10, default=""):
    """Safely get text from element"""
    try:
        wait = WebDriverWait(driver, timeout)
        element = wait.until(EC.presence_of_element_located((by, value)))
        return element.text
    except Exception:
        return default
