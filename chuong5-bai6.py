#Câu 6: Trích lọc số âm trong chuỗi
import re
def NegativeNumberInStrings(input_string):
    """
    Trích xuất và trả về danh sách các số nguyên âm có trong chuỗi đầu vào.

    Args:
        input_string (str): Chuỗi bất kỳ chứa các ký tự, số, và số nguyên âm.

    Returns:
        list: Danh sách chứa các số nguyên âm (dưới dạng integer) được tìm thấy.
    """
    pattern = r'-\d+'
    chuoi_so_am = re.findall(pattern, input_string)

    ket_qua = []
    for so_am_str in chuoi_so_am:
        try:
           
            ket_qua.append(int(so_am_str))
        except ValueError:
            
            pass 

    return ket_qua
chuoi_mau = "abc-5xyz-12k9l--p"

so_nguyen_am_tim_thay = NegativeNumberInStrings(chuoi_mau)

print(f"Chuỗi đầu vào: \"{chuoi_mau}\"")
print(f"Các số nguyên âm được trích xuất (dạng chuỗi): {re.findall(r'-\d+', chuoi_mau)}")
print(f"Kết quả cuối cùng (dạng số nguyên): {so_nguyen_am_tim_thay}")
chuoi_khac = "start 10 -25 test-99end 0.5 -1.23 -45"
print("\n--- Ví dụ khác ---")
print(f"Chuỗi đầu vào: \"{chuoi_khac}\"")
print(f"Kết quả cuối cùng (dạng số nguyên): {NegativeNumberInStrings(chuoi_khac)}")