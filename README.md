# AQX Trader Test Automation

Framework test automation cho nền tảng giao dịch AQX Trader sử dụng Python 3.10+ và Playwright.

**Website:** https://aqxtrader.aquariux.com/web/trade

## Yêu cầu

- Python 3.10+ (khuyến nghị)
- Playwright browsers (sẽ được cài đặt tự động)
- Kết nối internet

## Cài đặt

### Cài đặt Python 3.10+ và Dependencies

1. Cài đặt Python 3.10 qua Homebrew:

```bash
brew install python@3.10
```

2. Cài đặt dependencies:

```bash
/opt/homebrew/bin/python3.10 -m pip install -r requirements.txt
```

3. Cài đặt Playwright browsers:

```bash
/opt/homebrew/bin/python3.10 -m playwright install chromium
```

Hoặc sử dụng script tự động:

```bash
chmod +x setup_python.sh
./setup_python.sh
```

## Cấu hình

Thông tin đăng nhập và URLs được cấu hình trong `config.py`:

- Account ID: 1000584
- Password: $i!F34vXWy#T
- URL: https://aqxtrader.aquariux.com

## Chạy Tests

### Chạy test theo file (Khuyến nghị):

```bash
# Chạy test trade page
pytest tests/test_trade_page.py -v -s --headed

# Hoặc với Python 3.10
/opt/homebrew/bin/python3.10 -m pytest tests/test_trade_page.py -v -s --headed

# Chạy test cụ thể
pytest tests/test_trade_page.py::TestTradePage::test_01_place_market_buy_order_with_stop_loss_take_profit -v -s --headed

# Chạy tất cả tests
pytest tests/ -v -s --headed
```

### Sử dụng script helper:

```bash
# Chạy test file
python3 run_single_test.py test_trade_page

# Hoặc với đường dẫn đầy đủ
python3 run_single_test.py tests/test_trade_page.py
```

### Chạy với HTML report:

```bash
/opt/homebrew/bin/python3.10 -m pytest tests/test_trade_page.py --html=report.html --self-contained-html
```

### Thêm Python 3.10 vào PATH (Tùy chọn)

Nếu muốn dùng `python3.10` trực tiếp, thêm vào PATH:

```bash
# Thêm vào ~/.zshrc
export PATH="/opt/homebrew/bin:$PATH"
```

Sau đó reload: `source ~/.zshrc`

## Cấu trúc Project

```
tester/
├── config.py                 # File cấu hình
├── conftest.py              # Pytest fixtures
├── requirements.txt         # Python dependencies
├── README.md                # File này
├── BUSINESS_LOGIC.md        # Business logic của AQX Trader
├── run_tests.py             # Script chạy tất cả tests
├── setup_python.sh          # Script setup Python 3.10+
├── pages/
│   ├── base_page.py        # Base page class
│   ├── login_page.py       # Login page object
│   └── trade_page.py       # Trade page object
├── tests/
│   └── test_trade_page.py  # Test cases cho Trade page (tất cả test cases)
└── utils/
    └── helpers.py          # Helper functions
```

## Test Cases

### Đã implement

- ✅ **Test Case 1**: Place Market Buy Order with Stop Loss and Take Profit

### TODO (Cần implement)

- ⏳ **Test Case 2**: Edit Open Position
- ⏳ **Test Case 3**: Partial Close Open Position
- ⏳ **Test Case 4**: Close Open Position
- ⏳ **Test Case 5**: Place Limit Order with Expiry
- ⏳ **Test Case 6**: Place Stop Order with Expiry
- ⏳ **Test Case 7**: Edit Pending Orders
- ⏳ **Test Case 8**: Validate Order Details with Notifications
- ⏳ **Test Case 9**: Validate Order History Data
- ⏳ **Test Case 10**: Bulk Close Orders
- ⏳ **Test Case 11**: Bulk Delete Pending Orders

## Lưu ý quan trọng

- **Locators**: Các locators trong page objects có thể cần điều chỉnh dựa trên cấu trúc HTML thực tế của website. Sử dụng browser developer tools để inspect elements và cập nhật locators.

- **Wait Times**: Một số thời gian chờ có thể cần điều chỉnh dựa trên tốc độ mạng và thời gian load trang. Có thể chỉnh sửa trong `config.py`.

- **Playwright**: Test sử dụng Playwright để quản lý browsers tự động. Browser sẽ hiển thị mặc định (không headless) để bạn có thể xem test chạy. Để chạy headless: `pytest --headed=false`

### Điều chỉnh Locators:

Nếu test fail do không tìm thấy element:

1. Mở website trong Chrome
2. Right-click vào element và chọn "Inspect"
3. Ghi chú các attributes của element (id, name, class, etc.)
4. Cập nhật locator tương ứng trong các file page object
5. Sử dụng XPath hoặc CSS selectors khi cần

### Debugging:

- Sử dụng flag `-s` với pytest để xem print statements: `/opt/homebrew/bin/python3.10 -m pytest -s tests/test_trade_page.py`
- Sử dụng flag `--pdb` để vào debugger khi fail: `/opt/homebrew/bin/python3.10 -m pytest --pdb tests/test_trade_page.py`

## Git Commits

Theo yêu cầu:

- Initial commit: Project setup và test case đầu tiên
- End commit: Implementation cuối cùng
