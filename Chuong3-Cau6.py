#Câu 6: Nhập một số n có tối đa 2 chữ số. Hãy cho biết cách đọc ra dạng chữ.
#(vd: n=35 => Ba mươi lăm, n=5 => năm)
def doc_so(n):
    chu_so = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]

    if n < 0 or n > 99:
        return "Số không hợp lệ (phải từ 0 đến 99)"
    if n < 10:
        return chu_so[n]
    
    hang_chuc = n // 10
    hang_don_vi = n % 10
    
    # Đọc hàng chục
    if hang_chuc == 1:
        doc_chuc = "mười"
    else:
        doc_chuc = chu_so[hang_chuc] + " mươi"
    
    # Đọc hàng đơn vị
    if hang_don_vi == 0:
        doc_don_vi = ""
    elif hang_don_vi == 1:
        doc_don_vi = "mốt" if hang_chuc >= 2 else "một"
    elif hang_don_vi == 4:
        doc_don_vi = "tư" if hang_chuc >= 2 else "bốn"
    elif hang_don_vi == 5:
        doc_don_vi = "lăm" if hang_chuc >= 1 else "năm"
    else:
        doc_don_vi = chu_so[hang_don_vi]
    
    if doc_don_vi:
        return doc_chuc + " " + doc_don_vi
    else:
        return doc_chuc

# Nhập số từ người dùng
n = int(input("Nhập số có tối đa 2 chữ số (0-99): "))
print(doc_so(n))

