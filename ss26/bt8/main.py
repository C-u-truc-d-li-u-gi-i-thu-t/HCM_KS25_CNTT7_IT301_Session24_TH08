"""Chương trình menu dòng lệnh tìm thời lượng xem phổ biến nhất trên VieON. Chạy: python main.py"""
from muc_pho_bien import make_minutes, parse_number, choose, property_check, benchmark

NAMES = {"1": "giải pháp 1", "2": "giải pháp 2", "3": "bản nháp"}


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIEON - THỜI LƯỢNG XEM PHỔ BIẾN NHẤT =====")
    print("1. Xem các lượt xem")
    print("2. Chọn giải pháp")
    print("3. Tìm thời lượng phổ biến nhất")
    print("4. Thêm lượt xem")
    print("5. Kiểm chứng theo tính chất")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    minutes = make_minutes()
    selected_text = "2"

    while True:
        show_menu()
        action = input("Chọn chức năng (1-7): ").strip()

        if action == "1":
            print("Số phút đã xem: " + ", ".join(str(value) for value in minutes))
            print("Có %d lượt xem" % len(minutes))
        elif action == "2":
            choice_text = input("Chọn giải pháp (1-3): ")
            try:
                choose(choice_text)
            except ValueError as error:
                print("Lỗi: " + str(error))
            else:
                selected_text = choice_text.strip()
                print("Đang dùng " + NAMES[selected_text])
        elif action == "3":
            if not minutes:
                print("Chưa có lượt xem nào")
            else:
                selected_func = choose(selected_text)
                answer = selected_func(minutes)
                count = minutes.count(answer)
                print("Phổ biến nhất: %d phút, %d lượt (%s)" %
                      (answer, count, NAMES[selected_text]))
        elif action == "4":
            try:
                value = parse_number(input("Số phút: "), 1, 45, "Số phút")
            except ValueError as error:
                print("Lỗi: " + str(error))
            else:
                minutes.append(value)
                print("Đã thêm lượt xem thứ %d: %d phút" % (len(minutes), value))
        elif action == "5":
            try:
                seed = parse_number(input("Hạt giống (0-9999): "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ (1-5000): "), 1, 5000, "Số bộ")
            except ValueError as error:
                print("Lỗi: " + str(error))
            else:
                selected_func = choose(selected_text)
                violation_count, first_case, first_violations = property_check(
                    selected_func, seed, rounds)
                name = NAMES[selected_text]
                if violation_count == 0:
                    print("Hạt giống %d: %s đạt mọi tính chất trên %d bộ" %
                          (seed, name, rounds))
                else:
                    print("Hạt giống %d: %s vi phạm ở %d/%d bộ, bộ đầu tiên %s: %s" %
                          (seed, name, violation_count, rounds, first_case,
                           ", ".join(first_violations)))
        elif action == "6":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, time_v1, time_v2 in benchmark():
                print("n=%d | %.1f | %.2f" % (size, time_v1, time_v2))
        elif action == "7":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()
