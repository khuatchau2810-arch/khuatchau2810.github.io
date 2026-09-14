# Nhập thông tin sinh viên
ho_ten = input("Nhập họ tên sinh viên: ")
diem = float(input("Nhập điểm: "))
so_buoi_nghi = int(input("Nhập số buổi nghỉ: "))

# Xếp loại học lực
if diem >= 8.0:
    xep_loai = "Giỏi"
elif diem >= 6.5:
    xep_loai = "Khá"
elif diem >= 5.0:
    xep_loai = "Trung bình"
else:
    xep_loai = "Yếu"

# Kiểm tra điều kiện dự thi
if diem >= 5.0 and so_buoi_nghi <= 3:
    ket_qua = "Đủ điều kiện dự thi"
else:
    ket_qua = "Không đủ điều kiện dự thi"

# Hiển thị kết quả
print("\n===== BÁO CÁO =====")
print("Họ tên sinh viên:", ho_ten)
print("Điểm:", diem)
print("Số buổi nghỉ:", so_buoi_nghi)
print("Xếp loại học lực:", xep_loai)
print("Kết quả kiểm tra điều kiện dự thi:", ket_qua)