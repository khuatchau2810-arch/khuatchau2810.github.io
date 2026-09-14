#1. Kiểu dữ liệu tuần tự
#Là các kiểu dữ liệu bên trong nó chứa các dữ liệu con, có thể truy cập 1 phần tử trong 2 cách
#  Cách 1: Truy cập trực tiếp theo index
#  Cách 2: Duyệt từ đầu mảng đến phần tử cần truy cập
# Một số kiểu tuần tự phổ biến trong Python: String, list, tuple, range

# 2. Kiểu String
# Một chuỗi được coi là một tuple bên trong chứa các phần tử có độ dài là 1
# Chuỗi là bất biến không thể thay đổi, bản chất String thay đổi => tạo ra một chuỗi mới


name = "CNTT 19-10"
year = "2026-2027"

# Nối chuỗi
result = name + " " + year
print(result)

# Nhân bản
instances = "AB"
print(instances * 3)

# Lấy ra độ dài của chuỗi
print(len(instances))

# Kiểm tra xem A có tồn tại trong B hay không
print("abc" in "abcdefgh")
print("abc" in "ABCDE")
print("abc" not in "ABCDE")

# Python hỗ trợ đánh chỉ mục theo cả âm và dương 
name = "DHDAINAM"

# Chiều dương: tría sang phải index bắt đầu từ 0
# Chiều âm: phải sang trái index bắt đầu từ -1
print(name[0])
print(name[-8])

# Các chuỗi
# Cú pháp: 
# A[start_index:end_index]
# A[start_index:end_index:step]
# A[0:3] - A[0; 3]
numbers = "0123456789"
print(numbers[0:3])          #012
print(numbers[0:3:2])        #02
print(numbers[:4])           #0123
print(numbers[4:])          #456789
print(numbers[len(numbers)::-1])         #9876543210

# Định dạng chuỗi %
# %s - String; %d - lnt; %f - Float
msg = "Chao %s bay gio la %d gio" % ("daitv", 11)
print(msg)

# Căn lề trong Python
# Căn giữa ^
# Căn trái <
# Căn phải >

# Cú pháp: "{:Ky_tu can_le so_luong_ky_tu}"
# Ký tự mặc định là khoảng trắng
print('{:^10}'.format("aaaa"))

# Một số hàm có sẵn
a = '€'
# Các ký tự sẽ có mã unicode riêng theo bảng mã ASCII
# Lấy ra mã unicode của ký tự ord()
print(ord(a))        #8364

# Chuyển từ mã unicode thành ký tự
print(chr(8364))