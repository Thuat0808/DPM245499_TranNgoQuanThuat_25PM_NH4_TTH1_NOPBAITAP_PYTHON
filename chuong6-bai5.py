#Câu 5: Xác định kết quả khi thực thi list
def xu_ly_list_va_tuple():
    A = [10, -5, 20, 0, 15, -10, 10, 0, 25]
    print(f"List A ban đầu: {A}")
    print("-" * 35)

    tong_so_am = 0
    for so in A:
        if so < 0:
            tong_so_am += so
    
    print(f"1. Tổng các số âm trong List A: {tong_so_am}")
   
    A_sau_khi_xoa_0 = [x for x in A if x != 0]
    A = A_sau_khi_xoa_0 # Gán lại List A mới
    
    print(f"2. List A sau khi xóa các phần tử 0: {A}")
   
    so_lan_xuat_hien_10 = A.count(10)
    
    print(f"3. Số lần phần tử 10 xuất hiện trong List A: {so_lan_xuat_hien_10}")
    
    B = tuple(A)
    
    print(f"4. Tuple B được tạo từ List A:")
    print(f"   Giá trị: {B}")
    print(f"   Kiểu dữ liệu: {type(B)}")

xu_ly_list_va_tuple()