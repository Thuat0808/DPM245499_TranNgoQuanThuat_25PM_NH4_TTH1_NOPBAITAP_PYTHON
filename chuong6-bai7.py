#Câu 7: Viết chương trình nhập vào một dãy các số theo thứ tự tăng, nếu nhập sai
#quy cách thì yêu cầu nhập lại. In dãy số sau khi đã nhập xong 
def toi_uu_chuoi_danh_tu(chuoi_input):
    """
    Tối ưu hóa chuỗi danh từ (chuẩn hóa tên riêng) theo yêu cầu.
    
    Args:
        chuoi_input (str): Chuỗi danh từ cần tối ưu.
        
    Returns:
        str: Chuỗi danh từ đã được tối ưu hóa.
    """

    danh_sach_tu = chuoi_input.strip().split()


    danh_sach_tu_toi_uu = [tu.title() for tu in danh_sach_tu]

  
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