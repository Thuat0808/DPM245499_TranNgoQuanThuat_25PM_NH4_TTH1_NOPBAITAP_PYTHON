#Câu 19: Tính giá trị biểu thức S
import math
x = float(input("Nhap x "))
n = int(input("nhap n: "))
s = 0
for i in range(n + 1):
    Exp = 2 * i + 1
    s+= (x ** Exp) / math.factorial(Exp)
    print(f"S({x}, {n}) = {S}")