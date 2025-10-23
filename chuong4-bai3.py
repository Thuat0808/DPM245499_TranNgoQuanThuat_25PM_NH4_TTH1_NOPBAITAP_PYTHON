#Câu 3: Viết Hàm tính BMI
def tinh_bmi(can_nang, chieu_cao):
    bmi = can_nang / (chieu_cao ** 2)
    if bmi < 18.5:
        phan_loai = "Gầy"
        nguy_co = "Thấp"
    elif 18.5 <= bmi < 25:
        phan_loai = "Bình thường"
        nguy_co = "Trung bình"
    elif 25 <= bmi < 30:
        phan_loai = "Hơi béo"
        nguy_co = "Cao"
    elif 30 <= bmi < 35:
        phan_loai = "Béo phì cấp độ 1"
        nguy_co = "Cao"
    elif 35 <= bmi < 40:
        phan_loai = "Béo phì cấp độ 2"
        nguy_co = "Rất cao"
    else:
        phan_loai = "Béo phì cấp độ 3"
        nguy_co = "Nguy hiểm"

    return bmi, phan_loai, nguy_co
can_nang = float(input("Nhập cân nặng (kg): "))
chieu_cao = float(input("Nhập chiều cao (m): "))
bmi, phan_loai, nguy_co = tinh_bmi(can_nang, chieu_cao)
print(f"\nChỉ số BMI của bạn là: {bmi:.2f}")
print(f"Phân loại cơ thể: {phan_loai}")
print(f"Nguy cơ phát triển bệnh: {nguy_co}")
