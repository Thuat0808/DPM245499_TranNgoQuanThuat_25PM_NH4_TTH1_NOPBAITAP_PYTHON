#Câu 11: Xử lý Excel File - Viết phần mềm Quản Lý Nhân Viên
def xu_ly_list_va_tuple_cau_12():
    A = [10, -5, 20, 0, 15, -10, 10, 0, 25]
    
    # 1. Tính tổng các số âm (Dùng List Comp. và sum)
    tong_so_am = sum(so for so in A if so < 0)
    print(f"Tổng các số âm: {tong_so_am}") # -5 + (-10) = -15
    
    # 2. Xóa tất cả các phần tử có giá trị bằng 0
    A = [x for x in A if x != 0] 
    print(f"List A sau khi xóa 0: {A}") # [10, -5, 20, 15, -10, 10, 25]

    # 3. Đếm số lần phần tử 10 xuất hiện
    so_lan_xuat_hien_10 = A.count(10)
    print(f"Số lần phần tử 10 xuất hiện: {so_lan_xuat_hien_10}") # 2
    
    # 4. Chuyển List A thành Tuple B
    B = tuple(A)
    print(f"Tuple B: {B}") # (10, -5, 20, 15, -10, 10, 25)

# xu_ly_list_va_tuple_cau_12()