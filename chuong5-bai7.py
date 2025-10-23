#Câu 7: Tối ưu chuỗi danh từ
def toi_uu_chuoi_danh_tu(chuoi_input):
    """
    Tối ưu hóa chuỗi danh từ (chuẩn hóa tên riêng) theo các tiêu chí:
    1. Loại bỏ khoảng trắng dư thừa.
    2. Chuyển đổi mỗi từ sang định dạng Title Case (Chữ cái đầu viết hoa, còn lại viết thường).

    Args:
        chuoi_input (str): Chuỗi danh từ cần tối ưu.

    Returns:
        str: Chuỗi danh từ đã được tối ưu hóa.
    """
    danh_sach_tu = chuoi_input.strip().split()
    danh_sach_tu_toi_uu = []
    for tu in danh_sach_tu:
        tu_toi_uu = tu.title()
        danh_sach_tu_toi_uu.append(tu_toi_uu)

    chuoi_output = " ".join(danh_sach_tu_toi_uu)

    return chuoi_output

input_string = " TRần duY   thAnH "
output_string = toi_uu_chuoi_danh_tu(input_string)

print(f"Input:  \"{input_string}\"")
print(f"Output: \"{output_string}\"")

input_2 = "   nGUYEN  vAn    A "
output_2 = toi_uu_chuoi_danh_tu(input_2)

print(f"Input:  \"{input_2}\"")
print(f"Output: \"{output_2}\"")