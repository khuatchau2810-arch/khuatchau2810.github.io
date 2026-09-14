age = 20
score = 8.5
name = "An"                                      
passed = True

print(type(age))
print(type(score))
print(type(name))
print(type(passed))
 
name = input("Nhập họ tên:")
print(f"Xin chào, {name}!")

score = float(input("Nhập điểm: "))

if score >= 8.5:
    rank = "Giỏi"
elif score >= 7:
    rank = "Khá"
elif score >= 5:
    rank = "Trung bình"
else:
    rank = "Yếu"
    

x = range(6)
y = range(2,8)
z = range(1,7,2)
print("In range(6)")
for a in x:
    print(a)
print("In range(2,8)")
for b in y:
    print(b)
print("In range(1,7,2)")
for c in z:
    print(c)
    
    
choice = ""
while choice != "0":
    choice = input(
        "Chọn chức năng: "
    )
