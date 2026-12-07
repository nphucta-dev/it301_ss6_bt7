# PHÂN TÍCH LỖI – BÀI 7: LỖI BỎ MÓN KHỎI GIỎ HÀNG GRABFOOD

## 1. Chạy tay pop(0) trên giỏ ["A", "B", "C"]

Ban đầu `_data = ["A", "B", "C"]`, `_size = 3`, `moves = 0`. Biến `value` lưu "A".

| Bước | Phép gán | `_data` | `_size` | `moves` |
|---|---|---|---:|---:|
| Ban đầu | — | ["A", "B", "C"] | 3 | 0 |
| j = 0 | data[0] = data[1] | ["B", "B", "C"] | 3 | 1 |
| j = 1 | data[1] = data[2] | ["B", "C", "C"] | 3 | 2 |
| Trả về "A" | — | ["B", "C", "C"] | 3 | 2 |

Vòng dịch đi đúng chiều, nhưng thiếu hai bước:

- Giảm `_size` đi 1.
- Gán `_data[self._size] = None` sau khi giảm size để giải phóng tham chiếu ở ô cuối cũ.

Kết quả đúng: trả về "A", `_data = ["B", "C", None]`, `_size = 2`, `moves = 2`. `items()` trả về `["B", "C"]`.

## 2. Vì sao pop() trả đúng "Chè" nhưng giỏ vẫn còn "Chè"?

Giỏ ban đầu có 5 món. `pop()` dùng index mặc định -1, được `_normalize_index` chuyển thành 4. Biến `value` nhận "Chè". Vòng `range(4, 4)` rỗng nên không có lần dịch nào. Phương thức trả về "Chè" nhưng không giảm `_size` và không xóa tham chiếu tại ô 4. Vì `_size` vẫn bằng 5, `items()` vẫn hiển thị đủ 5 món.

Sau khi sửa, `_size = 4`, `_data[4] = None`, `moves = 0`.

## 3. Chạy tay remove("Trà đá") trên mã cũ

Ban đầu: `_data = ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]`, `_size = 5`. Các giá trị checks và moves trong bảng chỉ tính phần tăng thêm của lần gọi remove này.

| j | Kết quả so sánh / hành động | `_data` sau vòng | `_size` | checks tăng lũy kế | moves tăng lũy kế |
|---:|---|---|---:|---:|---:|
| 0 | Khớp, pop(0) | ["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"] | 5 | 1 | 4 |
| 1 | Khớp, pop(1) | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | 5 | 2 | 7 |
| 2 | Không khớp | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | 5 | 3 | 7 |
| 3 | Không khớp | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | 5 | 4 | 7 |
| 4 | Không khớp | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | 5 | 5 | 7 |

`remove` không có `return` sau khi gọi `pop(j)` nên vòng lặp tiếp tục dù đã tìm thấy món. Do `pop` cũ không giảm `_size`, giỏ bị lặp món cuối và không giảm số món. Ngoài ra, `remove` thiếu `raise ValueError("không tìm thấy món")` khi không có phần tử khớp.

## 4. Nếu chỉ sửa pop mà không dừng remove sau lần khớp đầu

Ví dụ giỏ `["Trà đá", "Trà đá", "Bánh mì"]`:

- j = 0: xóa ly đầu, dữ liệu thành `["Trà đá", "Bánh mì", None]`, `_size = 2`.
- j = 1: xét "Bánh mì", không khớp. Ly thứ hai đã dồn về ô 0 nên bị bỏ qua.
- j = 2: vòng `range(3)` vẫn chạy tới ô 2, dù ô này nằm ngoài vùng phần tử hợp lệ; nó đọc `None` trong vùng lưu trữ.

Kết quả ví dụ này tình cờ chỉ xóa một ly, nhưng thuật toán vẫn sai vì tiếp tục duyệt sau lần khớp đầu và duyệt cả ô không còn hợp lệ. Với các món trùng không liền nhau, ví dụ `["Trà đá", "Bánh mì", "Trà đá"]`, nó có thể xóa cả hai ly. Nếu giá trị tìm kiếm là `None`, việc duyệt ô trống còn có thể dẫn đến `IndexError` khi gọi `pop` với chỉ số không hợp lệ.

Cách đúng: gọi `self.pop(j)` rồi `return` ngay.

## 5. Số lượt so sánh, số lần dịch và Big-O

Giả sử giỏ có n món (n ≥ 1). Nếu món xuất hiện lần đầu ở chỉ số i, số lượt so sánh là i + 1, số lần dịch là n - i - 1. Bảng tính phần tăng thêm của mỗi lần gọi `remove`.

| Vị trí món | checks | moves | Độ phức tạp thời gian |
|---|---:|---:|---|
| Đầu (i = 0) | 1 | n - 1 | O(n) |
| Cuối (i = n - 1) | n | 0 | O(n) |
| Không có | n | 0 | O(n) |

Khi tìm thấy món, tổng checks + moves = n. Khi không tìm thấy, có n lượt so sánh rồi báo ValueError. Vì vậy, giả sử mỗi phép so sánh và phép gán tham chiếu tốn O(1), `remove` có thời gian Θ(n) ở cả trường hợp tốt nhất và xấu nhất với giỏ n món. Giỏ rỗng báo lỗi ngay O(1).

`pop(i)` dịch n - i - 1 tham chiếu: tốt nhất O(1) khi lấy món cuối; xấu nhất O(n) khi lấy món đầu. Cả `pop` và `remove` sử dụng bộ nhớ phụ O(1).

## 6. Bốn bộ dữ liệu thử

| STT | Dữ liệu ban đầu | Thao tác | Kết quả mong đợi |
|---:|---|---|---|
| 1 | ["Chè"] | pop() | Trả về "Chè"; items() = []; size = 0; data = [None]; moves = 0 |
| 2 | [] | pop() | IndexError("Chỉ số ngoài phạm vi phần tử"); giỏ không đổi; moves = 0 |
| 3 | ["Trà đá", "Trà đá", "Bánh mì"] | remove("Trà đá") | items() = ["Trà đá", "Bánh mì"]; size = 2; data = ["Trà đá", "Bánh mì", None]; checks = 1; moves = 2; trả về None |
| 4 | ["Phở bò", "Chè"] | remove("Cơm tấm") | ValueError("không tìm thấy món"); giỏ không đổi; checks = 2; moves = 0 |
