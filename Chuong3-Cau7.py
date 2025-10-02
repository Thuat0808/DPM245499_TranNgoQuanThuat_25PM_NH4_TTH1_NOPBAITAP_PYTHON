#Câu 7: Nhập vào một ngày (ngày, tháng, năm). Tìm ngày kế sau ngày
#vừa nhập (ngày/tháng/năm).
def la_nam_nhuan(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def so_ngay_trong_thang(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if la_nam_nhuan(year) else 28
    else:
        return 0  # tháng không hợp lệ

# Nhập ngày tháng năm
ngay = int(input("Nhập ngày: "))
thang = int(input("Nhập tháng: "))
nam = int(input("Nhập năm: "))

# Kiểm tra tính hợp lệ của ngày nhập
if thang < 1 or thang > 12:
    print("Tháng không hợp lệ!")
elif ngay < 1 or ngay > so_ngay_trong_thang(thang, nam):
    print("Ngày không hợp lệ!")
else:
    # Tính ngày kế tiếp
    ngay += 1
    if ngay > so_ngay_trong_thang(thang, nam):
        ngay = 1
        thang += 1
        if thang > 12:
            thang = 1
            nam += 1
    
    print(f"Ngày kế tiếp là: {ngay}/{thang}/{nam}")
