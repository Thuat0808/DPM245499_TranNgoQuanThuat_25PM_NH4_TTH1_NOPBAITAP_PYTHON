#Câu 4: Xác định kết quả khi thực thi list  
"""
(a) lst[0]?
Giải thích: Truy cập phần tử tại chỉ mục 0 (phần tử đầu tiên)
Kết quả: 3

(b) lst[3]?
Giải thích: Truy cập phần tử tại chỉ mục 3.
Kết quả:5

(c) lst[x]?
Giải thích: Thay x = 2, biểu thức là lst[2]. Truy cập phần tử tại chỉ mục 2.
Kết quả: 1

(d) lst[-x]?
Giải thích: Thay x = 2, biểu thức là lst[-2]. Truy cập phần tử từ cuối list, -1 là phần tử cuối cùng, -2 là phần tử kế cuối.
Kết quả: 5

(e) lst[x + 1]?
Giải thích: Tính toán chỉ mục: x + 1 = 2 + 1 = 3. Biểu thức là lst[3].
Kết quả: 5

(f) lst[x] + 1?
Giải thích: Tính giá trị của phần tử trước: lst[x] là lst[2] = 1. Sau đó cộng thêm 1.
Kết quả: 1 + 1 = 2

(g) lst[lst[x]]?
Giải thích: Tính toán từ trong ra:lst[x] ->  lst[2]  -> 1
lst[1] -> 0 

(h) lst[lst[lst[x]]]?
Giải thích: Tính toán từ trong ra:lst[x] -> lst[2] -> lst[1] -> 0
lst[0] -> 3
"""