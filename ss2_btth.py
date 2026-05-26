patient_name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
examination_fee = float(input("Nhập chi phí khám (VND): "))

current_year = 2026

if patient_name == "":
    print("Lỗi: Tên bệnh nhân không được để trống!")
elif birth_year < 1900 or birth_year > current_year:
    print("Lỗi: Năm sinh không hợp lệ (phải từ 1900 đến 2026)!")
elif sick_days < 0:
    print("Lỗi: Số ngày bị bệnh phải lớn hơn hoặc bằng 0!")
elif body_temperature < 30.0 or body_temperature > 45.0:
    print("Lỗi: Nhiệt độ cơ thể không hợp lệ (phải từ 30 đến 45 độ C)!")
elif examination_fee <= 0:
    print("Lỗi: Chi phí khám phải lớn hơn 0!")
else:
    age = current_year - birth_year
    surcharge = examination_fee * 0.1
    total_fee = examination_fee + surcharge

    if body_temperature > 38.0 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif body_temperature > 38.0:
        health_status = "Sốt cao"
    elif body_temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    if health_status == "Nguy hiểm":
        if age > 60:
            priority_level = "Cấp cứu"
        else:
            priority_level = "Ưu tiên cao"
    else:
        priority_level = "Bình thường"

    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print(f"Tên: {patient_name}")
    print(f"Tuổi: {age}")
    print(f"Nhiệt độ: {body_temperature} °C")
    print(f"Số ngày bệnh: {sick_days}")
    print("")
    print(f"Tình trạng: {health_status}")
    print(f"Mức độ ưu tiên: {priority_level}")
    print("")
    print(f"Tổng chi phí: {total_fee} VND")
    print(f"Mức chi phí: {fee_level}")