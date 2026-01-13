"""
Pytest configuration and fixtures using Playwright
"""
import pytest
from playwright.sync_api import Page
from config import BASE_URL


@pytest.fixture(scope="function")
def browser_context_args(browser_context_args):
    """Configure browser context arguments - browser will be visible by default"""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="function")
def page(page: Page):
    """Create a new page with visible browser (not headless)"""
    # Set longer timeout
    page.set_default_timeout(30000)  # 30 seconds
    
    yield page


@pytest.fixture(scope="function")
def logged_in_page(page: Page):
    """Create page and login to the platform - function scope (login mỗi test)"""
    from pages.login_page import LoginPage
    import time
    
    try:
        print(f"Navigating to {BASE_URL}...")
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
        
        # Wait a bit for page to start loading
        time.sleep(2)
        
        # Try to wait for network idle, but don't wait forever
        try:
            page.wait_for_load_state("networkidle", timeout=10000)
        except:
            print("Network idle timeout, continuing...")
            pass
        
        login_page = LoginPage(page)
        login_page.login()
        
        # Wait for page to fully load after login (with timeout)
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except:
            print("Post-login network idle timeout, continuing...")
            pass
        
        time.sleep(2)  # Additional wait
        
        yield page
    except Exception as e:
        print(f"Error in logged_in_page fixture: {e}")
        import traceback
        traceback.print_exc()
        raise


@pytest.fixture(scope="class")
def logged_in_page_class(browser):
    """Create page and login to the platform - class scope (login 1 lần cho cả class)"""
    from pages.login_page import LoginPage
    import time
    
    # Create browser context with same settings as function scope
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        ignore_https_errors=True,
    )
    page = context.new_page()
    page.set_default_timeout(30000)
    
    try:
        print(f"\n[CLASS FIXTURE] Logging in once for all tests in class...")
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
        
        time.sleep(2)
        
        try:
            page.wait_for_load_state("networkidle", timeout=10000)
        except:
            pass
        
        login_page = LoginPage(page)
        login_page.login()
        
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except:
            pass
        
        time.sleep(2)
        
        yield page
    except Exception as e:
        print(f"Error in logged_in_page_class fixture: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        context.close()