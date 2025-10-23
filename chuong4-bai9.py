#Câu 9: Viết chương trình tính căn bậc 2 lồng nhau
import math
n = int(input("Nhap n: "))
s = 0
for i in range(n):
    s = math.sqrt(2 + s)
print(f"S({n}) = {s}")