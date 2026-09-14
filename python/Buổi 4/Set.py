# 1. Kiểu tập hợp (SET)
# - Sử dụng lưu trữ các phần tử bất biến (immutable)
# - Các phần tử này là UNIQUE (duy nhất)
# - Các phần tử trong tập hợp không có index => Không thể truy cập theo index

# 2. Khai báo SET 
#C1 - Sử dụng phương thức khởi tạo
a = set(["Xuân", "Hạ", "Thu", "Đông", "Đông"])
print(a)

#C2 - Rút gọn
b = {"Tùng", "Cúc", "Trúc", "Mai", "Mai"}
print(b)

# - SET không có index, Sử dụng hàm băm và thư viện randomhash => Các phần tử biến thị khác nhau trng mỗi lần chạy 
c = {}#Tập hợp rỗng
# - Tạo ra tập hợp các số nguyên khi kết hợp với range()
d = set(range(1, 10))
print(d)

# - Kiểu dữ liệu
# [1, 2, 3, 4, 5] list
# (1, 2, 3, 4, 5) Tuple
# {1, 2, 3, 4, 5} Set

# 3. SET Comprehension (Bộ suy diễn tập hợp SET)
# - Tạo nhanh 1 tập hợp bằng biểu thức lặp 
# - Dùng để tạo nhanh một tập hợp
a = 'bshdsjaaa'
b = {i for i in a}
print(b)

# - Kết hợp if để lọc các phần tử trong tập hợp
b = {i for i in a if i not in 'abc'}
print(b)

# - Kết hợp if, else
# iten in abc => "?"
# else => iten
c = {"?" if i in 'abc' else i for i in a}
print(c)

# Suy diễn nâng cao
# tìm mọi hoán vị của 'abc'
a = {
    x + y + z
    for x in 'abc'
    for y in 'abc'
    for z in 'abc'
    if x != y != z != x
}
print(a)

# SET chỉ chứa các phần tử bất biến
#a = {[1, 2, 3]} #error: List có thể thay đổi
a = {(1, 2, 3)} #Tuple: Không thể thay đổi

# 4. Các phép toán trên tập hợp
day1 = {"Khiêm", "Thắng", "Châu", "Khá"}
day2 = {"Khá", "Khiêm", "Hoa", "Ly"}
# day1, day2 ngày 1, ngày 2, sinh viên gác đêm

# - Phép hiệu (Chỉ thuộc a không thuộc b)
print(day1 - day2)

# - Phép hợp (Thuộc a hoặc thuộc b)
print(day1 | day2)
 
# - Phép giao (Thuộc cả a và b)
print(day1 & day2)

# - Phép XOR (Thuộc a hoặc b nhưng không chung)
print(day1 ^ day2)
print((day1 | day2) - (day1 & day2))

# Duyệt tập hợp
# Cách 1: Dùng for
for i in day1:
    print(i)
# Cách 2: Dùng enumerate() có index ảo
for index, item, in enumerate(day1):
    print(f"{index} - {item}")
    
# 6. Các phương thức có sẵn hỗ trợ Set
students = {"Khiêm", "Hoa"}
# Thêm 1 phần tử vào tập hợp Set
students.add("Ly")
students.add("Ly")
print(students)

# Xóa toàn bộ các phần tử trong tập hợp => Tập hợp rỗng
students.clear()
print(students)
numbers = {1, 2, 3}
# Xóa một phần tử theo giá trị trong tập hợp
numbers.remove(2)
print(numbers)

# Phép hiệu trong tập hợp nhưng gọi hàm
numbers1 = {1, 2, 3}
numbers2 = {1, 2}
print(numbers1.difference(numbers2))

#Tính hiệu và cập nhật lại tập hợp
print(numbers1.difference_update(numbers2))
print(numbers1)

# Kiểm tra xem 2 tập hợp không có phần tử nào chung hay không
# A | B == Rỗng => return True
n1 = {1, 2, 3}
n2 = {4, 5, 6}
print(n1.isdisjoint(n2))   #True

# Kiểm  tra xem tập hiện tại có phải là tập con của tập x hay không
# A <= x
n1 = {1}
n2 = {1, 2, 3}
print(n1.issubset(n2))   #True

# Lấy ra một phần tử ngẫu nhiên trong tập hợp 
print(n2.pop())

# 7. FrozenSet
# Tập hợp cố định không thể thay đổi sau khi khởi tạo
a = frozenset(((1, 2), (2, 3)))
print(a)