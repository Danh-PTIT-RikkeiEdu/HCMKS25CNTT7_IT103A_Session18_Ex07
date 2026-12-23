"""Hợp nhất đơn flash sale từ hai máy chủ của Shopee: hai giải pháp cùng kết quả, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_servers():
    """Có sẵn. Dữ liệu mẫu: hai máy chủ, mỗi máy chủ là list (thời điểm, mã đơn, số lượng) đã xếp theo thời điểm."""
    server_a = [("10:00:01", "SP10001", 2), ("10:00:03", "SP10004", 1), ("10:00:03", "SP10005", 3), ("10:00:07", "SP10008", 1)]
    server_b = [("10:00:02", "SP10002", 1), ("10:00:03", "SP10003", 2), ("10:00:05", "SP10006", 2), ("10:00:06", "SP10007", 1)]
    return server_a, server_b


def _merge_two(left, right):
    res = []
    i = 0
    j = 0
    count = 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i][0] <= right[j][0]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    while i < len(left):
        res.append(left[i])
        i += 1
    while j < len(right):
        res.append(right[j])
        j += 1
    return res, count


def _merge_sort(arr):
    if len(arr) <= 1:
        return list(arr), 0
    mid = len(arr) // 2
    left, c1 = _merge_sort(arr[:mid])
    right, c2 = _merge_sort(arr[mid:])
    merged, c3 = _merge_two(left, right)
    return merged, c1 + c2 + c3


def merge_v1(server_a, server_b):
    """Giải pháp 1: nối hai máy chủ (A trước) rồi Merge sort tự viết theo thời điểm; trả (list MỚI, số phép so sánh).

    Cùng thời điểm thì đơn của máy chủ A trước; không sửa hai máy chủ.
    """
    combined = list(server_a) + list(server_b)
    return _merge_sort(combined)


def merge_v2(server_a, server_b):
    """Giải pháp 2: cùng kết quả với merge_v1 nhưng chỉ đi qua hai máy chủ một lần (không xếp lại); trả (list MỚI, số phép so sánh)."""
    return _merge_two(server_a, server_b)


def choose(which):
    """Trả hàm hợp nhất của giải pháp which ("1" hoặc "2")."""
    w = which.strip()
    if w == "1":
        return merge_v1
    if w == "2":
        return merge_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def allocate(merged, stock_text):
    """Phân bổ stock sản phẩm theo thứ tự đơn: mỗi đơn nhận min(số lượng, hàng còn lại); trả list (mã đơn, số nhận) của các đơn được giao."""
    s = stock_text.strip()
    if not s.isdigit():
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")
    stock = int(s)
    if stock < 1 or stock > 100000:
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")
    result = []
    for i in range(len(merged)):
        if stock <= 0:
            break
        order = merged[i]
        code = order[1]
        qty = order[2]
        if qty < stock:
            give = qty
        else:
            give = stock
        if give > 0:
            result.append((code, give))
            stock -= give
    return result


def benchmark(sizes=(2000, 4000, 8000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2, so sánh giải pháp 1, so sánh giải pháp 2); hai máy chủ n/2 đơn, hạt giống 18."""
    import random
    import time

    rows = []
    for i in range(len(sizes)):
        n = sizes[i]
        rng = random.Random(18)
        a = make_fake_server(rng, n // 2, "A")
        b = make_fake_server(rng, n // 2, "B")

        t1 = time.perf_counter()
        _, c1 = merge_v1(a, b)
        ms1 = round((time.perf_counter() - t1) * 1000, 1)

        t2 = time.perf_counter()
        _, c2 = merge_v2(a, b)
        ms2 = round((time.perf_counter() - t2) * 1000, 1)

        rows.append((n, ms1, ms2, c1, c2))
    return rows


def make_fake_server(rng, count, prefix):
    """Có sẵn. Máy chủ giả: count đơn, thời điểm tăng dần (mỗi đơn cách đơn trước 0 đến 2 giây)."""
    second, out = 36000, []
    for k in range(count):
        second += rng.randint(0, 2)
        out.append(("%02d:%02d:%02d" % (second // 3600, second // 60 % 60, second % 60), prefix + "%06d" % k, rng.randint(1, 3)))
    return out
