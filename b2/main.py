"""Chương trình menu bảng giá khuyến mãi Co.opmart."""

from khuyen_mai import (
    make_items,
    add_item,
    update_price,
    merge_sort_items,
    cheapest
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng sản phẩm."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    """Vòng lặp menu chính."""
    items = make_items()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_rows(merge_sort_items(items))

            elif choice == "2":
                name = input("Tên sản phẩm: ")
                price = input("Giá (đồng): ")

                name = add_item(items, name, price)
                print("Đã thêm %s" % name)

            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price = input("Giá mới (đồng): ")

                name, old_price, new_price = update_price(
                    items, name, price
                )

                print(
                    "Đã đổi giá %s: %d -> %d"
                    % (name, old_price, new_price)
                )

            elif choice == "4":
                k = input("Nhập k: ")
                show_rows(cheapest(items, k))

            elif choice == "5":
                print("Đang có %d sản phẩm. Tạm biệt!" % len(items))
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print("Lỗi: %s" % error)


if __name__ == "__main__":
    main()