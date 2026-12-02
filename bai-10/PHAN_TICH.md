# Phân tích và thiết kế giải pháp định dạng tiền trên biên lai MoMo

## 1. Phân tích Input / Output

### Hàm `format_money(amount)`
- **Input:** `amount` (`int`) — số tiền cần định dạng (có thể là số dương, số 0, số âm hoặc số rất lớn hàng tỷ).
- **Output:** (`str`) — chuỗi biểu diễn số tiền có dấu chấm ngăn cách mỗi nhóm 3 chữ số từ phải sang trái:
  - *Trường hợp thường:* `1234567` -> `"1.234.567"`, `45000` -> `"45.000"`.
  - *Bẫy 1 (số dưới 1.000):* `0` -> `"0"`, `950` -> `"950"` (giữ nguyên, không có dấu chấm).
  - *Bẫy 2 (nhóm có số 0 ở đầu):* `1005` -> `"1.005"`, `1000005` -> `"1.000.005"` (bù đủ số `0` bên trái để nhóm sau luôn có đúng 3 chữ số).
  - *Bẫy 3 (số âm):* `-1500000` -> `"-1.500.000"`, `-999` -> `"-999"` (dấu `-` đứng đầu, không có dấu chấm ngay sau dấu `-`).
  - *Bẫy 4 (số rất lớn):* `2500000000` -> `"2.500.000.000"`.

### Hàm `receipt_line(name, amount)`
- **Input:**
  - `name` (`str`) — tên người nhận từ danh bạ (có thể thừa khoảng trắng ở hai đầu, thừa khoảng trắng giữa các từ, hoặc chỉ toàn khoảng trắng / rỗng).
  - `amount` (`int`) — số tiền giao dịch.
- **Output:** (`str`) — chuỗi biên lai hoàn chỉnh có dạng `"Chuyển tiền cho <tên>: <số tiền>đ"`:
  - *Trường hợp thường:* `("  Nguyễn   Văn  An ", 1005000)` -> `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`.
  - *Bẫy 5 (tên trống hoặc toàn dấu cách):* `("   ", 20000)` -> `"Chuyển tiền cho Không rõ người nhận: 20.000đ"`.

---

## 2. Kiểm tra 3 câu hỏi đệ quy cho `format_money`

1. **Trường hợp cơ sở là gì?**
   Khi `amount < 1000` (sau khi đã tách riêng dấu âm), hàm không chia nhỏ nữa mà trả về trực tiếp `str(amount)`.
2. **Phần ghép từ kết quả nhỏ hơn ra sao?**
   Lấy kết quả đã định dạng của phần đầu `format_money(amount // 1000)`, nối với dấu `"."`, rồi nối tiếp với chuỗi 3 chữ số cuối `last_three` (được chèn thêm `'0'` ở đầu nếu `amount % 1000 < 100` để luôn đủ 3 ký tự).
3. **Mỗi lần gọi có tiến về cơ sở không?**
   Có. Với mọi số nguyên không âm `amount >= 1000`, phép chia lấy nguyên `amount // 1000` luôn làm giảm giá trị đi 1.000 lần (bớt đi 3 chữ số), nên chắc chắn sẽ nhỏ hơn `1000` sau hữu hạn bước.

---

## 3. Chạy tay `format_money(1005000)` và chỉ ra lỗi của cách viết nhanh

**Quá trình gọi xuống và quay lên của `format_money(1005000)`:**

| Bước | Lời gọi hàm | Phần đầu (`amount // 1000`) | 3 chữ số cuối (`amount % 1000`) | Chuỗi 3 số cuối chuẩn hóa | Chuỗi trả về khi quay lên |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | `format_money(1005000)` | `1005` | `0` | `"000"` | `"1.005" + "." + "000"` = `"1.005.000"` |
| 2 | `format_money(1005)` | `1` | `5` | `"005"` | `"1" + "." + "005"` = `"1.005"` |
| 3 | `format_money(1)` *(Cơ sở)* | — | — | — | `"1"` |

**Nguyên nhân cách viết nhanh ra `"1.5.0"`:**
Lập trình viên trước đó chỉ chuyển trực tiếp phần dư thành chuỗi bằng `str(amount % 1000)` mà quên bù các chữ số `0` ở đầu khi phần dư nhỏ hơn 100. Vì vậy:
- `5` biến thành `"5"` thay vì `"005"`.
- `0` biến thành `"0"` thay vì `"000"`.
Khi ghép chuỗi lại thành `"1" + "." + "5" + "." + "0"` = `"1.5.0"`.

---

## 4. Vị trí xử lý số âm

