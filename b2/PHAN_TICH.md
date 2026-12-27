# Co.opmart Promo Board CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý bảng giá khuyến mãi của Co.opmart.

- Hiển thị giá từ thấp đến cao.
- Nếu cùng giá thì xếp theo tên.
- Giữ nguyên thứ tự gửi của bảng gốc khi xem bảng giá.
- Tự viết Merge sort bằng đệ quy.
- Không dùng sort() hoặc sorted().

## 2. Dữ liệu

Mỗi sản phẩm là một tuple (tên, giá).

Ví dụ:

```python
("Bánh quy", 39000)
```

Bảng sản phẩm là một list chứa các tuple.

Tên sản phẩm:
- Bỏ khoảng trắng hai đầu.
- Không phân biệt hoa thường khi tìm kiếm và kiểm tra trùng.
- Không được để trống.

Giá:
- Là số nguyên.
- Từ 1000 đến 5000000, bao gồm hai đầu.

## 3. Input và Output

### Chức năng 1: Xem bảng giá

Input: Chọn 1.

Output: Danh sách sản phẩm tăng dần theo giá.
Nếu cùng giá thì xếp theo tên.

Ví dụ:
1. Sữa tươi 1L - 32000 đ
2. Bánh quy - 39000 đ
3. Nước mắm 500ml - 39000 đ

Bảng gốc không thay đổi thứ tự.

### Chức năng 2: Thêm sản phẩm

Input:
- Chọn 2.
- Tên sản phẩm.
- Giá sản phẩm.

Output:
- Hợp lệ: Đã thêm <tên>
- Tên trống: Lỗi: Tên sản phẩm không được để trống
- Trùng tên: Lỗi: Sản phẩm đã có: <tên>
- Giá sai: Lỗi: Giá phải là số nguyên từ 1000 đến 5000000

Sản phẩm mới được thêm vào cuối list.
Nếu có lỗi thì không thay đổi bảng.

### Chức năng 3: Đổi giá

Input:
- Chọn 3.
- Tên sản phẩm.
- Giá mới.

Output:
- Thành công: Đã đổi giá <tên>: <cũ> -> <mới>
- Không tìm thấy: Lỗi: Không có sản phẩm <tên>
- Tên trống: Lỗi: Tên sản phẩm không được để trống
- Giá sai: Lỗi: Giá phải là số nguyên từ 1000 đến 5000000

Chỉ thay đổi giá của sản phẩm tìm thấy.
Không thay đổi thứ tự bảng gốc.

### Chức năng 4: Xem k sản phẩm rẻ nhất

Input:
- Chọn 4.
- Nhập k.

Điều kiện: 1 <= k <= số sản phẩm.

Output:
- Hợp lệ: k sản phẩm rẻ nhất theo thứ tự giá, tên.
- Không hợp lệ: Lỗi: Số sản phẩm phải từ 1 đến <n>

### Chức năng 5: Thoát

Input: Chọn 5.

Output: Đang có <n> sản phẩm. Tạm biệt!

Chương trình kết thúc.

### Nhập sai menu

Output:
Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Sau đó hiển thị lại menu.

## 4. Các trường hợp đặc biệt

| Trường hợp | Input | Output hoặc cách xử lý |
|---|---|---|
| Cùng giá | Bánh quy và Nước mắm cùng 39000 | Bánh quy đứng trước |
| Đổi giá bằng nhau | Hai sản phẩm cùng giá mới | Xếp theo tên |
| Giá quá thấp | 999 | Báo lỗi giá |
| Giá quá cao | 5000001 | Báo lỗi giá |
| Giá thập phân | 12.5 | Báo lỗi giá |
| Giá âm | -2000 | Báo lỗi giá |
| Giá chữ | abc | Báo lỗi giá |
| Giá rỗng | Chuỗi rỗng | Báo lỗi giá |
| Một sản phẩm | List có 1 phần tử | Trả list mới |
| List rỗng | [] | Trả list rỗng mới |
| Xem bảng | List gốc chưa xếp | List gốc giữ nguyên |
| Dữ liệu lớn | 50000 sản phẩm | Xếp trong mục tiêu 3 giây |
| k sai | 0, n+1, chữ, rỗng | Báo lỗi số sản phẩm |

