# ============================================================
# ĐỀ TÀI:
# XÂY DỰNG CHƯƠNG TRÌNH QUẢN LÝ NHÂN VIÊN VÀ TÍNH LƯƠNG
# BẰNG PYTHON
# ============================================================

# Danh sách lưu toàn bộ nhân viên
employees = []


# ============================================================
# HÀM 1: THÊM NHÂN VIÊN
# ============================================================
def add_employee():
    print("\n========== THÊM NHÂN VIÊN ==========")

    # Nhập và kiểm tra mã nhân viên
    while True:
        ma = input("Nhập mã nhân viên: ").strip()

        if ma == "":
            print("Mã nhân viên không được để trống!")
            continue

        # Kiểm tra mã bị trùng
        for nv in employees:
            if nv["id"].lower() == ma.lower():
                print("Mã nhân viên đã tồn tại!")
                return

        break

    # Nhập họ tên
    while True:
        ten = input("Nhập họ tên: ").strip()

        if ten == "":
            print("Họ tên không được để trống!")
        else:
            break

    # Nhập ngày sinh
    birth = input("Nhập ngày sinh: ").strip()

    # Nhập giới tính
    gender = input("Nhập giới tính: ").strip()

    # Nhập chức vụ
    position = input("Nhập chức vụ: ").strip()

    # Nhập lương cơ bản
    while True:
        try:
            salary = float(input("Nhập lương cơ bản: "))

            if salary < 0:
                print("Lương không được nhỏ hơn 0!")
            else:
                break

        except ValueError:
            print("Lương phải là số! Vui lòng nhập lại.")

    # Nhập hệ số lương
    while True:
        try:
            coefficient = float(input("Nhập hệ số lương: "))

            if coefficient < 0:
                print("Hệ số lương không được nhỏ hơn 0!")
            else:
                break

        except ValueError:
            print("Hệ số lương phải là số!")

    # Nhập số ngày công
    while True:
        try:
            days = int(input("Nhập số ngày công: "))

            if days < 0:
                print("Số ngày công không được nhỏ hơn 0!")
            else:
                break

        except ValueError:
            print("Số ngày công phải là số nguyên!")

    # Nhập phụ cấp
    while True:
        try:
            allowance = float(input("Nhập phụ cấp: "))

            if allowance < 0:
                print("Phụ cấp không được nhỏ hơn 0!")
            else:
                break

        except ValueError:
            print("Phụ cấp phải là số!")

    # Nhập khấu trừ
    while True:
        try:
            deduction = float(input("Nhập khấu trừ: "))

            if deduction < 0:
                print("Khấu trừ không được nhỏ hơn 0!")
            else:
                break

        except ValueError:
            print("Khấu trừ phải là số!")

    # Tạo Dictionary lưu thông tin nhân viên
    employee = {
        "id": ma,
        "name": ten,
        "birth": birth,
        "gender": gender,
        "position": position,
        "salary": salary,
        "coefficient": coefficient,
        "days": days,
        "allowance": allowance,
        "deduction": deduction
    }

    # Thêm Dictionary vào List
    employees.append(employee)

    print("Thêm nhân viên thành công!")


# ============================================================
# HÀM 2: HIỂN THỊ DANH SÁCH NHÂN VIÊN
# ============================================================
def show_employees():
    print("\n========== DANH SÁCH NHÂN VIÊN ==========")

    if not employees:
        print("Danh sách nhân viên đang trống!")
        return

    for i, nv in enumerate(employees, 1):
        print(f"\n--- Nhân viên {i} ---")
        print("Mã nhân viên :", nv["id"])
        print("Họ tên       :", nv["name"])
        print("Ngày sinh    :", nv["birth"])
        print("Giới tính    :", nv["gender"])
        print("Chức vụ      :", nv["position"])
        print("Lương cơ bản :", f"{nv['salary']:,.0f} VNĐ")
        print("Hệ số lương  :", nv["coefficient"])
        print("Ngày công    :", nv["days"])
        print("Phụ cấp      :", f"{nv['allowance']:,.0f} VNĐ")
        print("Khấu trừ     :", f"{nv['deduction']:,.0f} VNĐ")

        luong = calculate_salary_value(nv)
        print("Lương thực nhận:", f"{luong:,.0f} VNĐ")

        print("------------------------------------------")


