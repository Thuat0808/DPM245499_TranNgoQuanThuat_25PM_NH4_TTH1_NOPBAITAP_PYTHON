#Câu 6: Nhập vào 1 list có N số ngẫu nhiên KHÔNG TRÙNG NHAU
def xu_ly_list_va_tuple_cau_13():
    A = [10, -5, 20, 0, 15, -10, 10, 0, 25]
    print(f"List A ban đầu: {A}")
    print("-" * 45)

    tong_so_duong = 0
   
    
    for so in A:
        if so > 0:
            tong_so_duong += so
    
    print(f"1. Tổng các số dương trong List A: {tong_so_duong}")
    
    A_sau_khi_xoa_10 = [x for x in A if x != 10]
    A = A_sau_khi_xoa_10 # Gán lại List A mới
    
    print(f"2. List A sau khi xóa các phần tử 10: {A}")
 
    so_lan_xuat_hien_0 = A.count(0)
    
    print(f"3. Số lần phần tử 0 xuất hiện trong List A: {so_lan_xuat_hien_0}")
    
    B = tuple(A)
    
    print(f"4. Tuple B được tạo từ List A:")
    print(f"   Giá trị: {B}")
    print(f"   Kiểu dữ liệu: {type(B)}")
xu_ly_list_va_tuple_cau_13()