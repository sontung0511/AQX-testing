"""
Test cases for Trade Page automation using Playwright
"""
import pytest
import time
from playwright.sync_api import Page
from pages.trade_page import TradePage
from config import BASE_URL, DEFAULT_SYMBOL


class TestTradePage:
    """Test suite for Trade Page functionality - Login once for all tests"""
    
    def test_01_place_market_buy_order_with_stop_loss_take_profit(self, logged_in_page_class: Page):
        """
        Test Case 1: Place Market Buy Order with Stop Loss and Take Profit
        """
        page = logged_in_page_class
        
        # Navigate to trade page
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        try:
            # Initialize Trade Page
            trade_page = TradePage(page)
            
            # Select symbol
            print(f"Selecting symbol: {DEFAULT_SYMBOL}...")
            trade_page.select_symbol(DEFAULT_SYMBOL)
            time.sleep(2)
            
            # Get initial positions count
            initial_positions = trade_page.get_open_positions_count()
            print(f"Initial open positions count: {initial_positions}")
            
            # Place buy order with stop loss and take profit
            print("Placing buy order with Stop Loss and Take Profit...")
            order_placed = trade_page.place_buy_order(
                volume="0.01",
                units="1000",
                stop_loss_points="100",
                take_profit_points="30"
            )
            
            assert order_placed, "Failed to place buy order"
            
            # Wait for order to be processed
            print("Waiting for order to be processed...")
            time.sleep(5)
            
            # Verify order notification (optional)
            notification_present = trade_page.check_notification()
            if notification_present:
                print("✓ Order notification appeared")
            else:
                print("⚠ Order notification not found (may be normal)")
            
            # Verify positions count increased
            print("Checking positions count...")
            final_positions = trade_page.get_open_positions_count()
            print(f"Final open positions count: {final_positions}")
            
            time.sleep(3)
            final_positions_after_wait = trade_page.get_open_positions_count()
            print(f"Positions count after additional wait: {final_positions_after_wait}")
            
            # Verify order appears in positions table
            print("Verifying order in Open Positions table...")
            positions_verified = trade_page.verify_order_in_positions_table()
            
            # Assertions
            positions_increased = final_positions_after_wait > initial_positions
            table_has_rows = positions_verified
            
            assert positions_increased or table_has_rows, (
                f"Order should appear in Open Positions. "
                f"Initial: {initial_positions}, Final: {final_positions_after_wait}, "
                f"Table verified: {table_has_rows}"
            )
            
            print(f"\n✓ Test PASSED: Market Buy Order placed successfully")
            print(f"  - Initial positions: {initial_positions}")
            print(f"  - Final positions: {final_positions_after_wait}")
            print(f"  - Order notification: {'Present' if notification_present else 'Not found'}")
            
        except Exception as e:
            print(f"\n✗ Test FAILED: {str(e)}")
            raise
    
    # TODO: Test Case 11 - Bulk Delete Pending Orders
    def test_11_bulk_delete_pending_orders(self):
        """TODO: Bulk Delete Pending Orders"""
        pytest.skip("TODO: Implement bulk delete pending orders test")
