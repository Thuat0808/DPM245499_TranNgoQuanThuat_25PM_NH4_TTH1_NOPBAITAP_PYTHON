#Câu 10: Xử lý JSON File - Viết phần mềm Quản Lý Sinh Viên
def xoa_va_list_comprehension():
    lst_goc = [10, 5, 20, 5, 30, 5, 40, 1, 15]
    V = 5 
    
    # 1. Xóa tất cả các lần xuất hiện của V=5 (Dùng List Comprehension)
    lst_sau_khi_xoa = [x for x in lst_goc if x != V]
    print(f"List sau khi xóa V={V}: {lst_sau_khi_xoa}")
    # Kết quả: [10, 20, 30, 40, 1, 15]

    # 2. Dùng List Comprehension tạo List mới chỉ chứa các số lẻ (x % 2 != 0)
    list_so_le = [x for x in lst_goc if x % 2 != 0]

    print(f"List các số lẻ (dùng List Comp.): {list_so_le}")
    # Kết quả: [5, 5, 5, 1, 15]
    
# xoa_va_list_comprehension()