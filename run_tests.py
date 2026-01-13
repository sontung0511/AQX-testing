#!/usr/bin/env python3
"""
Simple script to run tests
"""
import subprocess
import sys


def run_tests():
    """Run pytest with appropriate arguments"""
    import sys
    import os
    
    # Try to use Python 3.10+ from Homebrew first, fallback to system python3
    python_cmd = None
    if os.path.exists("/opt/homebrew/bin/python3.10"):
        python_cmd = "/opt/homebrew/bin/python3.10"
    elif os.path.exists("/opt/homebrew/bin/python3.12"):
        python_cmd = "/opt/homebrew/bin/python3.12"
    elif os.path.exists("/opt/homebrew/bin/python3.11"):
        python_cmd = "/opt/homebrew/bin/python3.11"
    else:
        python_cmd = sys.executable
    
    # Use python3 -m pytest to ensure it works even if pytest is not in PATH
    # Browser will be visible (headed mode) by default
    cmd = [
        python_cmd, "-m", "pytest",
        "tests/test_trade_page.py",
        "-v",
        "--tb=short",
        "--html=report.html",
        "--self-contained-html",
        "--headed"  # Show browser window
    ]
    
    print(f"Using Python: {python_cmd}")
    print(f"Python version: ", end="")
    subprocess.run([python_cmd, "--version"])
    print("\nRunning tests...")
    print(f"Command: {' '.join(cmd)}\n")
    
    result = subprocess.run(cmd)
    return result.returncode


if __name__ == "__main__":
    sys.exit(run_tests())
