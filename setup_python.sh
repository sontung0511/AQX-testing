#!/bin/bash
# Setup script to use Python 3.10+

echo "Setting up Python 3.10+ for test automation..."

# Check if Python 3.10+ is available
if [ -f "/opt/homebrew/bin/python3.10" ]; then
    PYTHON_CMD="/opt/homebrew/bin/python3.10"
    echo "✓ Found Python 3.10 at $PYTHON_CMD"
elif [ -f "/opt/homebrew/bin/python3.12" ]; then
    PYTHON_CMD="/opt/homebrew/bin/python3.12"
    echo "✓ Found Python 3.12 at $PYTHON_CMD"
elif [ -f "/opt/homebrew/bin/python3.11" ]; then
    PYTHON_CMD="/opt/homebrew/bin/python3.11"
    echo "✓ Found Python 3.11 at $PYTHON_CMD"
else
    echo "✗ Python 3.10+ not found. Installing via Homebrew..."
    brew install python@3.10
    PYTHON_CMD="/opt/homebrew/bin/python3.10"
fi

# Show Python version
echo ""
echo "Python version:"
$PYTHON_CMD --version

# Install dependencies
echo ""
echo "Installing dependencies..."
$PYTHON_CMD -m pip install -r requirements.txt

# Install Playwright browsers
echo ""
echo "Installing Playwright browsers..."
$PYTHON_CMD -m playwright install chromium

echo ""
echo "✓ Setup complete!"
echo ""
echo "To run tests, use:"
echo "  $PYTHON_CMD -m pytest tests/test_trade_page.py -v"
echo ""
echo "Or use the run script:"
echo "  python3 run_tests.py"
