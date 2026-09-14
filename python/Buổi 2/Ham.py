#1. Hàm(Fuction)
# Khai báo hàm => Định nghĩa hàm (Cách 1 C++)
# Định nghĩa hàm trực tiếp (Cách 2 C++ hay dùng)
# Cú pháp: def ten_ham(tham_so):
#           statement

def hello(name):
# f - formatted
    print(f"Hello, {name}")
hello("Viet")
# Trong trường hợp không biết số lượng tham số truyền vào là bao nhiêu => Sử dụng *args

def output(*name):
    for i in name:
        print(f"Hello, {i}")
output("Viet Anh")
output("Viet Anh", "Hai Anh")
output("Viet Anh", "Hai Anh", "Minh Anh")
