# Business Logic - AQX Trader Platform

## Tổng quan

AQX Trader là nền tảng giao dịch forex/CFD cho phép người dùng thực hiện các giao dịch mua/bán các cặp tiền tệ và tài sản tài chính.

**URL chính:** https://aqxtrader.aquariux.com/web/trade

## Các màn hình chính

### 1. Login Screen
- **URL:** https://aqxtrader.aquariux.com
- **Chức năng:** Đăng nhập vào hệ thống
- **Inputs:**
  - Account ID
  - Password
- **Output:** Chuyển đến Trade page sau khi login thành công

### 2. Trade Screen
- **URL:** https://aqxtrader.aquariux.com/web/trade
- **Chức năng:** Đặt lệnh giao dịch (Buy/Sell)

#### Các thành phần chính:

**Left Sidebar:**
- Navigation menu: Trade, Markets, Assets, Signal, News, Calendar, Learn, Copy Trade
- Danh sách symbols: All, Favorites, Top Picks, Top Gainers
- Danh sách các cặp tiền (AUDUSD, EURUSD, etc.) với giá và % thay đổi

**Top Bar:**
- Logo AQX Trader
- Search bar: Symbol/Name
- Links: Manage Funds, Try Demo on Mobile
- Account summary: Equity, Profit/Loss, Margin Level
- User profile dropdown
- Server Time

**Main Content - Chart:**
- Candlestick chart hiển thị biến động giá
- Timeframes: 1m, 5m, 15m, 30m, 1H, 4H, 1D, 1W, 1M
- Chart tools: Zoom, Measurement, Settings

**Right Panel - Trade Execution:**
- **BUY/SELL Buttons:** Hiển thị giá mua/bán hiện tại
- **Order Type:** Dropdown (Market, Limit, Stop)
- **Volume:** Input field (Min: 0.01)
- **Units:** Input field (Min: 1000)
- **Fill Policy:** Dropdown (Fill or Kill, etc.)
- **Stop Loss:**
  - Price input ($)
  - Points input (Min: 30)
- **Take Profit:**
  - Price input ($)
  - Points input (Min: 30)
- **PLACE BUY ORDER / PLACE SELL ORDER Button**

**Bottom Panel - Positions/Orders:**
- **Tabs:**
  - Open Positions (count)
  - Pending Orders (count)
  - Positions History
- **Open Positions Table:**
  - Columns: Open Date, Order No., Symbol, Type, Profit/Loss, Volume, Units, Entry Price, Current Price, Track, Edit, Close
- **Actions:** Track, Edit, Close cho mỗi position

### 3. Positions Screen
- **Chức năng:** Quản lý các vị thế đang mở
- **Actions:**
  - Edit position (thay đổi Stop Loss/Take Profit)
  - Partial Close (đóng một phần)
  - Close (đóng toàn bộ)
  - Track position

### 4. Pending Orders Screen
- **Chức năng:** Quản lý các lệnh chờ (Limit/Stop orders)
- **Actions:**
  - Edit pending order
  - Delete pending order
  - Bulk delete

### 5. Order History Screen
- **Chức năng:** Xem lịch sử các giao dịch đã đóng
- **Thông tin:** Open date/time, Close date/time, Order number, Symbol, Type, Volume, Entry price, Exit price, Profit/Loss, Swap

## Business Rules

### 1. Đặt lệnh Market Order

**Quy trình:**
1. Chọn symbol (ví dụ: AUDUSD)
2. Chọn Order Type = Market
3. Nhập Volume (tối thiểu 0.01)
4. Nhập Units (tối thiểu 1000) - có thể tự động tính từ Volume
5. Đặt Stop Loss points (tối thiểu 30 points)
6. Đặt Take Profit points (tối thiểu 30 points)
7. Click "PLACE BUY ORDER" hoặc "PLACE SELL ORDER"
8. Xác nhận trong popup "Order Confirmation"
9. Click "CONFIRM"

**Validation Rules:**

**Cho lệnh BUY:**
- Stop Loss phải THẤP HƠN giá entry (để giới hạn thua lỗ)
- Take Profit phải CAO HƠN giá entry (để chốt lời)
- Cả hai phải ≥ 30 points (minimum)

**Cho lệnh SELL:**
- Stop Loss phải CAO HƠN giá entry
- Take Profit phải THẤP HƠN giá entry
- Cả hai phải ≥ 30 points (minimum)

