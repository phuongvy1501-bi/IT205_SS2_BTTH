import datetime

# Lấy năm hiện tại
current_year = datetime.datetime.now().year

# 1. Nhập thông tin bệnh nhân
name = input("Nhập tên bệnh nhân: ")
year_of_birth = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
cost = float(input("Nhập chi phí khám: "))

# 2. Kiểm tra dữ liệu hợp lệ
if not name:
    print("Tên không được để trống")
    exit()

if year_of_birth < 1900 or year_of_birth > current_year:
    print("Năm sinh không hợp lệ")
    exit()

if days_sick < 0:
    print("Số ngày bị bệnh không hợp lệ")
    exit()

if temperature < 30 or temperature > 45:
    print("Nhiệt độ không hợp lệ")
    exit()

if cost <= 0:
    print("Chi phí khám không hợp lệ")
    exit()

# 3. Tính toán thông tin
age = current_year - year_of_birth
extra_fee = cost * 0.1
total_cost = cost + extra_fee

# 4. Phân loại tình trạng sức khỏe
if temperature > 38 and days_sick > 3:
    status = "Nguy hiểm"
elif temperature > 38:
    status = "Sốt cao"
elif temperature > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"

# 5. Đánh giá mức độ ưu tiên (nested if)
if status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

# 6. Đánh giá mức chi phí (toán tử 3 ngôi)
cost_level = "Cao" if total_cost > 500000 else "Thấp"

# 7. Hiển thị kết quả
print("\n--- KẾT QUẢ ---")
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {temperature:.1f} °C")
print(f"Số ngày bệnh: {days_sick}")
print(f"\nTình trạng: {status}")
print(f"Mức độ ưu tiên: {priority}")
print(f"\nTổng chi phí: {total_cost:.1f} VND")
print(f"Mức chi phí: {cost_level}")