# ============================================================
# HÀM HỖ TRỢ TÍNH LƯƠNG
# ============================================================
def calculate_salary_value(nv):
    """
    Công thức:
    Lương = Lương cơ bản × Hệ số lương

    Lương thực nhận =
    Lương + Phụ cấp - Khấu trừ
    """

    luong = nv["salary"] * nv["coefficient"]

    luong_thuc_nhan = (
        luong
        + nv["allowance"]
        - nv["deduction"]
    )

    return luong_thuc_nhan


# ============================================================
# HÀM 3: CẬP NHẬT NHÂN VIÊN
# ============================================================
def update_employee():
    print("\n========== CẬP NHẬT NHÂN VIÊN ==========")

    ma = input("Nhập mã nhân viên cần cập nhật: ").strip()

    for nv in employees:
        if nv["id"].lower() == ma.lower():

            print("\nThông tin hiện tại:")
            print("Họ tên:", nv["name"])
            print("Chức vụ:", nv["position"])

            ten = input("Nhập họ tên mới: ").strip()
            birth = input("Nhập ngày sinh mới: ").strip()
            gender = input("Nhập giới tính mới: ").strip()
            position = input("Nhập chức vụ mới: ").strip()

            while True:
                try:
                    salary = float(
                        input("Nhập lương cơ bản mới: ")
                    )

                    if salary < 0:
                        print("Lương không được nhỏ hơn 0!")
                    else:
                        break

                except ValueError:
                    print("Lương phải là số!")

            while True:
                try:
                    coefficient = float(
                        input("Nhập hệ số lương mới: ")
                    )

                    if coefficient < 0:
                        print("Hệ số không được nhỏ hơn 0!")
                    else:
                        break

                except ValueError:
                    print("Hệ số phải là số!")

            while True:
                try:
                    days = int(
                        input("Nhập số ngày công mới: ")
                    )

                    if days < 0:
                        print("Ngày công không được nhỏ hơn 0!")
                    else:
                        break

                except ValueError:
                    print("Ngày công phải là số nguyên!")

            while True:
                try:
                    allowance = float(
                        input("Nhập phụ cấp mới: ")
                    )

                    if allowance < 0:
                        print("Phụ cấp không được nhỏ hơn 0!")
                    else:
                        break

                except ValueError:
                    print("Phụ cấp phải là số!")

            while True:
                try:
                    deduction = float(
                        input("Nhập khấu trừ mới: ")
                    )

                    if deduction < 0:
                        print("Khấu trừ không được nhỏ hơn 0!")
                    else:
                        break

                except ValueError:
                    print("Khấu trừ phải là số!")

            # Cập nhật Dictionary
            nv["name"] = ten
            nv["birth"] = birth
            nv["gender"] = gender
            nv["position"] = position
            nv["salary"] = salary
            nv["coefficient"] = coefficient
            nv["days"] = days
            nv["allowance"] = allowance
            nv["deduction"] = deduction

            print("Cập nhật nhân viên thành công!")
            return

    print("Không tìm thấy nhân viên!")


# ============================================================
# HÀM 4: XÓA NHÂN VIÊN
# ============================================================
def delete_employee():
    print("\n========== XÓA NHÂN VIÊN ==========")

    ma = input("Nhập mã nhân viên cần xóa: ").strip()

    for nv in employees:
        if nv["id"].lower() == ma.lower():

            print("Nhân viên:", nv["name"])

            confirm = input(
                "Bạn có chắc muốn xóa? (y/n): "
            ).lower()

            if confirm == "y":
                employees.remove(nv)
                print("Xóa nhân viên thành công!")
            else:
                print("Đã hủy thao tác xóa.")

            return

    print("Không tìm thấy nhân viên!")


