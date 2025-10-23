#Câu 5: Xử lý chuỗi với các hàm cơ bản
def xu_ly_chuoi_co_ban():
    chuoi = input("Vui lòng nhập vào một chuỗi: ")
    count_hoa = 0
    count_thuong = 0
    count_so = 0
    count_dac_biet = 0  
    count_khoang_trang = 0
    count_nguyen_am = 0
    count_phu_am = 0
    nguyen_am = "aAeEiIoOuU"
    for ky_tu in chuoi:
        if ky_tu.isupper():
            count_hoa += 1
            if ky_tu in nguyen_am:
                count_nguyen_am += 1
            elif ky_tu.isalpha():
                count_phu_am += 1
        elif ky_tu.islower():
            count_thuong += 1
            if ky_tu in nguyen_am:
                count_nguyen_am += 1
            elif ky_tu.isalpha():
                count_phu_am += 1
        elif ky_tu.isdigit():
            count_so += 1
        elif ky_tu.isspace():
            count_khoang_trang += 1
        else:
            count_dac_biet += 1
    print("\n--- KẾT QUẢ PHÂN TÍCH CHUỖI ---")
    print(f"Chuỗi đã nhập: '{chuoi}'")
    print(f"Tổng số ký tự: {len(chuoi)}\n")
    print(f"1. Số chữ IN HOA (Uppercase):    {count_hoa}")
    print(f"2. Số chữ in thường (Lowercase): {count_thuong}")
    print(f"3. Số chữ là chữ số (Digit):     {count_so}")
    print(f"4. Số khoảng trắng (Whitespace):  {count_khoang_trang}")
    print(f"5. Số ký tự đặc biệt (Special):  {count_dac_biet} ")
    print("-" * 35)
    print(f"6. Số chữ là Nguyên Âm (Vowel):  {count_nguyen_am}")
    print(f"7. Số chữ là Phụ Âm (Consonant): {count_phu_am}")
    print("-" * 35)

xu_ly_chuoi_co_ban()