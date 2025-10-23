#Câu 10: Xử lý Ma Trận
def xoa_va_list_comprehension():
    lst_goc = [10, 5, 20, 5, 30, 5, 40, 1, 15]
    V = 5 
    
    print(f"List ban đầu: {lst_goc}")
    print("-" * 45)


    lst_sau_khi_xoa = [x for x in lst_goc if x != V]
    
    print(f"1. List sau khi xóa tất cả V={V} (dùng List Comp.): {lst_sau_khi_xoa}")
    
 
    list_so_le = [x for x in lst_goc if x % 2 != 0]

    print(f"2. List các số lẻ (dùng List Comp.): {list_so_le}")

xoa_va_list_comprehension()