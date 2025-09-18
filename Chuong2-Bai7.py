# Câu 7: Trình bày một số cách nhập dữ liệu từ bàn phím.
"""
Sử dụng hàm input()
Hàm input() là cách phổ biến nhất để nhập dữ liệu từ người dùng. Khi gọi hàm này, chương trình sẽ dừng lại và chờ người dùng nhập dữ liệu từ bàn phím.
input() sẽ nhận một chuỗi nhập vào từ người dùng.

Tham số "Prompt message" là tùy chọn, dùng để hiển thị một thông báo cho người dùng biết cần nhập gì.
Kết quả trả về của input() luôn là một chuỗi (string), dù người dùng nhập vào số hay ký tự.
Chuyển đổi kiểu dữ liệu sau khi nhập

Nếu bạn muốn nhập một kiểu dữ liệu khác ngoài chuỗi (ví dụ: số nguyên, số thực), bạn có thể sử dụng các hàm chuyển đổi kiểu dữ liệu như int() hoặc float() sau khi nhận giá trị từ input().

Nhập nhiều giá trị cùng một lúc
Nếu bạn muốn nhập nhiều giá trị trên một dòng, bạn có thể sử dụng input() và sau đó tách chúng ra bằng cách sử dụng phương thức .split().
input() sẽ nhận vào một chuỗi, sau đó .split() tách chuỗi đó thành các phần tử (tách theo dấu cách mặc định) và gán cho các biến.

Nhập dữ liệu từ dòng lệnh (Command-line arguments)
Ngoài việc nhập dữ liệu trực tiếp từ bàn phím, bạn có thể lấy dữ liệu từ các đối số dòng lệnh sử dụng module sys.
sys.argv là một danh sách chứa các đối số dòng lệnh mà người dùng nhập vào khi chạy chương trình. sys.argv[0] là tên file, và các đối số tiếp theo là các tham số người dùng nhập vào.

Nhập dữ liệu theo dạng vòng lặp (while loop)
Trong trường hợp bạn muốn người dùng nhập dữ liệu cho đến khi nó hợp lệ (ví dụ, nhập số nguyên), bạn có thể sử dụng một vòng lặp.
Vòng lặp while sẽ tiếp tục yêu cầu người dùng nhập lại nếu họ nhập dữ liệu không hợp lệ (ví dụ, không phải số nguyên).
try và except giúp xử lý lỗi khi người dùng nhập sai kiểu dữ liệu.

"""