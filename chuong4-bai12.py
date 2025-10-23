#Câu 12: Hàm oscillate
def oscillate(a, b):
    for i in range(a, 1):
        yield i
    for i in range(1, b):
        yield -i
    for i in range(a, -b, -1):
        yield i 