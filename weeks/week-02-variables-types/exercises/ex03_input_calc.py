"""
Bài tập 03: Máy tính nhận input 🖥️
====================================
Mục tiêu: Kết hợp input() với tính toán
"""

# TODO 1: Nhập 2 số từ người dùng, in ra tổng, hiệu, tích, thương
a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))
print(f"Tổng: {a + b}")
print(f"Hiệu: {a - b}")
print(f"Tích: {a * b}")
print(f"Thương: {a / b if b != 0 else 'Không thể chia cho 0'}")

# TODO 2: Nhập bán kính hình tròn, tính và in:
# - Diện tích = π × r²
# - Chu vi = 2 × π × r
# Dùng pi = 3.14159
pi = 3.14159
r = float(input("Nhập bán kính: "))
print(f"Diện tích: {pi * r ** 2:.2f}")
print(f"Chu vi: {2 * pi * r:.2f}")

# TODO 3: Nhập giá gốc và % giảm giá
# Tính và in giá sau khi giảm
# Ví dụ: Giá gốc 500,000, giảm 20% → 400,000
original_price = float(input("Nhập giá gốc: "))
discount_pct = float(input("Nhập % giảm giá: "))
final_price = original_price * (1 - discount_pct / 100)
print(f"Giá sau giảm: {final_price:,.0f}")

# TODO 4 (Thử thách): Máy đổi tiền
# Nhập số tiền VNĐ, tỷ giá USD/VNĐ
# In ra số USD tương ứng (làm tròn 2 chữ số)
vnd = float(input("Nhập số tiền VNĐ: "))
rate = float(input("Nhập tỷ giá USD/VNĐ: "))
usd = vnd / rate
print(f"Số USD tương ứng: {usd:.2f}")
