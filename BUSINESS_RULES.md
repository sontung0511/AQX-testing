# Business Rules for Trading Platform

## Stop Loss và Take Profit Rules

### Cho lệnh BUY (Mua):
- **Stop Loss**: Phải THẤP HƠN giá entry (giá vào lệnh)
  - Ví dụ: Entry = 0.66830, Stop Loss = 0.66730 (100 points thấp hơn)
  - Minimum: 30 points
  
- **Take Profit**: Phải CAO HƠN giá entry
  - Ví dụ: Entry = 0.66830, Take Profit = 0.66860 (30 points cao hơn)
  - Minimum: 30 points

### Cho lệnh SELL (Bán):
- **Stop Loss**: Phải CAO HƠN giá entry
- **Take Profit**: Phải THẤP HƠN giá entry

## Validation Rules

### Lỗi "Invalid Stop loss or Take profit" xảy ra khi:

1. **Giá trị quá nhỏ**:
   - Stop Loss hoặc Take Profit < 30 points (minimum)
   
2. **Sai hướng**:
   - BUY: Stop Loss cao hơn entry hoặc Take Profit thấp hơn entry
   - SELL: Stop Loss thấp hơn entry hoặc Take Profit cao hơn entry

3. **Giá trị không hợp lệ**:
   - Giá trị âm
   - Giá trị quá lớn (vượt quá spread cho phép)
   - Format không đúng

4. **Risk Management**:
   - Stop Loss quá gần entry (< 30 points) → Rủi ro cao
   - Take Profit quá gần entry (< 30 points) → Lợi nhuận không đáng kể

## Best Practices

1. **Stop Loss**: Nên đặt xa hơn Take Profit để quản lý rủi ro tốt
   - Ví dụ: Stop Loss = 100 points, Take Profit = 30 points

2. **Take Profit**: Ít nhất 30 points để đảm bảo có lợi nhuận sau khi trừ spread

3. **Risk/Reward Ratio**: 
   - Tỷ lệ Stop Loss / Take Profit nên là 2:1 hoặc 3:1
   - Ví dụ: Stop Loss 100 points, Take Profit 30-50 points

## Test Values

### Valid Values:
```python
# BUY Order
stop_loss_points = "100"    # 100 points below entry
take_profit_points = "30"   # 30 points above entry (minimum)

# SELL Order  
stop_loss_points = "100"    # 100 points above entry
take_profit_points = "30"   # 30 points below entry (minimum)
```

### Invalid Values (sẽ gây lỗi):
```python
# Too small
stop_loss_points = "10"     # < 30 points minimum
take_profit_points = "20"    # < 30 points minimum

# Wrong direction for BUY
stop_loss_points = "-100"   # Negative (should be positive for BUY)
take_profit_points = "-30"  # Negative (should be positive for BUY)
```
