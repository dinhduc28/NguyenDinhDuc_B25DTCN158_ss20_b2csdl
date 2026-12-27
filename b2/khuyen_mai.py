"""Bảng giá khuyến mãi cuối tuần của Co.opmart."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự ngành hàng gửi lên."""
    return [
        ("Sữa tươi 1L", 32000),
        ("Gạo ST25 5kg", 165000),
        ("Nước mắm 500ml", 39000),
        ("Dầu ăn 1L", 52000),
        ("Mì gói thùng", 105000),
        ("Bánh quy", 39000)
    ]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    text = text.strip()
    message = "Giá phải là số nguyên từ 1000 đến 5000000"

    # Chỉ chấp nhận chuỗi chữ số.
    if not text.isascii() or not text.isdigit():
        raise ValueError(message)

    try:
        price = int(text)
    except ValueError:
        raise ValueError(message)

    if price < 1000 or price > 5000000:
        raise ValueError(message)

    return price


def find_index(items, name):
    """Tìm vị trí theo tên, không phân biệt hoa thường."""
    name = name.strip().casefold()

    for i in range(len(items)):
        if items[i][0].strip().casefold() == name:
            return i

    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()

    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    if find_index(items, name) != -1:
        raise ValueError("Sản phẩm đã có: " + name)

    price = check_price(price_text)

    # Chỉ thêm sau khi tất cả dữ liệu hợp lệ.
    items.append((name, price))
    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm; trả (tên, giá cũ, giá mới)."""
    name = name.strip()

    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    index = find_index(items, name)

    if index == -1:
        raise ValueError("Không có sản phẩm " + name)

    price = check_price(price_text)
    old_name, old_price = items[index]

    items[index] = (old_name, price)
    return old_name, old_price, price


def comes_first(x, y):
    """Giá nhỏ hơn đứng trước, cùng giá thì so sánh tên."""
    if x[1] != y[1]:
        return x[1] < y[1]

    return x[0] <= y[0]


def merge_sort_items(items):
    """Merge sort đệ quy, trả list mới và không sửa list gốc."""
    # B1: Trường hợp cơ sở, luôn trả bản sao.
    if len(items) <= 1:
        return items.copy()

    # B2: Chia danh sách thành hai nửa.
    mid = len(items) // 2

    # B3 và B4: Xếp hai nửa bằng đệ quy.
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # B5: Trộn hai nửa đã xếp.
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Thêm phần còn lại của mỗi nửa.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def cheapest(items, k_text):
    """Lấy k sản phẩm rẻ nhất theo thứ tự tăng dần."""
    k_text = k_text.strip()
    message = "Số sản phẩm phải từ 1 đến %d" % len(items)

    if not k_text.isascii() or not k_text.isdigit():
        raise ValueError(message)

    try:
        k = int(k_text)
    except ValueError:
        raise ValueError(message)

    if k < 1 or k > len(items):
        raise ValueError(message)

    return merge_sort_items(items)[:k]