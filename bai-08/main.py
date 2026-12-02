"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def is_positive_int(text):
    """Kiểm tra chuỗi có phải số nguyên dương hay không."""
    if len(text) == 0:
        return False
    for ch in text:
        if ch < "0" or ch > "9":
            return False
    return int(text) > 0


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if len(vouchers) == 0:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    sub_choice = input("Chọn cách xem: ").strip()

    match sub_choice:
        case "1":
            for i in range(len(vouchers)):
                item = vouchers[i]
                print(f"{i + 1}. {item[0]} | {item[1]}k")
            print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
        case "2":
            raw_k = input("Số voucher: ").strip()
            if not is_positive_int(raw_k):
                print("Lỗi: Số voucher phải là số nguyên dương.")
                return
            k = int(raw_k)
            idx = len(vouchers) - 1
            count = 0
            while idx >= 0 and count < k:
                item = vouchers[idx]
                print(f"{count + 1}. {item[0]} | {item[1]}k")
                idx -= 1
                count += 1
        case _:
            print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp: ").strip()

    match sub_choice:
        case "1":
            dups = find_duplicates_v1(vouchers)
        case "2":
            dups = find_duplicates_v2(vouchers)
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    if len(dups) == 0:
        print("Không có mã trùng.")
    else:
        text = "Mã trùng: "
        for i in range(len(dups)):
            item = dups[i]
            if i > 0:
                text = text + ", "
            text = text + f"{item[0]} ({item[1]} lần)"
        print(text)


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    prev_v1 = None
    prev_v2 = None
    for n, t_v1, t_v2 in rows:
        if prev_v1 is None:
            v1_str = f"{t_v1:.1f}"
            v2_str = f"{t_v2:.1f}"
        else:
            r1 = t_v1 / prev_v1 if prev_v1 > 0 else 0.0
            r2 = t_v2 / prev_v2 if prev_v2 > 0 else 0.0
            v1_str = f"{t_v1:.1f} (x{r1:.1f})"
            v2_str = f"{t_v2:.1f} (x{r2:.1f})"
        print(f"{n} | {v1_str} | {v2_str}")
        prev_v1 = t_v1
        prev_v2 = t_v2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                view_menu(vouchers)
            case "2":
                code_text = input("Mã voucher: ")
                value_text = input("Giá trị (nghìn đồng): ")
                try:
                    item = issue(vouchers, code_text, value_text)
                    print(f"Đã phát {item[0]} trị giá {item[1]}k. Lô có {len(vouchers)} voucher.")
                except ValueError as err:
                    print(f"Lỗi: {err}.")
            case "3":
                duplicate_menu(vouchers)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa lô voucher. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()