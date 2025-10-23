#Câu 10: Vẽ hình dùng Sleep 
import time
import os

# Danh sách các hình vẽ bằng ký tự *
hinh1 = """
   *
  * *
 * * *
* * * *
   *
"""

hinh2 = """
  * * *
 *     *
*       *
 *     *
  * * *
"""

hinh3 = """
   * *
  *   *
 *     *
  *   *
   * *
"""

hinh4 = """
*   *
 * * 
  *
 * *
*   *
"""

# Danh sách chứa các hình
cac_hinh = [hinh1, hinh2, hinh3, hinh4]

# Hiển thị từng hình sau 5 giây
for hinh in cac_hinh:
    os.system('cls' if os.name == 'nt' else 'clear')  # Xóa màn hình (Windows hoặc Linux/Mac)
    print(hinh)
    time.sleep(5)
