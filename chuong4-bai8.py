#Câu 8: Viết chương trình tính logax
import math 
a = float(input("Nhap co so a:"))
x = float(input("Nhap gia tri x: "))

if a > 0 and a != 1 and x > 0:
    logax = math.log(x) / math.log(a)
    print(f"log{a}({x}) = {logax}")
else: 
        print("Gia tri khong hop le! Yeu cau: a > 0, a = 1, x > 0.")