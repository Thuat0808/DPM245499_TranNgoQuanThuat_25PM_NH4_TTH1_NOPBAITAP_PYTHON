#Câu 18: Vẽ các hình dưới đây
n = int(input("Nhap chieu cau n:"))

print("Hinh 1: ")
for i in range(1, n + 1):
    print("*" *i)

    print("Hinh 2: ")
    for i in range(n , 0, -1):
        print("*" *i)
        print("Hinh 3:")
        for i in range(1, n + 1):
            print(" " * (n - 1) + "*"* i)

            print("Hinh 4:")
            for i in range(n, 0, -1):
                print(" " * (n - i) + "* " *i)