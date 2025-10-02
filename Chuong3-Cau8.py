#Câu 8: Nhập vào 2 giá trị a, b và phép toán ‘+’, ‘-’, ‘*’, ‘/’ . Hãy xuất kết quả theo
#đúng phép toán đã nhập.
# Nhập giá trị a, b
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

# Nhập phép toán
phep_toan = input("Nhập phép toán (+, -, *, /): ")

# Thực hiện phép toán
if phep_toan == '+':
    ket_qua = a + b
elif phep_toan == '-':
    ket_qua = a - b
elif phep_toan == '*':
    ket_qua = a * b
elif phep_toan == '/':
    if b != 0:
        ket_qua = a / b
    else:
        print("Lỗi: Không thể chia cho 0!")
        ket_qua = None
else:
    print("Phép toán không hợp lệ!")
    ket_qua = None

# In kết quả nếu có
if ket_qua is not None:
    print(f"Kết quả: {a} {phep_toan} {b} = {ket_qua}")
