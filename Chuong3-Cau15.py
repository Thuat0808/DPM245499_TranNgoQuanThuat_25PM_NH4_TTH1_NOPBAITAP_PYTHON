#Câu 15: Giải thích cách chạy các dòng lệnh range
"""
start: giá trị bắt đầu (mặc định là 0 nếu không có).

stop: giá trị kết thúc (không bao gồm).

step: bước nhảy (mặc định là 1 nếu không có).

range tạo ra một dãy số từ start đến nhỏ hơn stop, với bước nhảy step.

(a) range(5)

Bằng range(0, 5, 1)

Tạo dãy: 0, 1, 2, 3, 4

Ý nghĩa: từ 0 đến 4, bước 1.

(b) range(5, 10)

Tạo dãy: 5, 6, 7, 8, 9

Bắt đầu từ 5, kết thúc trước 10, bước 1.

(c) range(5, 20, 3)

Bắt đầu từ 5, đến nhỏ hơn 20, bước nhảy 3.

Dãy số: 5, 8, 11, 14, 17

(d) range(20, 5, -1)

Bắt đầu từ 20, giảm xuống đến lớn hơn 5, bước -1.

Dãy số: 20, 19, 18, ..., 7, 6

(e) range(20, 5, -3)

Bắt đầu từ 20, giảm xuống đến lớn hơn 5, bước -3.

Dãy số: 20, 17, 14, 11, 8

(f) range(10, 5)

Bắt đầu 10, đến nhỏ hơn 5, bước 1 (mặc định).

Không có số nào vì 10 > 5 và bước nhảy là dương.

Kết quả: dãy rỗng.

(g) range(0)

Tạo dãy bắt đầu 0, kết thúc trước 0, bước 1.

Dãy rỗng.

(h) range(10, 101, 10)

Bắt đầu 10, đến nhỏ hơn 101, bước 10.

Dãy: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100

(i) range(10, -1, -1)

Bắt đầu 10, giảm xuống đến lớn hơn -1, bước -1.

Dãy: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0

(j) range(-3, 4)

Bắt đầu -3, đến nhỏ hơn 4, bước 1.

Dãy: -3, -2, -1, 0, 1, 2, 3

(k) range(0, 10, 1)

Bắt đầu 0, đến nhỏ hơn 10, bước 1.

Dãy: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
"""