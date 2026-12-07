# PHÂN TÍCH – SẮP XẾP DANH SÁCH PHÁT

## 1. Input/Output

Mọi mã bài là chuỗi (str), chuẩn hóa bằng strip().upper(); tên bài là chuỗi, chuẩn hóa bằng strip().

| Chức năng | Input | Output |
|---|---|---|
| add_song | code: str, title: str | str: `Đã thêm: ZM001 - Bình minh trên phố`; nếu trùng: `Bài ZM001 đã có trong danh sách phát.` |
| insert_after | after_code: str, code: str, title: str | str: `Đã chèn: ZM004 - Phố cũ (sau ZM001)`; nếu trùng: `Bài ZM004 đã có trong danh sách phát.`; nếu thiếu mốc hoặc rỗng: `Không tìm thấy bài ZM999 để chèn sau.` |
| move_to_top | code: str | str: `Đã đưa lên đầu: ZM002 - Mưa đêm`; nếu đã ở đầu: `Bài ZM001 đã ở đầu danh sách phát.`; nếu không có hoặc rỗng: `Không tìm thấy bài ZM999 trong danh sách phát.` |
| to_lines | Không có tham số ngoài self | list[str]: các dòng đánh số từ 1; nếu rỗng: `["Danh sách phát đang trống."]` |

Kiểm tra trùng trước khi tìm mốc. Chèn sau tail phải cập nhật tail; chuyển tail lên đầu phải lùi tail về node trước. Các thao tác thất bại không thay đổi danh sách.

## 2. Thiết kế insert_after

Gán new_node.next = after_node.next trước, rồi after_node.next = new_node.

```text
Ban đầu: A -> B -> C -> None
Chèn X sau B:
Bước 1: X -> C (B vẫn trỏ C)
Bước 2: A -> B -> X -> C -> None
```

Nếu gán ngược:

```text
B.next = X: A -> B -> X -> None    C bị mất liên kết
X.next = B.next: X -> X (vòng lặp)
```

## 3. Thiết kế move_to_top

Khi duyệt phải giữ previous (node đứng trước current) để gỡ current.

### Node ở giữa

```text
Trước: head -> A -> B -> C -> None (tail=C)
Gỡ B: A.next = B.next
       A -> C -> None
Nối: B.next = A; head = B
Sau:  head -> B -> A -> C -> None (tail=C)
```

### Node ở cuối

```text
Trước: head -> A -> B -> C -> None (tail=C)
Gỡ C: B.next = C.next = None; tail = B
Nối: C.next = A; head = C
Sau:  head -> C -> A -> B -> None (tail=B)
```

Không tạo node mới, không thay đổi size.

## 4. Mã giả

### insert_after

1. Chuẩn hóa mã và tên.
2. Tìm mã mới; nếu trùng, trả thông báo trùng.
3. Tìm node mốc; nếu không có, trả thông báo lỗi.
4. Tạo node mới.
5. Gán node mới.next bằng node mốc.next.
6. Gán node mốc.next bằng node mới.
7. Nếu node mốc là tail, cập nhật tail.
8. Tăng size và trả thông báo thành công.

### move_to_top

1. Chuẩn hóa mã, đặt previous = None và current = head.
2. Duyệt, cập nhật previous và current cho đến khi tìm thấy mã hoặc hết danh sách.
3. Nếu không tìm thấy, trả thông báo lỗi; nếu current là head, trả thông báo đã ở đầu.
4. Gán previous.next = current.next.
5. Nếu current là tail, đặt tail = previous.
6. Gán current.next = head, sau đó head = current.
7. Giữ nguyên size và trả thông báo thành công.

## 5. Độ phức tạp

| Chức năng | Thời gian xấu nhất | Giải thích |
|---|---|---|
| add_song | O(n) | Kiểm tra trùng O(n), nối cuối O(1) |
| insert_after | O(n) | Hai lượt tìm O(n), chèn O(1) |
| move_to_top | O(n) | Tìm O(n), gỡ và nối O(1) |
| to_lines | O(n) | Duyệt tất cả node |

Ba thao tác chỉnh sửa dùng bộ nhớ phụ O(1); to_lines cần O(n) cho kết quả. Với list Python, chèn giữa hoặc chuyển phần tử lên đầu thường phải dịch chuyển O(n) phần tử. Danh sách liên kết chỉ sửa liên kết O(1) sau khi tìm đúng node và node trước. Tổng thời gian vẫn O(n) do tìm kiếm.

Lưu ý: yêu cầu thêm cuối O(1) đúng với riêng thao tác nối node; kiểm tra trùng bằng duyệt khiến toàn bộ add_song là O(n). Không dùng cấu trúc lưu mã phụ trong giải pháp này.
