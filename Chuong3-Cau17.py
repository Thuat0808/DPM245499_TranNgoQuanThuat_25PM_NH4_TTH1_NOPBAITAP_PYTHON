#Câu 17: Viết lại coding dưới đây bằng cách dùng từ khóa break thay thế cho biến
#done
done = False 
n , m = 0, 100
while not done and n != m:
    n = int(input())
    if n < 0:
        done = True 
        print("n =", n)

#dung break
n, m = 0, 100
while n != m:
    n = int(input())
    if n < 0:
        print("n =", n)
        break

