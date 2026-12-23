"""
Bài tập 03: Trò chuyện với Python 💬
=====================================
Mục tiêu: Sử dụng input() để nhận dữ liệu từ người dùng
"""

# TODO 1: Hỏi tên người dùng và in lời chào
# Ví dụ: "Xin chào, Minh!"
name = input("Nhập tên của bạn: ")
print(f"Xin chào, {name}!")

# TODO 2: Hỏi tuổi người dùng, tính và in năm sinh
# Gợi ý: Nhớ chuyển input sang int!
age = int(input("Nhập tuổi của bạn: "))
birth_year = 2026 - age
print(f"Năm sinh của bạn là: {birth_year}")

# TODO 3: Hỏi người dùng nhập 2 số, tính và in tổng
# Ví dụ output:
# Nhập số thứ nhất: 15
# Nhập số thứ hai: 27
# Tổng: 15 + 27 = 42
num1 = int(input("Nhập số thứ nhất: "))
num2 = int(input("Nhập số thứ hai: "))
print(f"Tổng: {num1} + {num2} = {num1 + num2}")

# TODO 4 (Thử thách): Tạo Mad Libs mini
# Hỏi người dùng nhập: tên, tính từ, con vật, số
# Rồi in ra câu chuyện vui
story_name = input("Nhập một tên: ")
adj = input("Nhập một tính từ: ")
animal = input("Nhập một con vật: ")
number = input("Nhập một số: ")
print(f"Hôm nay {story_name} gặp một chú {animal} rất {adj} có {number} chiếc đuôi!")
