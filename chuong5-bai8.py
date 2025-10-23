#Câu 8: Tách lấy tên bài hát
import os
duong_dan_mau = r"d:\\music\muabui.mp3" 



def lay_ten_file_hoan_chinh(duong_dan):
    """
    Hàm 1: Lấy ra tên file hoàn chỉnh (muabui.mp3)
    Sử dụng os.path.basename() để trích xuất tên file cuối cùng từ đường dẫn.
    """
  
    ten_file = os.path.basename(duong_dan)
    return ten_file

def lay_ten_bai_hat_khong_mo_rong(duong_dan):
    """
    Hàm 2: Lấy ra tên file không kèm phần mở rộng (muabui)
    Sử dụng os.path.splitext() sau khi đã có tên file hoàn chỉnh.
    """
    ten_file_hoan_chinh = lay_ten_file_hoan_chinh(duong_dan)
    ten_goc, phan_mo_rong = os.path.splitext(ten_file_hoan_chinh)
    return ten_goc
ten_hoan_chinh = lay_ten_file_hoan_chinh(duong_dan_mau)
print(f"Đường dẫn: {duong_dan_mau}")
print(f"1. Lấy ra tên file hoàn chỉnh (muabui.mp3): {ten_hoan_chinh}")

ten_khong_mo_rong = lay_ten_bai_hat_khong_mo_rong(duong_dan_mau)
print(f"2. Lấy ra tên bài hát (muabui):            {ten_khong_mo_rong}")
print("\n--- Ví dụ với đường dẫn phức tạp hơn ---")
duong_dan_khac = r"/home/user/music/Album 2024/best_song.flac"
print(f"Đường dẫn: {duong_dan_khac}")
print(f"1. Tên file hoàn chỉnh: {lay_ten_file_hoan_chinh(duong_dan_khac)}")
print(f"2. Tên bài hát: {lay_ten_bai_hat_khong_mo_rong(duong_dan_khac)}")