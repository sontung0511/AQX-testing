"""
Configuration file for test automation
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Login credentials
ACCOUNT_ID = "1000584"
PASSWORD = "$i!F34vXWy#T"

# URLs
BASE_URL = "https://aqxtrader.aquariux.com"
TRADE_PAGE_URL = "https://aqxtrader.aquariux.com"

# Test data
DEFAULT_SYMBOL = "AUDUSD"
DEFAULT_VOLUME = "0.01"
DEFAULT_UNITS = "1000"

# Stop Loss and Take Profit points
# Note: Minimum is usually 30 points for both
# For BUY orders:
#   - Stop Loss should be BELOW entry price (negative points or lower price)
#   - Take Profit should be ABOVE entry price (positive points or higher price)
# Example: Entry 0.66830, Stop Loss at 0.66730 (100 points below), Take Profit at 0.66860 (30 points above)
DEFAULT_STOP_LOSS_POINTS = "100"  # Points below entry for BUY
DEFAULT_TAKE_PROFIT_POINTS = "30"  # Points above entry for BUY (minimum 30)

# Wait timeouts
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 20
