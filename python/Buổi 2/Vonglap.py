#1. Vòng lặp for
# Sử dụng vòng lặp để: 
#    Lặp lại code  
#    Duyệt mảng
# Trong Python có 2 loại vòng lặp: for và while

#1.1 Vòng lặp for
# Cú pháp: for item in array

x = [1, 2, 3, 4, 5, 6]
for i in x:
    print(i)
else:
    # Khối lệnh này sẽ được thực hiện khi vòng lặp đã hoàn thành
    # Không thực nếu dùng break
    print("End!")
    
#1.2 Vòng lặp while
# Cú pháp: while điều kiện:
#   Lặp theo điều kiện
#        statement
#      else:
#        statement

a = 1
while a < 6:
    print(a)
    a = a + 1
else:
    print("End!")