## 5. Luồng chương trình

1. Tạo bảng mẫu bằng make_items().
2. Hiển thị menu.
3. Nhập lựa chọn.
4. Nếu chọn 1, gọi merge_sort_items() và in bảng.
5. Nếu chọn 2, kiểm tra tên và giá rồi thêm.
6. Nếu chọn 3, tìm sản phẩm và kiểm tra giá mới.
7. Nếu chọn 4, kiểm tra k rồi lấy k sản phẩm đầu.
8. Nếu chọn 5, in số sản phẩm và kết thúc.
9. Nếu nhập sai, in thông báo và quay lại menu.

## 6. Thiết kế các hàm

- make_items(): Tạo dữ liệu mẫu.
- check_price(): Kiểm tra và chuyển giá thành int.
- find_index(): Tìm vị trí theo tên.
- add_item(): Thêm sản phẩm vào cuối.
- update_price(): Đổi giá sản phẩm.
- comes_first(): So sánh hai sản phẩm.
- merge_sort_items(): Xếp danh sách bằng đệ quy.
- cheapest(): Trả k sản phẩm rẻ nhất.
- show_menu(): In menu.
- show_rows(): In danh sách sản phẩm.
- main(): Điều khiển chương trình.

Các hàm nghiệp vụ không gọi input() hoặc print().

## 7. Thuật toán Merge sort

### B1. Trường hợp cơ sở

Nếu danh sách có 0 hoặc 1 phần tử:
- Không cần xếp.
- Trả về items.copy().

### B2. Chia danh sách

Tính vị trí giữa:

mid = len(items) // 2

Chia thành:
- Nửa trái: items[:mid]
- Nửa phải: items[mid:]

### B3. Xếp nửa trái

Gọi merge_sort_items() với nửa trái.

### B4. Xếp nửa phải

Gọi merge_sort_items() với nửa phải.

### B5. Trộn

- Tạo result là list rỗng.
- Đặt i = 0 và j = 0.
- So sánh left[i] và right[j].
- Nếu giá nhỏ hơn thì lấy sản phẩm đó.
- Nếu cùng giá thì so sánh tên.
- Tăng chỉ số của nửa vừa lấy.
- Khi một nửa hết, thêm phần còn lại của nửa kia.
- Trả result.

## 8. Lưu đồ Merge sort

```mermaid
flowchart TD
    A["Nhận items"] --> B{"len(items) <= 1?"}
    B -- Có --> C["Trả items.copy()"]
    B -- Không --> D["mid = len(items) // 2"]
    D --> E["Chia trái và phải"]
    E --> F["Đệ quy nửa trái"]
    F --> G["Đệ quy nửa phải"]
    G --> H["Tạo result, i = 0, j = 0"]
    H --> I{"Cả hai nửa còn phần tử?"}
    I -- Có --> J["So sánh và lấy phần tử nhỏ hơn"]
    J --> K["Thêm vào result, tăng chỉ số"]
    K --> I
    I -- Không --> L["Thêm phần còn lại"]
    L --> M["Trả result"]
```

## 9. Cây chia 6 sản phẩm

Ký hiệu:
- A: Sữa tươi 1L (32000)
- B: Gạo ST25 5kg (165000)
- C: Nước mắm 500ml (39000)
- D: Dầu ăn 1L (52000)
- E: Mì gói thùng (105000)
- F: Bánh quy (39000)

```text
                [A B C D E F]
                 /         \
            [A B C]       [D E F]
             /   \         /   \
           [A]  [B C]    [D]  [E F]
                 / \           / \
               [B] [C]       [E] [F]
```

### Các lần trộn

Lần 1:
[B] + [C] -> [C B]

Vì 39000 < 165000.

Lần 2:
[A] + [C B] -> [A C B]

Vì 32000 < 39000 < 165000.

Lần 3:
[E] + [F] -> [F E]

Vì 39000 < 105000.

Lần 4:
[D] + [F E] -> [F D E]

