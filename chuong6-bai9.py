#Câu 9: Xử lý mảng
def tinh_tong_duyet_dictionary():
   
    san_pham = {
        "Laptop": 15000000,
        "Điện thoại": 8000000,
        "Máy tính bảng": 5500000,
        "Tai nghe": 1500000
    }
    
    print(f"Dictionary sản phẩm: {san_pham}")
    print("-" * 45)
    
   
    tong_gia_tri = sum(san_pham.values())
    
   
    print(f"1. Tổng giá trị của tất cả sản phẩm: {tong_gia_tri:,} VND")

   
    print("\n2. Duyệt qua từng cặp Sản phẩm và Giá:")
    
    for ten_sp, gia_sp in san_pham.items():
        print(f"  - Sản phẩm: {ten_sp:<20} | Giá: {gia_sp:,} VND")


tinh_tong_duyet_dictionary()