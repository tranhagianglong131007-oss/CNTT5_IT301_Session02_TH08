"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def is_valid_code(code):
    """Kiểm tra mã có đúng 8 ký tự chữ cái tiếng Anh hoặc chữ số, bắt đầu bằng LZ."""
    if len(code) != 8:
        return False
    if code[0] != "L" or code[1] != "Z":
        return False
    for ch in code:
        is_upper = "A" <= ch <= "Z"
        is_digit = "0" <= ch <= "9"
        if not (is_upper or is_digit):
            return False
    return True


def is_positive_int(text):
    """Kiểm tra chuỗi có phải số nguyên dương hay không."""
    if len(text) == 0:
        return False
    for ch in text:
        if ch < "0" or ch > "9":
            return False
    return int(text) > 0


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    clean_code = code_text.strip().upper()
    if not is_valid_code(clean_code):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    clean_val = value_text.strip()
    if not is_positive_int(clean_val):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    val = int(clean_val)
    if val not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    entry = [clean_code, val]
    vouchers.append(entry)
    return entry


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for item in vouchers:
        total += item[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    n = len(vouchers)
    result = []
    for i in range(n):
        code = vouchers[i][0]
        seen = False
        for prev in range(i):
            if vouchers[prev][0] == code:
                seen = True
                break

        if not seen:
            count = 1
            for nxt in range(i + 1, n):
                if vouchers[nxt][0] == code:
                    count += 1
            if count >= 2:
                result.append((code, count))

    return sorted(result)


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    if len(vouchers) < 2:
        return []

    codes = []
    for item in vouchers:
        codes.append(item[0])
    sorted_codes = sorted(codes)

    result = []
    current = sorted_codes[0]
    count = 1
    for i in range(1, len(sorted_codes)):
        if sorted_codes[i] == current:
            count += 1
        else:
            if count >= 2:
                result.append((current, count))
            current = sorted_codes[i]
            count = 1

    if count >= 2:
        result.append((current, count))
    return result


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        big_vouchers = make_big_vouchers(n)
        t_v1 = timeit.timeit(lambda: find_duplicates_v1(big_vouchers), number=number) * 1000 / number
        t_v2 = timeit.timeit(lambda: find_duplicates_v2(big_vouchers), number=number) * 1000 / number
        results.append((n, t_v1, t_v2))
    return results