Vì 39000 < 52000 < 105000.

Lần 5:
[A C B] + [F D E] -> [A F C D E B]

A có giá thấp nhất.
F và C cùng giá 39000 nên Bánh quy đứng trước Nước mắm.
Sau đó lần lượt lấy D, E và B.

Kết quả cuối:
1. Sữa tươi 1L - 32000 đ
2. Bánh quy - 39000 đ
3. Nước mắm 500ml - 39000 đ
4. Dầu ăn 1L - 52000 đ
5. Mì gói thùng - 105000 đ
6. Gạo ST25 5kg - 165000 đ

## 10. Ba câu hỏi kiểm tra đệ quy

### Câu 1: Trường hợp cơ sở là gì?

Khi len(items) <= 1.

List rỗng hoặc có một phần tử đã có thứ tự.
Trả items.copy() để đảm bảo kết quả là list mới.

### Câu 2: Mỗi lần gọi có tiến gần trường hợp cơ sở không?

Có.

Khi n >= 2, chia tại n // 2.
Hai nửa đều có số phần tử nhỏ hơn n.
Sau một số lần chia sẽ đạt n <= 1.

### Câu 3: Kết quả đệ quy được sử dụng như thế nào?

Hai lời gọi trả về hai list đã xếp.
Hàm trộn hai list theo giá và tên.
Cuối cùng trả list mới đã xếp đầy đủ.

### Nếu viết len(items) == 1 thì sao?

List rỗng không thỏa mãn điều kiện cơ sở.

Khi chia list rỗng:
- mid = 0
- items[:0] là []
- items[0:] là []

Hàm tiếp tục gọi chính nó với list rỗng.
Không thể tiến đến len == 1.
Cuối cùng xảy ra RecursionError.

Vì vậy phải dùng len(items) <= 1.

## 11. Độ phức tạp

Gọi n là số sản phẩm.

### Merge sort

Thời gian:
- Mỗi lần chia thành hai nửa.
- Mỗi mức trộn cần O(n).
- Có O(log n) mức.

Tổng thời gian: O(n log n).

Bộ nhớ phụ:
- Các list con và list kết quả cần O(n) bộ nhớ đỉnh.
- Ngăn xếp đệ quy cần O(log n).

Tổng bộ nhớ phụ: O(n).

### Selection sort

Thời gian: O(n^2).

Số phép so sánh:
n * (n - 1) / 2.

Nếu xếp trực tiếp trên list gốc:
- Bộ nhớ phụ O(1).
- Nhưng làm thay đổi thứ tự ban đầu.

Nếu sao chép trước khi xếp:
- Cần thêm O(n) bộ nhớ cho bản sao.

### So sánh với 50000 sản phẩm

Selection sort cần:

50000 * 49999 / 2 = 1249975000 phép so sánh.

Merge sort có độ lớn:

50000 * log2(50000) xấp xỉ 780482.

Đây là ước lượng theo độ phức tạp, không phải số phép
so sánh chính xác của mọi lần chạy.

Merge sort tăng chậm hơn nhiều so với Selection sort
khi dữ liệu lớn.

Mục tiêu 3 giây cần kiểm tra trên máy chạy thực tế.

### Các hàm khác

| Hàm | Thời gian |
|---|---|
| check_price | O(m), m là độ dài chuỗi |
| find_index | O(n), coi độ dài tên có giới hạn |
| add_item | O(n) |
| update_price | O(n) |
| comes_first | O(1), coi độ dài tên có giới hạn |
| merge_sort_items | O(n log n) |
| cheapest | O(n log n) |

## 12. Kiểm thử

Chạy:

```bash
python kiem_tra.py
```

Bốn mục:
1. Thêm, đổi giá, kiểm tra dữ liệu.
2. Merge sort, list mới và giữ bảng gốc.
3. k sản phẩm rẻ nhất và dữ liệu 50000 sản phẩm.
4. Chạy main.py với chuỗi lựa chọn hợp lệ và không hợp lệ.

Chạy chương trình:

```bash
python main.py
```

Kết quả mong đợi khi kiểm tra thành công:

Kết quả: 4/4 mục đạt