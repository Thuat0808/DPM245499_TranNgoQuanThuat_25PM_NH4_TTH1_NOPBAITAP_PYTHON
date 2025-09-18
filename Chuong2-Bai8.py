#  Trình bày các loại lỗi khi lập trình và cách bắt lỗi trong Python.
"""
Lỗi cú pháp (Syntax Error):
Định nghĩa: Xảy ra khi bạn viết sai quy tắc cú pháp của ngôn ngữ Python.
Hệ quả: Chương trình không thể chạy được, sẽ bị dừng ngay khi biên dịch

Lỗi logic (Logic Error)
Định nghĩa: Chương trình chạy được, không báo lỗi nhưng kết quả lại sai so với mong đợi.
Hệ quả: Khó phát hiện vì chương trình vẫn chạy bình thường.

Lỗi thời gian chạy (Runtime Error)
Định nghĩa: Xảy ra trong khi chương trình đang chạy, thường do các thao tác không hợp lệ (ví dụ chia cho 0, truy cập sai chỉ số, nhập sai kiểu).

Cách bắt và xử lý lỗi trong Python
Để tránh chương trình bị dừng đột ngột khi có lỗi, Python cung cấp cấu trúc try - except để bắt lỗi.
 Cấu trúc cơ bản của try - except
 Bắt lỗi cụ thể
 Sử dụng else và finally
    else: Chạy nếu không có lỗi
    finally: Luôn được thực hiện, dù có lỗi hay không

"""