**Lỗi thường gặp:**
- "Invalid Stop loss or Take profit" - Khi giá trị không hợp lệ
- Stop Loss/Take Profit quá gần entry price (< 30 points)
- Stop Loss/Take Profit sai hướng (BUY nhưng Stop Loss cao hơn entry)

### 2. Order Confirmation Popup

Sau khi click "PLACE BUY ORDER", một popup "Order Confirmation" xuất hiện với:
- Symbol
- Action (BUY/SELL)
- Volume
- Units
- Stop Loss
- Take Profit
- Fill Policy

**Actions:**
- CANCEL: Hủy lệnh
- CONFIRM: Xác nhận và đặt lệnh

### 3. Open Positions

**Hiển thị:**
- Tất cả các vị thế đang mở
- Thông tin: Order No., Symbol, Type, Profit/Loss, Volume, Units, Entry Price, Current Price
- Actions: Track, Edit, Close

**Edit Position:**
- Có thể thay đổi Stop Loss và Take Profit
- Validation tương tự như khi đặt lệnh mới

**Close Position:**
- Đóng toàn bộ vị thế
- Order sẽ chuyển sang Positions History

**Partial Close:**
- Đóng một phần volume
- Vị thế còn lại vẫn mở

### 4. Pending Orders

**Hiển thị:**
- Các lệnh Limit/Stop đang chờ
- Có thể Edit hoặc Delete

**Edit Pending Order:**
- Có thể thay đổi: Price, Volume, Units, Stop Loss, Take Profit, Expiry

### 5. Bulk Actions

**Bulk Close:**
- Chọn nhiều positions
- Click "Bulk Close"
- Xác nhận
- Tất cả positions được chọn sẽ đóng

**Bulk Delete:**
- Chọn nhiều pending orders
- Click "Bulk Delete"
- Xác nhận
- Tất cả pending orders được chọn sẽ bị xóa

## Data Flow

### Flow đặt lệnh Market Buy:

```
1. Login → Trade Page
2. Chọn Symbol (AUDUSD)
3. Điền form:
   - Order Type: Market
   - Volume: 0.01
   - Units: 1000
   - Stop Loss Points: 100
   - Take Profit Points: 30
4. Click "PLACE BUY ORDER"
5. Popup "Order Confirmation" xuất hiện
6. Click "CONFIRM"
7. Order được xử lý
8. Order xuất hiện trong "Open Positions" table
9. Notification (nếu có) hiển thị
```

### Flow Edit Position:

```
1. Vào Open Positions tab
2. Tìm position cần edit
3. Click "Edit" button
4. Thay đổi Stop Loss/Take Profit
5. Save
6. Position được cập nhật
```

### Flow Close Position:

```
1. Vào Open Positions tab
2. Tìm position cần đóng
3. Click "Close" button
4. Xác nhận
5. Position được đóng
6. Chuyển sang Positions History
```

## Technical Details

### Input Fields (từ debug output):

- **Volume:** `input[name='lotSize']`
- **Stop Loss Points:** `input[name='stopLossPoint']`
- **Take Profit Points:** `input[name='takeProfitPoint']`
- **Stop Loss Price:** `input[name='stopLoss']`
- **Take Profit Price:** `input[name='takeProfit']`

### Selectors quan trọng:

- **PLACE BUY ORDER Button:** `button:has-text('PLACE BUY ORDER')`
- **CONFIRM Button:** `button:has-text('CONFIRM')`
- **Open Positions Tab:** `div:has-text('Open Positions')`
- **Positions Table:** `table` hoặc `tbody tr`

### Error Messages:

- "Invalid Stop loss or Take profit" - Validation error
- Các lỗi khác sẽ hiển thị trong alert/popup

## Best Practices

1. **Risk Management:**
   - Stop Loss nên đặt xa hơn Take Profit (ví dụ: 100 points vs 30 points)
   - Tỷ lệ Risk/Reward nên là 2:1 hoặc 3:1

2. **Order Placement:**
   - Luôn kiểm tra giá trị trước khi đặt lệnh
   - Đảm bảo Stop Loss và Take Profit ≥ 30 points
   - Xác nhận trong popup trước khi đặt lệnh

3. **Position Management:**
   - Theo dõi Profit/Loss thường xuyên
   - Điều chỉnh Stop Loss/Take Profit khi cần
   - Sử dụng Partial Close để quản lý rủi ro
