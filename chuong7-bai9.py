#Câu 9: Xử lý Text File - Viết phần mềm Quản Lý sản phẩm
import math

# Hàm kiểm tra số nguyên tố
def is_prime(n):
    """Kiểm tra xem một số n có phải là số nguyên tố hay không."""
    if n < 2:
        return False
    # Chỉ cần kiểm tra từ 2 đến căn bậc hai của n
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def xu_ly_list_va_tuple_cau_9():
    A = [10, 5, 20, 0, 15, -10, 5, 20, 25, 7, 3, 5]
    print(f"List A ban đầu: {A}")
    print("-" * 45)

   
    tong_so_nguyen_to = 0
    
    tong_so_nguyen_to = sum(so for so in A if is_prime(so))
    
    print(f"1. Tổng các số nguyên tố trong List A: {tong_so_nguyen_to}")
 
    A = [x for x in A if x != 10]
    
    print(f"2. List A sau khi xóa các phần tử 10: {A}")
    
    so_lan_xuat_hien_5 = A.count(5)
    
    print(f"3. Số lần phần tử 5 xuất hiện trong List A: {so_lan_xuat_hien_5}")
  
    B = tuple(A)
    
    print(f"4. Tuple B được tạo từ List A:")
    print(f"   Giá trị: {B}")
    print(f"   Kiểu dữ liệu: {type(B)}")
   
    

xu_ly_list_va_tuple_cau_9()