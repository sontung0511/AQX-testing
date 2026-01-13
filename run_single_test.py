#!/usr/bin/env python3
"""
Script để chạy test theo file
Usage: python3 run_single_test.py <test_file>
Example: python3 run_single_test.py test_trade_page
"""
import subprocess
import sys
import os


def list_tests():
    """Liệt kê tất cả các test files có sẵn"""
    print("\nCác test files có sẵn:")
    print("=" * 60)
    print("  test_trade_page.py  - Test Trade Page (Place Order, Edit, Close, etc.)")
    print("=" * 60)


def run_test(test_file):
    """Chạy một test file cụ thể"""
    # Thêm .py nếu chưa có
    if not test_file.endswith('.py'):
        test_file = test_file + '.py'
    
    # Thêm đường dẫn tests/ nếu chưa có
    if not test_file.startswith('tests/'):
        test_file = f"tests/{test_file}"
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(test_file):
        print(f"Error: File {test_file} không tồn tại!")
        list_tests()
        return 1
    
    # Try to use Python 3.10+ from Homebrew first
    python_cmd = None
    if os.path.exists("/opt/homebrew/bin/python3.10"):
        python_cmd = "/opt/homebrew/bin/python3.10"
    elif os.path.exists("/opt/homebrew/bin/python3.12"):
        python_cmd = "/opt/homebrew/bin/python3.12"
    elif os.path.exists("/opt/homebrew/bin/python3.11"):
        python_cmd = "/opt/homebrew/bin/python3.11"
    else:
        python_cmd = sys.executable
    
    cmd = [
        python_cmd, "-m", "pytest",
        test_file,
        "-v",
        "-s",  # Show print statements
        "--tb=short",
        "--headed",  # Show browser
    ]
    
    print(f"\n{'='*60}")
    print(f"Chạy test file: {test_file}")
    print(f"{'='*60}")
    print(f"Command: {' '.join(cmd)}\n")
    
    result = subprocess.run(cmd)
    return result.returncode


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 run_single_test.py <test_file>")
        print("Example: python3 run_single_test.py test_trade_page")
        print("         python3 run_single_test.py tests/test_trade_page.py")
        list_tests()
        sys.exit(1)
    
    test_file = sys.argv[1]
    
    if test_file == "list" or test_file == "ls":
        list_tests()
        sys.exit(0)
    
    sys.exit(run_test(test_file))
