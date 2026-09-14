# Hàm nhập họ tên
def nhap_ho_ten():
    while True:
        ho_ten = input("Nhập họ tên: ").strip()
        if ho_ten == "":
            print("Lỗi: Họ tên không được để trống!")
        else:
            return ho_ten


# Hàm nhập điểm
def nhap_diem():
    while True:
        try:
            diem = float(input("Nhập điểm (0 - 10): "))
            if 0 <= diem <= 10:
                return diem
            else:
                print("Lỗi: Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Vui lòng nhập số!")


# Hàm nhập số buổi nghỉ
def nhap_so_buoi_nghi():
    while True:
        try:
            so_buoi = int(input("Nhập số buổi nghỉ: "))
            if so_buoi >= 0:
                return so_buoi
            else:
                print("Lỗi: Số buổi nghỉ phải >= 0!")
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên!")


# Hàm xếp loại học lực
def xep_loai(diem):
    if diem >= 8:
        return "Giỏi"
    elif diem >= 6.5:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"


# Chương trình chính
ho_ten = nhap_ho_ten()
diem = nhap_diem()
so_buoi_nghi = nhap_so_buoi_nghi()

# Kiểm tra điều kiện dự thi
if so_buoi_nghi <= 3:
    du_thi = "Đủ điều kiện dự thi"
else:
    du_thi = "Không đủ điều kiện dự thi"

# Hiển thị báo cáo
print("\n========== BÁO CÁO SINH VIÊN ==========")
print("Họ tên:", ho_ten)
print("Điểm:", diem)
print("Số buổi nghỉ:", so_buoi_nghi)
print("Học lực:", xep_loai(diem))
print("Kết quả:", du_thi)