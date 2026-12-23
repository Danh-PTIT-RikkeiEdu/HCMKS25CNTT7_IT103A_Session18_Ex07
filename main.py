"""Chương trình menu dòng lệnh hợp nhất đơn flash sale Shopee. Chạy: python main.py"""
from flash_sale import make_servers, choose, allocate, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - FLASH SALE 10:00 =====")
    print("1. Xem đơn của hai máy chủ")
    print("2. Chọn giải pháp hợp nhất")
    print("3. Xem danh sách đơn hợp nhất")
    print("4. Phân bổ hàng")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_orders(rows):
    """Có sẵn. In từng dòng "1. 10:00:01 | SP10001 | 2 sp"."""
    for k, (time, code, quantity) in enumerate(rows, 1):
        print("%d. %s | %s | %d sp" % (k, time, code, quantity))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    from flash_sale import allocate, benchmark, choose, make_servers

    server_a, server_b = make_servers()
    current = "2"
    merge_fn = choose(current)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                print("Máy chủ A:")
                show_orders(server_a)
                print("Máy chủ B:")
                show_orders(server_b)
            case "2":
                print("1. Nối rồi Merge sort")
                print("2. Trộn hai danh sách đã xếp")
                w = input("Chọn giải pháp (1-2): ")
                try:
                    fn = choose(w)
                    merge_fn = fn
                    current = w.strip()
                    print("Đang dùng giải pháp " + current)
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                merged, count = merge_fn(server_a, server_b)
                show_orders(merged)
                print("Giải pháp " + current + ":", len(merged), "đơn,", count, "phép so sánh")
            case "4":
                stock_text = input("Số hàng trong kho: ")
                merged, _ = merge_fn(server_a, server_b)
                try:
                    res = allocate(merged, stock_text)
                    for i in range(len(res)):
                        print(res[i][0], "nhận", res[i][1], "sp")
                    print("Giao cho", len(res), "đơn")
                except ValueError as e:
                    print("Lỗi:", e)
            case "5":
                rows = benchmark()
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2")
                for i in range(len(rows)):
                    r = rows[i]
                    print(r[0], "|", r[1], "|", r[2], "|", r[3], "|", r[4])
            case "6":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
