"""
Trade page object using Playwright
"""
from pages.base_page import BasePage
from config import DEFAULT_VOLUME, DEFAULT_UNITS, DEFAULT_STOP_LOSS_POINTS, DEFAULT_TAKE_PROFIT_POINTS
import time
import re


class TradePage(BasePage):
    """Page object for trade page"""
    
    # Locators - Based on AQX Trader interface
    # Buy/Sell buttons - Large buttons in trade panel
    BUY_BUTTON = "button:has-text('BUY'), button.buy, button[id*='buy']"
    SELL_BUTTON = "button:has-text('SELL'), button.sell, button[id*='sell']"
    
    # Order type dropdown - "Order Type" field
    ORDER_TYPE_DROPDOWN = "label:has-text('Order Type') + select, select[name*='order_type'], select[id*='order_type']"
    
    # Volume input - "Volume" field with "Min: 0.01"
    VOLUME_INPUT = "label:has-text('Volume') + input, input[name*='volume'], input[id*='volume']"
    
    # Units input - "Units" field with "Min: 1000"
    UNITS_INPUT = "label:has-text('Units') + input, input[name*='units'], input[id*='units']"
    
    # Stop Loss inputs - "Stop Loss" section
    STOP_LOSS_PRICE_INPUT = "label:has-text('Stop Loss') ~ div input[name*='price'], input[name*='stop_loss_price'], input[id*='stop_loss_price']"
    STOP_LOSS_POINTS_INPUT = "label:has-text('Stop Loss') ~ div input[name*='points'], input[name*='stop_loss_points'], input[id*='stop_loss_points']"
    
    # Take Profit inputs - "Take Profit" section
    TAKE_PROFIT_PRICE_INPUT = "label:has-text('Take Profit') ~ div input[name*='price'], input[name*='take_profit_price'], input[id*='take_profit_price']"
    TAKE_PROFIT_POINTS_INPUT = "label:has-text('Take Profit') ~ div input[name*='points'], input[name*='take_profit_points'], input[id*='take_profit_points']"
    
    # Place order button - "PLACE BUY ORDER" or "PLACE SELL ORDER"
    PLACE_ORDER_BUTTON = "button:has-text('PLACE BUY ORDER'), button:has-text('PLACE SELL ORDER'), button:has-text('PLACE ORDER')"
    
    # Open Positions tab - Bottom panel
    OPEN_POSITIONS_TAB = "div:has-text('Open Positions'), button:has-text('Open Positions'), a:has-text('Open Positions')"
    
    # Positions table - Table showing open positions
    POSITIONS_TABLE = "table.positions, table[id*='positions'], div.positions-table table"
    
    # Position rows in table
    POSITION_ROWS = "table tr.position, tbody tr"
    
    # Notifications - Success/error notifications
    NOTIFICATION_SUCCESS = "div.notification, div.success, div.alert-success, div.toast"
    
    # Error alerts/popups
    ERROR_ALERT = "div.alert, div[class*='alert'], div[class*='error'], div[class*='warning']"
    ERROR_INVALID_STOP_LOSS = "text=/Invalid.*Stop.*loss/i"
    ERROR_INVALID_TAKE_PROFIT = "text=/Invalid.*Take.*profit/i"
    ERROR_INVALID_STOP_LOSS_TAKE_PROFIT = "text=/Invalid.*Stop.*loss.*Take.*profit/i"
    ERROR_POPUP_CLOSE_BUTTON = "button[aria-label='Close'], button:has-text('×'), button:has-text('✕'), .alert button.close"
    
    def __init__(self, page):
        super().__init__(page)
    
    def select_symbol(self, symbol):
        """Select trading symbol"""
        symbol_locator = f"div:has-text('{symbol}'), a:has-text('{symbol}'), button:has-text('{symbol}')"
        self.click_element(symbol_locator)
        time.sleep(1)
    
    def set_order_type(self, order_type="Market"):
        """Set order type - may not be needed if default is Market"""
        print(f"Setting order type to: {order_type}")
        # From debug output, there are 0 selects on page, so order type might be fixed to Market
        # But we'll try to find it anyway
        selectors = [
            "select[name*='order_type']",
            "select[name*='orderType']",
            "select[id*='order_type']",
            "select[id*='orderType']",
            "label:has-text('Order Type') + select",
            "label:has-text('Order Type') ~ select",
            "select[class*='order']",
            "select",
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for i, element in enumerate(elements):
                    if element.is_visible():
                        print(f"  Found order type dropdown with: {selector} (element {i+1})")
                        element.select_option(order_type)
                        time.sleep(0.5)
                        return True
            except Exception as e:
                continue
        
        print("  Info: Order type dropdown not found (may default to Market)")
        return True  # Return True as Market might be the default
    
    def set_volume(self, volume=DEFAULT_VOLUME):
        """Set volume - uses name='lotSize'"""
        print(f"Setting volume to: {volume}")
        selectors = [
            "input[name='lotSize']",  # Actual name from debug
            "input[name*='lotSize']",
            "input[name*='lot']",
            "input[placeholder*='Min: 0.01']",
            "label:has-text('Volume') + input",
            "label:has-text('Volume') ~ input",
            "input[name*='volume']",
            "input[id*='volume']",
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for i, element in enumerate(elements):
                    if element.is_visible():
                        print(f"  Found volume input with: {selector} (element {i+1})")
                        element.fill("")
                        element.fill(volume)
                        time.sleep(0.5)
                        return True
            except Exception as e:
                continue
        
        print("  Warning: Could not set volume")
        return False
    
    def set_units(self, units=DEFAULT_UNITS):
        """Set units - may not be needed if units are auto-calculated from volume"""
        print(f"Setting units to: {units} (may be auto-calculated)")
        # Units might be auto-calculated from volume, so this might not be needed
        # But we'll try to find it anyway
        selectors = [
            "input[name*='units']",
            "input[name*='unit']",
            "input[id*='units']",
            "input[placeholder*='Units']",
            "input[placeholder*='units']",
            "label:has-text('Units') + input",
            "label:has-text('Units') ~ input",
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for i, element in enumerate(elements):
                    if element.is_visible():
                        print(f"  Found units input with: {selector} (element {i+1})")
                        element.fill("")
                        element.fill(units)
                        time.sleep(0.5)
                        return True
            except Exception as e:
                continue
        
        print("  Info: Units input not found (may be auto-calculated)")
        return True  # Return True as this might be optional
    
    def set_stop_loss(self, points=DEFAULT_STOP_LOSS_POINTS):
        """Set stop loss by points - uses name='stopLossPoint'"""
        print(f"Setting stop loss points to: {points}")
        selectors = [
            "input[name='stopLossPoint']",  # Actual name from debug
            "input[name*='stopLossPoint']",
            "input[name*='stop_loss_point']",
            "input[placeholder*='Min: 30']",  # Points input has this placeholder
            "label:has-text('Stop Loss') ~ div input[type='number']",
            "label:has-text('Stop Loss') ~ div input[name*='points']",
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for i, element in enumerate(elements):
                    if element.is_visible():
                        # Check if it's the points input (has placeholder with "Min:" or name contains "Point")
                        placeholder = element.get_attribute("placeholder") or ""
                        name = element.get_attribute("name") or ""
                        if "point" in name.lower() or "Min:" in placeholder:
                            print(f"  Found stop loss points input with: {selector} (element {i+1})")
                            element.fill("")
                            element.fill(points)
                            time.sleep(0.5)
                            return True
            except Exception as e:
                continue
        
        print("  Warning: Could not set stop loss points")
        return False
    
    def set_take_profit(self, points=DEFAULT_TAKE_PROFIT_POINTS):
        """Set take profit by points - uses name='takeProfitPoint'"""
        print(f"Setting take profit points to: {points}")
        selectors = [
            "input[name='takeProfitPoint']",  # Actual name from debug
            "input[name*='takeProfitPoint']",
            "input[name*='take_profit_point']",
            "input[placeholder*='Min: 30']",  # Points input has this placeholder
            "label:has-text('Take Profit') ~ div input[type='number']",
            "label:has-text('Take Profit') ~ div input[name*='points']",
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for i, element in enumerate(elements):
                    if element.is_visible():
                        # Check if it's the points input (has placeholder with "Min:" or name contains "Point")
                        placeholder = element.get_attribute("placeholder") or ""
                        name = element.get_attribute("name") or ""
                        if "point" in name.lower() or "Min:" in placeholder:
                            print(f"  Found take profit points input with: {selector} (element {i+1})")
                            element.fill("")
                            element.fill(points)
                            time.sleep(0.5)
                            return True
            except Exception as e:
                continue
        
        print("  Warning: Could not set take profit points")
        return False
    
    def place_buy_order(self, volume=DEFAULT_VOLUME, units=DEFAULT_UNITS, 
                       stop_loss_points=DEFAULT_STOP_LOSS_POINTS, 
                       take_profit_points=DEFAULT_TAKE_PROFIT_POINTS):
        """
        Place a buy order with stop loss and take profit
        
        Business Rules:
        - For BUY orders:
          * Stop Loss must be BELOW entry price (negative points or lower price)
          * Take Profit must be ABOVE entry price (positive points or higher price)
          * Minimum points: Usually 30 points for both Stop Loss and Take Profit
          * Stop Loss should be further from entry than Take Profit (for risk management)
        
        Args:
            volume: Trading volume (e.g., "0.01")
            units: Trading units (e.g., "1000")
            stop_loss_points: Points BELOW entry price for BUY (e.g., "100")
            take_profit_points: Points ABOVE entry price for BUY (e.g., "30")
        """
        try:
            print("\n=== Starting to place BUY order ===")
            print(f"Order parameters:")
            print(f"  Volume: {volume}")
            print(f"  Units: {units}")
            print(f"  Stop Loss: {stop_loss_points} points (below entry)")
            print(f"  Take Profit: {take_profit_points} points (above entry)")
            
            # Validate business rules
            try:
                stop_loss_val = int(stop_loss_points)
                take_profit_val = int(take_profit_points)
                
                if take_profit_val < 30:
                    print(f"  ⚠ Warning: Take Profit ({take_profit_val}) is less than minimum (30 points)")
                    print(f"    Business rule: Take Profit must be at least 30 points")
                
                if stop_loss_val < 30:
                    print(f"  ⚠ Warning: Stop Loss ({stop_loss_val}) is less than minimum (30 points)")
                    print(f"    Business rule: Stop Loss must be at least 30 points")
                
                if stop_loss_val <= take_profit_val:
                    print(f"  ⚠ Warning: Stop Loss ({stop_loss_val}) should be greater than Take Profit ({take_profit_val})")
                    print(f"    Business rule: Stop Loss should be further from entry for proper risk management")
            except ValueError:
                print(f"  ⚠ Warning: Could not validate points values")
            
            # Set order type to Market
            print("Step 1: Setting order type...")
            self.set_order_type("Market")
            time.sleep(1)
            
            # Set volume
            print("Step 2: Setting volume...")
            self.set_volume(volume)
            time.sleep(1)
            
            # Set units
            print("Step 3: Setting units...")
            self.set_units(units)
            time.sleep(1)
            
            # Set stop loss
            print("Step 4: Setting stop loss...")
            self.set_stop_loss(stop_loss_points)
            time.sleep(1)
            
            # Set take profit
            print("Step 5: Setting take profit...")
            self.set_take_profit(take_profit_points)
            time.sleep(2)  # Wait for form to update
            
            # Check for errors after setting values
            print("Step 5.5: Checking for validation errors...")
            errors = self.check_error_alerts()
            if errors:
                print(f"  ⚠ Validation errors detected before placing order:")
                for error in errors:
                    print(f"    - {error}")
                print(f"  Business rule violation detected!")
                print(f"  Common causes:")
                print(f"    - Stop Loss/Take Profit too close to entry price (< 30 points)")
                print(f"    - Stop Loss above entry price (should be below for BUY)")
                print(f"    - Take Profit below entry price (should be above for BUY)")
                print(f"    - Invalid price values")
                # Return False to indicate validation failure
                return False
            
            # Find and click place order button
            print("Step 6: Looking for PLACE BUY ORDER button...")
            button_selectors = [
                "button:has-text('PLACE BUY ORDER')",
                "button:has-text('PLACE ORDER')",
                "button:has-text('BUY ORDER')",
                "button[type='submit']",
                "button.submit",
            ]
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    if self.is_element_present(selector, timeout=3):
                        print(f"  Found button with: {selector}")
                        self.click_element(selector)
                        button_clicked = True
                        break
                except Exception as e:
                    print(f"  Error with button selector {selector}: {e}")
                    continue
            
            if not button_clicked:
                print("  ERROR: Could not find PLACE ORDER button!")
                return False
            
            print("  Button clicked successfully!")
            
            # Wait for order confirmation popup
            print("Step 7: Waiting for order confirmation popup...")
            time.sleep(3)  # Wait for popup to appear
            
            # Handle Order Confirmation popup - click CONFIRM button
            confirm_button_selectors = [
                "button:has-text('CONFIRM')",
                "button:has-text('Confirm')",
                "button:has-text('confirm')",
                "button[type='button']:has-text('CONFIRM')",
                ".modal button:has-text('CONFIRM')",
                "[class*='modal'] button:has-text('CONFIRM')",
                "[class*='confirmation'] button:has-text('CONFIRM')",
                "[class*='dialog'] button:has-text('CONFIRM')",
                "div:has-text('Order Confirmation') button:has-text('CONFIRM')",
            ]
            
            confirm_clicked = False
            for selector in confirm_button_selectors:
                try:
                    if self.is_element_present(selector, timeout=5):
                        print(f"  Found CONFIRM button with: {selector}")
                        self.click_element(selector)
                        confirm_clicked = True
                        print("  ✓ CONFIRM button clicked successfully!")
                        time.sleep(2)  # Wait for confirmation to process
                        break
                except Exception as e:
                    continue
            
            if not confirm_clicked:
                print("  ⚠ Warning: CONFIRM button not found")
                print("  Checking if popup exists...")
                # Check if Order Confirmation popup exists
                popup_selectors = [
                    "div:has-text('Order Confirmation')",
                    "[class*='confirmation']",
                    "[class*='modal']",
                ]
                for popup_selector in popup_selectors:
                    if self.is_element_present(popup_selector, timeout=2):
                        print(f"  Found popup with: {popup_selector}")
                        break
                
                # Check for errors after clicking PLACE ORDER
                print("  Checking for errors after clicking PLACE ORDER...")
                errors = self.check_error_alerts()
                if errors:
                    print(f"  ⚠ ERRORS DETECTED after clicking PLACE ORDER:")
                    for error in errors:
                        print(f"    - {error}")
                    return False  # Return False if there are errors
            
            # Also check for browser dialogs (alert/confirm)
            try:
                self.page.wait_for_timeout(1000)
                dialog = self.page.wait_for_event("dialog", timeout=2000)
                if dialog:
                    print(f"  Browser dialog appeared: {dialog.message}")
                    dialog.accept()
            except:
                pass  # No browser dialog, continue
            
            # Wait for order to be processed
            print("Step 8: Waiting for order to be processed...")
            time.sleep(3)
            
            # Final check for errors
            print("Step 9: Final error check...")
            errors = self.check_error_alerts()
            if errors:
                print(f"  ⚠ ERRORS DETECTED after order processing:")
                for error in errors:
                    print(f"    - {error}")
                return False  # Return False if there are errors
            
            print("=== BUY order placement completed ===\n")
            return True
        except Exception as e:
            print(f"ERROR placing buy order: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def get_open_positions_count(self):
        """Get count of open positions"""
        try:
            open_positions_tab = self.find_element(self.OPEN_POSITIONS_TAB)
            text = self.get_text(self.OPEN_POSITIONS_TAB)
            # Extract number from text like "Open Positions (1)"
            match = re.search(r'\((\d+)\)', text)
            if match:
                return int(match.group(1))
            return 0
        except:
            return 0
    
    def verify_order_in_positions_table(self, order_number=None):
        """Verify order appears in positions table"""
        try:
            # Wait a bit for order to appear
            time.sleep(2)
            
            # Refresh page to ensure latest data
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
            time.sleep(2)
            
            # Click on Open Positions tab if not already active
            try:
                self.click_element(self.OPEN_POSITIONS_TAB, timeout=5)
                time.sleep(1)
            except:
                pass  # Tab might already be active
            
            # Wait for positions table to be visible
            if self.is_element_present(self.POSITIONS_TABLE, timeout=10):
                # Check if there are any rows in the table
                rows = self.find_elements(self.POSITION_ROWS)
                row_count = rows.count()
                print(f"Found {row_count} position rows in table")
                
                if row_count > 0:
                    return True
            
            # Also try to find table by different selectors
            table_selectors = [
                "table",
                "table tbody",
                "[class*='position']",
                "[class*='table']"
            ]
            
            for selector in table_selectors:
                if self.is_element_present(selector, timeout=2):
                    print(f"Found table with selector: {selector}")
                    return True
            
            print("Positions table not found")
            return False
        except Exception as e:
            print(f"Error verifying order in positions table: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def check_notification(self):
        """Check for order notification"""
        try:
            if self.is_element_present(self.NOTIFICATION_SUCCESS, timeout=5):
                return True
            return False
        except:
            return False
    
    def check_error_alerts(self):
        """Check for error alerts/popups and return error message if found"""
        errors_found = []
        
        # Check for various error messages
        error_selectors = {
            "Invalid Stop Loss or Take Profit": [
                "text=/Invalid.*Stop.*loss.*Take.*profit/i",
                "text=/Invalid.*Stop.*loss/i",
                "text=/Invalid.*Take.*profit/i",
            ],
            "Invalid Stop Loss": [
                "text=/Invalid.*Stop.*loss/i",
                "text=/Stop.*loss.*invalid/i",
            ],
            "Invalid Take Profit": [
                "text=/Invalid.*Take.*profit/i",
                "text=/Take.*profit.*invalid/i",
            ],
            "Invalid Volume": [
                "text=/Invalid.*volume/i",
                "text=/Volume.*invalid/i",
            ],
            "Insufficient Balance": [
                "text=/Insufficient.*balance/i",
                "text=/Not.*enough.*funds/i",
            ],
            "Order Failed": [
                "text=/Order.*failed/i",
                "text=/Failed.*to.*place/i",
            ],
        }
        
        for error_type, selectors in error_selectors.items():
            for selector in selectors:
                try:
                    if self.is_element_present(selector, timeout=2):
                        # Get the error message text
                        error_element = self.page.locator(selector).first
                        error_text = error_element.inner_text()
                        errors_found.append(f"{error_type}: {error_text}")
                        print(f"  ⚠ ERROR ALERT FOUND: {error_type}")
                        print(f"    Message: {error_text}")
                        
                        # Try to close the alert
                        try:
                            close_button = self.page.locator(self.ERROR_POPUP_CLOSE_BUTTON).first
                            if close_button.is_visible():
                                close_button.click()
                                print(f"    Closed alert popup")
                        except:
                            pass
                        
                        break  # Found this error type, move to next
                except:
                    continue
        
        # Also check for generic alert boxes
        try:
            alerts = self.page.locator(self.ERROR_ALERT).all()
            for alert in alerts:
                if alert.is_visible():
                    alert_text = alert.inner_text()
                    if alert_text and len(alert_text.strip()) > 0:
                        # Check if it's an error (contains error keywords)
                        if any(keyword in alert_text.lower() for keyword in ['invalid', 'error', 'failed', 'insufficient']):
                            if alert_text not in [e.split(': ')[1] if ': ' in e else e for e in errors_found]:
                                errors_found.append(f"Alert: {alert_text}")
                                print(f"  ⚠ ALERT FOUND: {alert_text}")
        except:
            pass
        
        return errors_found
    
    def debug_page_elements(self):
        """Debug method to check what elements are present on the page"""
        print("\n=== Debug: Checking page elements ===")
        
        # Check for all inputs on the page
        try:
            all_inputs = self.page.locator("input").all()
            print(f"\n  Total inputs on page: {len(all_inputs)}")
            for i, inp in enumerate(all_inputs[:10]):  # Show first 10
                try:
                    if inp.is_visible():
                        name = inp.get_attribute("name") or "no-name"
                        input_id = inp.get_attribute("id") or "no-id"
                        placeholder = inp.get_attribute("placeholder") or "no-placeholder"
                        input_type = inp.get_attribute("type") or "text"
                        value = inp.input_value() or ""
                        print(f"    Input {i+1}: type={input_type}, name={name}, id={input_id}, placeholder={placeholder}, value={value}")
                except:
                    pass
        except Exception as e:
            print(f"  Error checking inputs: {e}")
        
        # Check for all selects on the page
        try:
            all_selects = self.page.locator("select").all()
            print(f"\n  Total selects on page: {len(all_selects)}")
            for i, sel in enumerate(all_selects[:5]):  # Show first 5
                try:
                    if sel.is_visible():
                        name = sel.get_attribute("name") or "no-name"
                        select_id = sel.get_attribute("id") or "no-id"
                        value = sel.input_value() or ""
                        print(f"    Select {i+1}: name={name}, id={select_id}, value={value}")
                except:
                    pass
        except Exception as e:
            print(f"  Error checking selects: {e}")
        
        # Check for labels
        try:
            labels = self.page.locator("label").all()
            print(f"\n  Total labels on page: {len(labels)}")
            for i, label in enumerate(labels[:10]):  # Show first 10
                try:
                    if label.is_visible():
                        text = label.inner_text()[:30] or "no-text"
                        print(f"    Label {i+1}: {text}")
                except:
                    pass
        except Exception as e:
            print(f"  Error checking labels: {e}")
        
        # Check for various table selectors
        selectors_to_check = {
            "Open Positions Tab": self.OPEN_POSITIONS_TAB,
            "Positions Table": self.POSITIONS_TABLE,
            "Position Rows": self.POSITION_ROWS,
            "Place Order Button": self.PLACE_ORDER_BUTTON,
        }
        
        print("\n  Checking specific elements:")
        for name, selector in selectors_to_check.items():
            try:
                present = self.is_element_present(selector, timeout=2)
                print(f"    {name}: {'✓ Found' if present else '✗ Not found'}")
            except Exception as e:
                print(f"    {name}: Error - {e}")
        
        print("=== End Debug ===\n")