# ============================================================
# HÀM 5: TÌM KIẾM NHÂN VIÊN
# ============================================================
def search_employee():
    print("\n========== TÌM KIẾM NHÂN VIÊN ==========")

    keyword = input(
        "Nhập mã hoặc tên nhân viên cần tìm: "
    ).strip().lower()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    found = False

    for nv in employees:

        if (
            keyword in nv["id"].lower()
            or keyword in nv["name"].lower()
        ):

            print("\nNhân viên tìm thấy:")
            print("Mã nhân viên :", nv["id"])
            print("Họ tên       :", nv["name"])
            print("Ngày sinh    :", nv["birth"])
            print("Giới tính    :", nv["gender"])
            print("Chức vụ      :", nv["position"])
            print(
                "Lương cơ bản :",
                f"{nv['salary']:,.0f} VNĐ"
            )
            print("Hệ số lương  :", nv["coefficient"])
            print("Ngày công    :", nv["days"])
            print(
                "Phụ cấp      :",
                f"{nv['allowance']:,.0f} VNĐ"
            )
            print(
                "Khấu trừ     :",
                f"{nv['deduction']:,.0f} VNĐ"
            )

            found = True

    if not found:
        print("Không tìm thấy nhân viên!")


# ============================================================
# HÀM 6: SẮP XẾP NHÂN VIÊN
# ============================================================
def sort_employees():
    print("\n========== SẮP XẾP NHÂN VIÊN ==========")

    if not employees:
        print("Danh sách nhân viên đang trống!")
        return

    print("1. Sắp xếp theo tên A-Z")
    print("2. Sắp xếp theo lương giảm dần")
    print("3. Sắp xếp theo lương tăng dần")

    choice = input("Lựa chọn: ").strip()

    if choice == "1":

        employees.sort(
            key=lambda nv: nv["name"].lower()
        )

        print("Đã sắp xếp theo tên A-Z!")

    elif choice == "2":

        employees.sort(
            key=lambda nv: calculate_salary_value(nv),
            reverse=True
        )

        print("Đã sắp xếp theo lương giảm dần!")

    elif choice == "3":

        employees.sort(
            key=lambda nv: calculate_salary_value(nv)
        )

        print("Đã sắp xếp theo lương tăng dần!")

    else:
        print("Lựa chọn không hợp lệ!")


# ============================================================
# HÀM 7: THỐNG KÊ
# ============================================================
def statistics():
    print("\n========== THỐNG KÊ ==========")

    if not employees:
        print("Không có dữ liệu để thống kê!")
        return

    so_nhan_vien = len(employees)

    tong_luong = 0

    for nv in employees:
        tong_luong += calculate_salary_value(nv)

    luong_trung_binh = tong_luong / so_nhan_vien

    print(
        "Tổng số nhân viên:",
        so_nhan_vien
    )

    print(
        "Tổng quỹ lương:",
        f"{tong_luong:,.0f} VNĐ"
    )

    print(
        "Lương trung bình:",
        f"{luong_trung_binh:,.0f} VNĐ"
    )


# ============================================================
# HÀM 8: TÍNH LƯƠNG
# ============================================================
def calculate_salary():
    print("\n========== TÍNH LƯƠNG ==========")

    ma = input(
        "Nhập mã nhân viên cần tính lương: "
    ).strip()

    for nv in employees:

        if nv["id"].lower() == ma.lower():

            luong_co_ban = nv["salary"]
            he_so = nv["coefficient"]
            phu_cap = nv["allowance"]
            khau_tru = nv["deduction"]

            luong = luong_co_ban * he_so

            luong_thuc_nhan = (
                luong
                + phu_cap
                - khau_tru
            )

            print("\n========== KẾT QUẢ TÍNH LƯƠNG ==========")
            print("Nhân viên:", nv["name"])
            print(
                "Lương cơ bản:",
                f"{luong_co_ban:,.0f} VNĐ"
            )
            print("Hệ số lương:", he_so)
            print(
                "Lương theo hệ số:",
                f"{luong:,.0f} VNĐ"
            )
            print(
                "Phụ cấp:",
                f"{phu_cap:,.0f} VNĐ"
            )
            print(
                "Khấu trừ:",
                f"{khau_tru:,.0f} VNĐ"
            )
            print(
                "Lương thực nhận:",
                f"{luong_thuc_nhan:,.0f} VNĐ"
            )

            return

    print("Không tìm thấy nhân viên!")


