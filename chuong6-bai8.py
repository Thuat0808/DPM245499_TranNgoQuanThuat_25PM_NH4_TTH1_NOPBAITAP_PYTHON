#Câu 8: Viết chương trình nhập vào một dãy n số thực M[0], M[1],..., M[n-1], sắp xếp
#dãy số theo thứ tự giảm dần. Xuất ra dãy số sau khi sắp xếp.
import os


duong_dan_mau = r"d:\\music\muabui.mp3" 


def lay_ten_file_hoan_chinh(duong_dan):
    """
    Hàm 1: Lấy ra tên file hoàn chỉnh (muabui.mp3).
    Sử dụng os.path.basename() để trích xuất phần cuối cùng của đường dẫn.
    """

    ten_file = os.path.basename(duong_dan)
    return ten_file

def lay_ten_bai_hat_khong_mo_rong(duong_dan):
    """
    Hàm 2: Lấy ra tên file không kèm phần mở rộng (muabui).
    Sử dụng os.path.splitext() sau khi đã có tên file hoàn chỉnh.
    """
   
    ten_file_hoan_chinh = lay_ten_file_hoan_chinh(duong_dan)
    

    ten_goc, _ = os.path.splitext(ten_file_hoan_chinh)
    
    return ten_goc



print(f"Đường dẫn đầu vào: {duong_dan_mau}\n")


ten_hoan_chinh = lay_ten_file_hoan_chinh(duong_dan_mau)
print(f"1. Tên file hoàn chỉnh: {ten_hoan_chinh}")


ten_khong_mo_rong = lay_ten_bai_hat_khong_mo_rong(duong_dan_mau)
print(f"2. Tên bài hát (không mở rộng): {ten_khong_mo_rong}")
