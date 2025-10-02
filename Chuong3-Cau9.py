#Câu 9: Nhập vào 1 tháng, xuất ra tháng đó thuộc quý mấy trong năm.
# Nhập tháng
thang = int(input("Nhập vào tháng (1-12): "))

# Xác định quý
if thang >= 1 and thang <= 3:
    quy = 1
elif thang >= 4 and thang <= 6:
    quy = 2
elif thang >= 7 and thang <= 9:
    quy = 3
elif thang >= 10 and thang <= 12:
    quy = 4
else:
    quy = None

# In kết quả
if quy is not None:
    print(f"Tháng {thang} thuộc quý {quy} trong năm.")
else:
    print("Tháng không hợp lệ. Vui lòng nhập tháng từ 1 đến 12.")