# ============================================================
# HÀM 9: LƯU DỮ LIỆU VÀO FILE
# ============================================================
def save_file():
    try:
        with open(
            "data.txt",
            "w",
            encoding="utf-8"
        ) as file:

            for nv in employees:

                data = [
                    nv["id"],
                    nv["name"],
                    nv["birth"],
                    nv["gender"],
                    nv["position"],
                    str(nv["salary"]),
                    str(nv["coefficient"]),
                    str(nv["days"]),
                    str(nv["allowance"]),
                    str(nv["deduction"])
                ]

                file.write(
                    "|".join(data) + "\n"
                )

        print("Lưu dữ liệu thành công!")

    except Exception as e:
        print("Có lỗi khi lưu file:", e)


# ============================================================
# HÀM 10: ĐỌC DỮ LIỆU TỪ FILE
# ============================================================
def load_file():
    try:
        with open(
            "data.txt",
            "r",
            encoding="utf-8"
        ) as file:

            employees.clear()

            for line in file:

                data = line.strip().split("|")

                if len(data) != 10:
                    continue

                nv = {
                    "id": data[0],
                    "name": data[1],
                    "birth": data[2],
                    "gender": data[3],
                    "position": data[4],
                    "salary": float(data[5]),
                    "coefficient": float(data[6]),
                    "days": int(data[7]),
                    "allowance": float(data[8]),
                    "deduction": float(data[9])
                }

                employees.append(nv)

        print("Đọc dữ liệu thành công!")

    except FileNotFoundError:
        print("Không tìm thấy file dữ liệu!")

    except ValueError:
        print("Dữ liệu trong file không hợp lệ!")

    except Exception as e:
        print("Có lỗi khi đọc file:", e)


# ============================================================
# HÀM HIỂN THỊ MENU
# ============================================================
def show_menu():
    print("\n")
    print("=" * 55)
    print("       QUẢN LÝ NHÂN VIÊN VÀ TÍNH LƯƠNG")
    print("=" * 55)
    print("1. Thêm nhân viên")
    print("2. Hiển thị danh sách")
    print("3. Cập nhật nhân viên")
    print("4. Xóa nhân viên")
    print("5. Tìm kiếm nhân viên")
    print("6. Sắp xếp nhân viên")
    print("7. Thống kê")
    print("8. Tính lương")
    print("9. Lưu dữ liệu")
    print("10. Đọc dữ liệu")
    print("0. Thoát")
    print("=" * 55)


# ============================================================
# HÀM 11: MAIN
# ============================================================
def main():

    # Đọc dữ liệu khi khởi động
    load_file()

    while True:

        show_menu()

        try:
            choice = int(
                input("Lựa chọn: ")
            )

        except ValueError:
            print(
                "Lựa chọn phải là số! "
                "Vui lòng nhập lại."
            )
            continue

        if choice == 1:
            add_employee()

        elif choice == 2:
            show_employees()

        elif choice == 3:
            update_employee()

        elif choice == 4:
            delete_employee()

        elif choice == 5:
            search_employee()

        elif choice == 6:
            sort_employees()

        elif choice == 7:
            statistics()

        elif choice == 8:
            calculate_salary()

        elif choice == 9:
            save_file()

        elif choice == 10:
            load_file()

        elif choice == 0:
            print("Đã thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


# ============================================================
# CHẠY CHƯƠNG TRÌNH
# ============================================================
if __name__ == "__main__":
    main()