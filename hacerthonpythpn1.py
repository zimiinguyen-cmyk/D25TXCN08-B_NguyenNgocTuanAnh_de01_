students = [{
    "id": "SV001",
    "ten": "Nguyen Van A",
    "diem_toan": 8.5,
    "diem_ly": 7.0,
    "diem_hoa": 9.0,
    "diem_tb": 8.17,
    "xep_loai": "Gioi"
}]

while True:
    choice = int(input(f'''
+===================================================+
|                 QUẢN LÝ SINH VIÊN                 |
+===================================================+
|   1. Hiển thị danh sách sinh viên                 |
|   2. Thêm mới sinh viên                           |
|   3. Cập nhật sinh viên                           |
|   4. Xóa sinh viên                                |
|   5. Tìm kiếm sinh viên                           |
|   6. Sắp xếp danh sách sinh viên                  |
|   7. Thống kê điểm trung bình                     |
|   8. Liệt kê sinh viên điểm cao nhất/thấp nhất    |
|   9. Phân loại học lực                            |
|   10. Thoát                                       |
+===================================================+   
>>> Mời chọn chức năng << Từ 1 đến 5 >>: '''))
    match choice:

        case "1":
            if len(students) == 0:
                print("Danh sách sinh viên trống!")
            else:
                print(f"{'Mã SV':<10}|{'Tên':<25}|{'Toán':<10}|{'Lý':<10}|{'Hóa':<10}|{'Điểm TB':<10}|{'Xếp loại'}")

                for student in students:
                    print(f"{student['id']:<10}|{student['ten']:<25}|{student['diem_toan']:<10}|{student['diem_ly']:<10}|{student['diem_hoa']:<10}|{student['diem_tb']:<10}|{student['xep_loai']}")

        case "2":
            ma_sv = input("Nhập mã sinh viên: ")
            ton_tai = False

            for student in students:
                if student["id"] == ma_sv:
                    ton_tai = True

            if ton_tai:
                print("Mã sinh viên đã tồn tại!")
            else:
                ten = input("Nhập họ tên: ")
                diem_toan = float(input("Nhập điểm Toán: "))
                diem_ly = float(input("Nhập điểm Lý: "))
                diem_hoa = float(input("Nhập điểm Hóa: "))

                if not (0 <= diem_toan <= 10 and 0 <= diem_ly <= 10 and 0 <= diem_hoa <= 10):
                    print("Điểm phải từ 0 đến 10!")
                else:
                    diem_tb = round((diem_toan + diem_ly + diem_hoa) / 3, 2)

                    if diem_tb < 5:
                        xep_loai = "Yếu"
                    elif diem_tb < 7:
                        xep_loai = "Trung Bình"
                    elif diem_tb < 8:
                        xep_loai = "Khá"
                    else:
                        xep_loai = "Giỏi"

                    students.append({
                        "id": ma_sv,
                        "ten": ten,
                        "diem_toan": diem_toan,
                        "diem_ly": diem_ly,
                        "diem_hoa": diem_hoa,
                        "diem_tb": diem_tb,
                        "xep_loai": xep_loai
                    })

                    print("Thêm sinh viên thành công!")

        case "3":
            ma_sv = input("Nhập mã sinh viên cần cập nhật: ")
            tim_thay = False

            for student in students:
                if student["id"] == ma_sv:
                    tim_thay = True

                    student["diem_toan"] = float(input("Nhập điểm Toán mới: "))
                    student["diem_ly"] = float(input("Nhập điểm Lý mới: "))
                    student["diem_hoa"] = float(input("Nhập điểm Hóa mới: "))

                    student["diem_tb"] = round((student["diem_toan"] + student["diem_ly"] + student["diem_hoa"]) / 3, 2)

                    if student["diem_tb"] < 5:
                        student["xep_loai"] = "Yếu"
                    elif student["diem_tb"] < 7:
                        student["xep_loai"] = "Trung Bình"
                    elif student["diem_tb"] < 8:
                        student["xep_loai"] = "Khá"
                    else:
                        student["xep_loai"] = "Giỏi"

                    print("Cập nhật thành công!")
                    break

            if not tim_thay:
                print("Không tìm thấy sinh viên!")

        case "4":
            ma_sv = input("Nhập mã sinh viên cần xóa: ")
            tim_thay = False

            for student in students:
                if student["id"] == ma_sv:
                    tim_thay = True

                    xac_nhan = input("Bạn có chắc muốn xóa? (Y/N): ")

                    if xac_nhan.upper() == "Y":
                        students.remove(student)
                        print("Xóa thành công!")

                    break

            if not tim_thay:
                print("Không tìm thấy sinh viên!")

        case "5":
            tu_khoa = input("Nhập mã sinh viên hoặc tên cần tìm: ").lower()
            tim_thay = False

            for student in students:
                if tu_khoa in student["id"].lower() or tu_khoa in student["ten"].lower():
                    tim_thay = True

                    print(f'''
Mã SV: {student['id']}
Họ tên: {student['ten']}
Điểm Toán: {student['diem_toan']}
Điểm Lý: {student['diem_ly']}
Điểm Hóa: {student['diem_hoa']}
Điểm TB: {student['diem_tb']}
Xếp loại: {student['xep_loai']}''')

            if not tim_thay:
                print("Không tìm thấy sinh viên!")

        case "6":
            print('''
1. Sắp xếp theo điểm TB giảm dần
2. Sắp xếp theo tên A-Z''')
            lua_chon = input("Lựa chọn: ")
            if lua_chon == "1":
                for i in range(len(students)):
                    for j in range(i + 1, len(students)):
                        if students[i]["diem_tb"] < students[j]["diem_tb"]:
                            students[i], students[j] = students[j], students[i]
                print("Đã sắp xếp theo điểm TB giảm dần")

            elif lua_chon == "2":
                for i in range(len(students)):
                    for j in range(i + 1, len(students)):
                        if students[i]["ten"] > students[j]["ten"]:
                            students[i], students[j] = students[j], students[i]

                print("Đã sắp xếp theo tên A-Z")

            else:
                print("Lựa chọn không hợp lệ!")

        case "7":
            gioi = 0
            kha = 0
            trung_binh = 0
            yeu = 0

            for student in students:
                if student["xep_loai"] == "Giỏi":
                    gioi += 1
                elif student["xep_loai"] == "Khá":
                    kha += 1
                elif student["xep_loai"] == "Trung Bình":
                    trung_binh += 1
                else:
                    yeu += 1

            print(f'''
Giỏi: {gioi}
Khá: {kha}
Trung Bình: {trung_binh}
Yếu: {yeu}''')

        case "8":
            if len(students) == 0:
                print("Danh sách sinh viên trống!")
            else:
                cao_nhat = students[0]
                thap_nhat = students[0]
                
                for student in students:
                    if student["diem_tb"] > cao_nhat["diem_tb"]:
                        cao_nhat = student
                    if student["diem_tb"] < thap_nhat["diem_tb"]:
                        thap_nhat = student

                print(f'''
+=======================================+
|        SINH VIÊN ĐIỂM CAO NHẤT        |
+=======================================+                  
| Mã SV: {cao_nhat['id']}               |
| Họ tên: {cao_nhat['ten']}             |
| Điểm TB: {cao_nhat['diem_tb']}        |
| Xếp loại: {cao_nhat['xep_loai']}      |
+=======================================+''')

                print(f'''
+========================================+
|        SINH VIÊN ĐIỂM THẤP NHẤT        |
+========================================+
| Mã SV: {thap_nhat['id']}               |
| Họ tên: {thap_nhat['ten']}             |
| Điểm TB: {thap_nhat['diem_tb']}        |
| Xếp loại: {thap_nhat['xep_loai']}      |
+========================================+''')

        case "9":
            print("===== PHÂN LOẠI HỌC LỰC =====")
            for student in students:
                print(f"{student['id']} - {student['ten']} - {student['diem_tb']} - {student['xep_loai']}")

        case "10":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")