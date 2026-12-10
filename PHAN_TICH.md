# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không | `VP001 -> VP002 -> VP003 -> VP004 -> None`; `Đang chờ: 4 khách` | Rỗng: `None`; `Đang chờ: 0 khách` |
| 2. Lấy số | Không | `Đã cấp số VP005. Phía trước có 3 khách.` | Rỗng: phía trước có 0 khách; không dùng lại số đã cấp |
| 3. Gọi khách | Không | `Mời khách số VP001 đến quầy.` | `Không còn khách trong hàng chờ.` |
| 4. Tra vị trí | Mã số (str), ví dụ `vp003` | `VP003 đang ở vị trí 2, còn 1 khách phía trước.` | `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số` hoặc `Lỗi: Không có số VP001 trong hàng chờ` |
| 5. Khách bỏ về | Mã số (str), ví dụ `VP005` | `Khách số VP005 đã rời hàng chờ.` | Sai dạng hoặc không có: báo lỗi như chức năng 4 |
| 6. Thoát | Không | `Bưu cục đóng cửa. Hẹn gặp lại!` | Không |
| Menu | Lựa chọn (str), từ 1 đến 6 | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ bằng `make_line()` với 4 khách; `issued = 4`.
2. Hiển thị menu, nhập lựa chọn.
3. Thực hiện chức năng:
   - 1: duyệt hàng bằng `to_text()` và `count()`.
   - 2: đếm khách phía trước, tăng `issued`, thêm node vào cuối.
   - 3: gọi `remove_first()`; nếu rỗng thì bắt `IndexError`.
   - 4: chuẩn hóa mã, tìm vị trí, cộng 1 vào chỉ số tìm được.
   - 5: chuẩn hóa mã, tìm và xóa node; cập nhật `head`, `tail` nếu cần.
   - 6: in lời chào và kết thúc.
   - Lựa chọn khác: báo không hợp lệ.
4. Bắt `ValueError` khi mã sai dạng hoặc không tồn tại; quay lại menu.
5. Lặp lại đến khi chọn 6.

## 3. Sơ đồ head, tail sau từng thao tác

**Ban đầu (issued = 4):**

```text
head                         tail
 ↓                            ↓
VP001 -> VP002 -> VP003 -> VP004 -> None
```

**Gọi VP001 (issued = 4):**

```text
head                tail
 ↓                   ↓
VP002 -> VP003 -> VP004 -> None
```

**Lấy số VP005 (issued = 5):**

```text
head                         tail
 ↓                            ↓
VP002 -> VP003 -> VP004 -> VP005 -> None
```

**Tra vp003:** trả vị trí 2, còn 1 khách phía trước; hàng không đổi.

**Khách cuối VP005 bỏ về (issued vẫn = 5):**

```text
head                tail
 ↓                   ↓
VP002 -> VP003 -> VP004 -> None
```

**Lấy số VP006 (issued = 6):**

```text
head                         tail
 ↓                            ↓
VP002 -> VP003 -> VP004 -> VP006 -> None
```

**Gọi hết khách VP002, VP003, VP004, VP006:**

```text
head = None
 tail = None
issued = 6
```

**Lấy số VP007 (issued = 7):**

```text
head, tail
    ↓
  VP007 -> None
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| remove_first | Rỗng | None | IndexError; head = tail = None |
| remove_first | Một node | A -> None | Trả A; head = tail = None |
| remove_first | Nhiều node | A -> B -> C | Trả A; head = B, tail = C |
| remove | Rỗng | None | False; head = tail = None |
| remove | Một node khớp A | A -> None | True; head = tail = None |
| remove | Một node không khớp X | A -> None | False; head = tail = A |
| remove | Trúng head A | A -> B -> C | True; head = B, tail = C |
| remove | Trúng giữa B | A -> B -> C | True; A -> C; head = A, tail = C |
| remove | Trúng tail C | A -> B -> C | True; A -> B; tail = B, B.next = None |
| remove | Không có X | A -> B -> C | False; danh sách giữ nguyên |
| add_last | Thêm sau khi xóa tail C | A -> B | A -> B -> D; tail = D |
| add_last | Thêm sau khi gọi hết | None | A -> None; head = tail = A |

## 5. Big-O

n là số khách đang chờ, m là độ dài chuỗi mã nhập.

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last | O(1) | Thêm trực tiếp qua tail, không duyệt |
| remove_first | O(1) | Dời head sang node kế tiếp |
| count | O(n) | Duyệt toàn bộ node để đếm |
| find | O(n) | Xấu nhất phải duyệt hết hàng |
| remove | O(n) | Tìm node cần xóa; nối lại con trỏ O(1) |
| to_text | O(n) | Duyệt và ghép chuỗi các mã có độ dài cố định |
| take_ticket | O(1) | Tăng issued và thêm cuối |
| make_line | O(1) | Luôn cấp đúng 4 số mẫu |
| normalize | O(m) | Chuẩn hóa chuỗi; O(1) nếu xét mã hợp lệ dài 5 ký tự |
| call_next | O(1) | Gọi remove_first |
| position | O(n + m) | Chuẩn hóa rồi tìm kiếm; O(n) với mã dài cố định |
| leave | O(n + m) | Chuẩn hóa rồi tìm và xóa; O(n) với mã dài cố định |

`list.pop(0)` mất O(n) do phải dời phần tử; `remove_first()` chỉ đổi con trỏ nên O(1). Chức năng lấy số trên CLI là O(n) vì còn gọi `count()` để in số khách phía trước, dù `take_ticket()` là O(1).

**Lưu ý:** Giả định lượt cấp nằm trong phạm vi 001–999 theo định dạng đề bài; đề không quy định xử lý khi vượt 999. `issued` không giảm khi khách rời hàng.
