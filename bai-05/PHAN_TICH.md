# Phân tích lỗi và tối ưu thuật toán trò chơi "Lì xì"

## 1. Liệt kê tay các cách đi và xác định trường hợp cơ sở
* **Bản đồ 2 ô (2 cách):**
  * `1-1`
  * `2`
* **Bản đồ 3 ô (3 cách):**
  * `1-1-1`
  * `1-2`
  * `2-1`
* **Bản đồ 4 ô (5 cách):**
  * `1-1-1-1`
  * `1-1-2`
  * `1-2-1`
  * `2-1-1`
  * `2-2`

**Giá trị trường hợp cơ sở đúng:**
* `route_count(0) = 1` (người chơi đã đứng sẵn ở ô đích, không cần đi thêm lượt nào).
* `route_count(1) = 1` (chỉ có 1 cách duy nhất là tiến `1` ô).

**Lỗi ở trường hợp cơ sở cũ (`if cells <= 1: return cells`):**
* Khi `cells == 0`, hàm trả về `0` thay vì `1`. Vì công thức truy hồi dựa trên `route_count(0)` (ví dụ `route_count(2) = route_count(1) + route_count(0) = 1 + 0 = 1`), nên toàn bộ kết quả phía sau đều bị hụt đi so với thực tế.
* Khi `cells < 0`, hàm trả về chính giá trị âm đó (ví dụ `-1`, `-5`) thay vì trả về `0` theo quy ước.

---

## 2. Kiểm tra 3 câu hỏi đệ quy cho mã nguồn hiện tại
1. **Trường hợp cơ sở trả đúng chưa?** **Chưa.** Đúng với `cells == 1` (trả về `1`), nhưng sai với `cells == 0` (trả về `0` thay vì `1`) và sai với `cells < 0` (trả về số âm thay vì `0`).
2. **Từ kết quả bài toán nhỏ hơn, phần ghép ra kết quả lớn đúng chưa?** **Đúng.** Công thức `route_count(cells - 1) + route_count(cells - 2)` phản ánh đúng hai lựa chọn ở lượt đi đầu tiên (tiến 1 ô hoặc 2 ô).
3. **Mỗi lần gọi có tiến về trường hợp cơ sở không?** **Có.** Với mọi `cells > 1`, cả hai nhánh `cells - 1` và `cells - 2` đều giảm dần và chắc chắn chạm ngưỡng `<= 1` sau hữu hạn bước.

**Khi truyền `cells` âm:** Hàm trả về chính số âm `cells` đó (do thỏa điều kiện `cells <= 1`), vi phạm quy ước phải trả về `0`.

---

## 3. Cây lời gọi của `route_count(5)`
```text
                        route_count(5)
                       /              \
           route_count(4)            route_count(3)
           /            \            /            \
   route_count(3)  route_count(2)  route_count(2)  route_count(1)
     /        \       /       \       /       \
  rc(2)      rc(1)  rc(1)    rc(0)  rc(1)    rc(0)
  /   \
rc(1) rc(0)