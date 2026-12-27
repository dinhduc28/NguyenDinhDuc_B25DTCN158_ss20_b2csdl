"""Kiểm tra bảng giá khuyến mãi Co.opmart."""

import subprocess
import sys
import random
import time

from khuyen_mai import (
    make_items,
    check_price,
    find_index,
    add_item,
    update_price,
    merge_sort_items,
    cheapest
)


def raises(message, task):
    """Kiểm tra ValueError và nội dung thông báo."""
    try:
        task()
    except ValueError as error:
        assert str(error) == message
        return

    raise AssertionError("Thiếu ValueError: " + message)


def check_add_update():
    items = make_items()

    assert check_price("1000") == 1000
    assert check_price("5000000") == 5000000
    assert find_index(items, "  BÁNH QUY ") == 5
    assert find_index(items, "Không có") == -1

    name = add_item(items, "  Trứng gà 10 quả ", "29000")
    assert name == "Trứng gà 10 quả"
    assert items[-1] == ("Trứng gà 10 quả", 29000)

    snapshot = items.copy()

    raises(
        "Sản phẩm đã có: BÁNH QUY",
        lambda: add_item(items, "BÁNH QUY", "1000")
    )

    raises(
        "Tên sản phẩm không được để trống",
        lambda: add_item(items, "   ", "1000")
    )

    for bad in ("999", "5000001", "12.5", "-2000", "abc", ""):
        raises(
            "Giá phải là số nguyên từ 1000 đến 5000000",
            lambda: add_item(items, "Mới", bad)
        )

    assert items == snapshot

    result = update_price(items, "dầu ăn 1l", "48000")
    assert result == ("Dầu ăn 1L", 52000, 48000)

    snapshot = items.copy()

    raises(
        "Không có sản phẩm Bột giặt",
        lambda: update_price(items, " Bột giặt ", "10000")
    )

    raises(
        "Giá phải là số nguyên từ 1000 đến 5000000",
        lambda: update_price(items, "Dầu ăn 1L", "-1")
    )

    assert items == snapshot
    assert len(items) == 7


def check_sort():
    items = make_items()
    snapshot = items.copy()

    expected = [
        ("Sữa tươi 1L", 32000),
        ("Bánh quy", 39000),
        ("Nước mắm 500ml", 39000),
        ("Dầu ăn 1L", 52000),
        ("Mì gói thùng", 105000),
        ("Gạo ST25 5kg", 165000)
    ]

    result = merge_sort_items(items)

    assert result == expected
    assert result is not items
    assert items == snapshot

    one = [("Muối", 5000)]
    result = merge_sort_items(one)

    assert result == one
    assert result is not one

    empty = []
    result = merge_sort_items(empty)

    assert result == []
    assert result is not empty

    # Kiểm tra cùng giá sau khi đổi giá.
    update_price(items, "Sữa tươi 1L", "39000")
    result = merge_sort_items(items)

    assert result[:3] == [
        ("Bánh quy", 39000),
        ("Nước mắm 500ml", 39000),
        ("Sữa tươi 1L", 39000)
    ]


def check_cheapest_and_big():
    items = make_items()

    assert cheapest(items, " 3 ") == [
        ("Sữa tươi 1L", 32000),
        ("Bánh quy", 39000),
        ("Nước mắm 500ml", 39000)
    ]

    for bad in ("0", "7", "-1", "x", ""):
        raises(
            "Số sản phẩm phải từ 1 đến 6",
            lambda: cheapest(items, bad)
        )

    rng = random.Random(2)
    big = [
        ("SP%05d" % i, rng.randint(1, 500) * 1000)
        for i in range(50000)
    ]

    start = time.perf_counter()
    result = merge_sort_items(big)
    elapsed = time.perf_counter() - start

    assert elapsed <= 3, "Xếp 50.000 sản phẩm quá 3 giây"
    assert len(result) == 50000

    for i in range(1, len(result)):
        previous = result[i - 1]
        current = result[i]

        assert (previous[1], previous[0]) <= (
            current[1], current[0]
        )


def check_cli():
    keys = [
        "1",
        "2", " Trứng gà 10 quả", "29000",
        "2", "bánh quy", "30000",
        "2", "Muối", "500",
        "3", "Gạo ST25 5kg", "29000",
        "4", "2",
        "4", "8",
        "3", "Bột giặt", "5000",
        "9",
        "5"
    ]

    result = subprocess.run(
        [sys.executable, "main.py"],
        input="\n".join(keys) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=10
    )

    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr

    lines = [
        "1. Sữa tươi 1L - 32000 đ",
        "6. Gạo ST25 5kg - 165000 đ",
        "Đã thêm Trứng gà 10 quả",
        "Lỗi: Sản phẩm đã có: bánh quy",
        "Lỗi: Giá phải là số nguyên từ 1000 đến 5000000",
        "Đã đổi giá Gạo ST25 5kg: 165000 -> 29000",
        "1. Gạo ST25 5kg - 29000 đ",
        "2. Trứng gà 10 quả - 29000 đ",
        "Lỗi: Số sản phẩm phải từ 1 đến 7",
        "Lỗi: Không có sản phẩm Bột giặt",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đang có 7 sản phẩm. Tạm biệt!"
    ]

    pos = 0

    for line in lines:
        index = result.stdout.find(line, pos)
        assert index != -1, "Không thấy: " + line
        pos = index + len(line)


CHECKS = [
    ("Thêm, đổi giá, kiểm tra dữ liệu", check_add_update),
    ("Merge sort và list mới", check_sort),
    ("k sản phẩm rẻ nhất và 50.000 sản phẩm", check_cheapest_and_big),
    ("Chạy thử main.py", check_cli)
]


if __name__ == "__main__":
    passed = 0

    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except Exception as error:
            print("CHƯA ĐẠT |", name, "-", error)

    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")