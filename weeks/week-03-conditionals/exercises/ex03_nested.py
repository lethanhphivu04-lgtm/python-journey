"""
Bài tập 03: Điều kiện lồng nhau 🪆
====================================
Mục tiêu: Xử lý logic phức tạp với if lồng nhau
"""

# TODO 1: ATM rút tiền
# Nhập số dư hiện tại và số tiền muốn rút
# Kiểm tra: số tiền rút > 0? Đủ số dư không? Bội số 50,000?
# In thông báo phù hợp
balance = int(input("Nhập số dư hiện tại: "))
withdraw = int(input("Nhập số tiền muốn rút: "))
if withdraw <= 0:
    print("Số tiền rút phải lớn hơn 0.")
elif withdraw > balance:
    print("Số dư không đủ.")
elif withdraw % 50_000 != 0:
    print("Số tiền rút phải là bội số của 50,000.")
else:
    balance -= withdraw
    print(f"Rút thành công {withdraw:,} VNĐ. Số dư còn lại: {balance:,} VNĐ.")

# TODO 2: Xếp loại BMI
# Nhập chiều cao (m) và cân nặng (kg)
# BMI = weight / height^2
# < 18.5: Thiếu cân → gợi ý tăng cân
# 18.5-24.9: Bình thường → khen
# 25-29.9: Thừa cân → cảnh báo nhẹ
# >= 30: Béo phì → khuyến nghị gặp bác sĩ
height = float(input("Nhập chiều cao (m): "))
weight = float(input("Nhập cân nặng (kg): "))
bmi = weight / (height ** 2)
print(f"BMI: {bmi:.1f}")
if bmi < 18.5:
    print("Thiếu cân — hãy ăn uống đủ chất để tăng cân.")
elif bmi < 25:
    print("Bình thường — rất tốt, hãy duy trì nhé!")
elif bmi < 30:
    print("Thừa cân — nên điều chỉnh chế độ ăn và tập luyện.")
else:
    print("Béo phì — khuyến nghị gặp bác sĩ để được tư vấn.")

# TODO 3: Máy bán vé xem phim
# Nhập: loại vé (thuong/vip), ngày (thuong/cuoi_tuan), tuổi
# Giá cơ bản: thường 80k, VIP 120k
# Cuối tuần: +30%
# Trẻ em (<12) và người cao tuổi (>=65): giảm 50%
# Sinh viên (18-25): giảm 20%
# In giá vé cuối cùng
ticket_type = input("Loại vé (thuong/vip): ").strip().lower()
day_type = input("Ngày (thuong/cuoi_tuan): ").strip().lower()
age = int(input("Tuổi: "))

price = 120_000 if ticket_type == "vip" else 80_000
if day_type == "cuoi_tuan":
    price *= 1.3
if age < 12 or age >= 65:
    price *= 0.5
elif 18 <= age <= 25:
    price *= 0.8

print(f"Giá vé cuối cùng: {price:,.0f} VNĐ")