- **Nên xử lý:** **Trước khi đệ quy** (ngay đầu hàm `format_money`, bằng cách kiểm tra `if amount < 0: return "-" + format_money(-amount)`).
- **Lý do:**
  1. Tách riêng dấu `-` một lần duy nhất ở lớp ngoài cùng giúp toàn bộ các lời gọi đệ quy bên trong chỉ làm việc với số nguyên không âm, giữ cho điều kiện cơ sở (`amount < 1000`) và phép chia lấy dư (`amount % 1000`) đơn giản, không bị sai lệch ở Python (vì trong Python `-1005 % 1000` ra `995` chứ không phải `5`).
  2. Tránh được lỗi chèn dấu chấm ngay sau dấu trừ (như `"-.999"` nếu điều kiện cơ sở bị viết nhầm thành `abs(amount) < 1000` mà vẫn chia tiếp).

---

## 5. Số lời gọi đệ quy và nguy cơ `RecursionError`

- **Số lời gọi đệ quy:** Một số tiền có $d$ chữ số sẽ cần đúng $\lceil d / 3 \rceil$ lời gọi đệ quy (tức là $\lfloor (d - 1) / 3 \rfloor + 1$ lần gọi), vì mỗi bước cắt bỏ đúng 3 chữ số ở cuối.
- **Có cần lo `RecursionError` không?** **Không.** Giới hạn ngăn xếp đệ quy mặc định của Python là 1.000 lần gọi. Để chạm mức này, số tiền phải có tới ~3.000 chữ số ($10^{3000}$ đồng) — điều hoàn toàn không thể xảy ra trong giao dịch tài chính thực tế (ngay cả số tiền hàng nghìn tỷ đồng cũng chỉ có 13–15 chữ số, tương đương 5 lời gọi).

---

## 6. So sánh hướng chuyển sang chuỗi `str(amount)` rồi chèn dấu chấm từ phải sang

- **Có cần đệ quy không?** Không bắt buộc; cách này thường được viết bằng vòng lặp duyệt ngược chỉ số chuỗi từ phải sang trái (hoặc cắt lát chuỗi theo bước nhảy 3).
- **Ưu điểm so với cách chia cho 1000:** Không cần tính toán số học hay xử lý thủ công việc chèn thêm số `0` ở đầu mỗi nhóm 3 chữ số (vì các chữ số `0` vốn đã có sẵn trong chuỗi `str(amount)`).
- **Nhược điểm so với cách chia cho 1000:** Phải quản lý chỉ số chuỗi và xử lý ranh giới khi chèn dấu chấm (dễ bị lỗi chèn thừa dấu chấm ở đầu chuỗi như `".123.456"` nếu độ dài chuỗi chia hết cho 3, hoặc chèn nhầm sau dấu `-` với số âm).

---

## 7. Bộ dữ liệu kiểm thử (Test cases)

| STT | Bẫy phủ | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thực tế |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Bẫy 1: Số dưới 1.000 | `format_money(0)` | `"0"` | `"0"` |
| 2 | Bẫy 1: Số dưới 1.000 | `format_money(950)` | `"950"` | `"950"` |
| 3 | Bẫy 2: Nhóm có số 0 ở đầu | `format_money(1005000)` | `"1.005.000"` | `"1.005.000"` |
| 4 | Bẫy 3: Số âm | `format_money(-1500000)` | `"-1.500.000"` | `"-1.500.000"` |
| 5 | Bẫy 3: Số âm dưới 1.000 | `format_money(-999)` | `"-999"` | `"-999"` |
| 6 | Bẫy 4: Số rất lớn | `format_money(2500000000)` | `"2.500.000.000"` | `"2.500.000.000"` |
| 7 | Bẫy 5: Tên trống / toàn dấu cách | `receipt_line("   ", 20000)` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` |

---

## 8. Độ phức tạp thời gian

- **Theo số chữ số $d$ của số tiền:** $O(d)$ (hoặc chính xác hơn là $O(d^2)$ nếu tính chi phí sao chép/nối chuỗi bất biến qua mỗi tầng đệ quy, nhưng với $d$ rất nhỏ trong thực tế thì coi như tuyến tính $O(d)$).
- **Theo giá trị $n$ của số tiền:** $O(\log_{10} n)$ (tức $O(\log n)$).
- **Vì sao hai cách ghi đều đúng?** Vì một số nguyên dương $n$ có số chữ số là $d = \lfloor \log_{10} n \rfloor + 1$, nghĩa là $d$ tỉ lệ thuận trực tiếp với $\log_{10} n$. Do đó $O(d)$ và $O(\log n)$ biểu diễn cùng một tốc độ tăng trưởng.