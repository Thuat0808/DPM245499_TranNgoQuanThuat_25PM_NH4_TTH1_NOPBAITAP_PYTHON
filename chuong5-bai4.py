#Câu 4: Các hàm quan trọng trong xử lý chuỗi của Python
"""
Hàm Tích hợp (Built-in Function): 

Hàm                     Mô tả                                                                  Ví dụ
len(chuoi)          Trả về chiều dài (số ký tự) của chuỗi.                              "len(""Python"") →6"
str(doi_tuong)  "Chuyển đổi đối tượng (số, list, tuple,...) thành chuỗi.",              "str(123) → ""123"""

"""
Phương thức Định dạng và Thao tác cơ bản
Phương thức0                                             Mô tả                                                                                       Ví dụ
chuoi.lower(),                  Trả về bản sao của chuỗi với tất cả ký tự viết thường.,                                                 """ """HELLO""".lower()  -"""HELLO"""
chuoi.upper(),                  Trả về bản sao của chuỗi với tất cả ký tự viết hoa.                                                   """hello"".upper() → ""HELLO""" # type: ignore
chuoi.strip(),                  Trả về chuỗi loại bỏ khoảng trắng (hoặc ký tự chỉ định) ở đầu và cuối chuỗi.,                     """  Hello  "".strip() → ""Hello""" # type: ignore
"chuoi.replace(cu, moi)",   Trả về chuỗi mới thay thế tất cả lần xuất hiện của chuỗi cu bằng chuỗi moi.,             """a,b,c"".replace("","", ""-"") → ""a-b-c""" # type: ignore
"""
Phương thức Tìm kiếm và Kiểm tra

"""