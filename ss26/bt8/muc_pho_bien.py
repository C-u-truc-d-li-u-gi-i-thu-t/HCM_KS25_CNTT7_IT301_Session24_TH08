"""Tìm thời lượng xem phổ biến nhất của một tập phim trên VieON bằng hai giải pháp, kiểm chứng theo tính chất và đo thời gian."""
import random
import timeit


def make_minutes():
    """Có sẵn. Số phút đã xem của từng lượt xem một tập phim 45 phút."""
    return [45, 12, 45, 3, 12, 30, 12, 45, 3, 44]


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def mode_draft(minutes):
    """Có sẵn. Bản nháp của đồng nghiệp, chưa kiểm chứng."""
    counts = {}
    for value in minutes:
        counts[value] = counts.get(value, 0) + 1
    best = None
    for value in counts:
        if best is None or counts[value] >= counts[best]:
            best = value
    return best


def mode_v1(minutes):
    """Giải pháp 1 (vét cạn): mức xuất hiện nhiều lần nhất, hòa thì lấy mức NHỎ nhất; với mỗi lượt xem, đếm lại số lần mức đó xuất hiện trong cả danh sách. Danh sách rỗng trả None."""
    if not minutes:
        return None

    best_value = None
    best_count = 0
    for value in minutes:
        value_count = minutes.count(value)
        if (value_count > best_count or
                (value_count == best_count and value < best_value)):
            best_value = value
            best_count = value_count
    return best_value


def mode_v2(minutes):
    """Giải pháp 2: cùng kết quả với mode_v1, đếm bằng từ điển trong một lượt rồi chọn mức theo cùng quy tắc."""
    if not minutes:
        return None

    counts = {}
    for value in minutes:
        counts[value] = counts.get(value, 0) + 1

    best_value = None
    best_count = 0
    for value, value_count in counts.items():
        if (value_count > best_count or
                (value_count == best_count and value < best_value)):
            best_value = value
            best_count = value_count
    return best_value


def choose(text):
    """Trả hàm ứng với giải pháp "1", "2" hoặc "3" (3 là bản nháp mode_draft)."""
    choices = {"1": mode_v1, "2": mode_v2, "3": mode_draft}
    choice = text.strip()
    if choice not in choices:
        raise ValueError("Giải pháp phải là 1, 2 hoặc 3")
    return choices[choice]


def violations(minutes, answer):
    """Các tính chất mà answer vi phạm, theo đúng thứ tự: "rỗng phải trả None" (danh sách rỗng mà answer khác None; khi đó không xét tiếp), "không có trong dữ liệu", "chưa phải nhiều nhất" (có mức xuất hiện nhiều hơn), "chưa phải nhỏ nhất trong các mức hòa". Đúng hết thì trả []."""
    if not minutes:
        return [] if answer is None else ["rỗng phải trả None"]
    if answer not in minutes:
        return ["không có trong dữ liệu"]

    answer_count = minutes.count(answer)
    highest_count = max(minutes.count(value) for value in minutes)
    if answer_count < highest_count:
        return ["chưa phải nhiều nhất"]
    if any(value < answer and minutes.count(value) == answer_count for value in minutes):
        return ["chưa phải nhỏ nhất trong các mức hòa"]
    return []


def random_case(rng, max_size, max_value):
    """Sinh một bộ: gọi rng.randint(0, max_size) lấy số lượt xem, rồi với mỗi lượt gọi rng.randint(1, max_value)."""
    size = rng.randint(0, max_size)
    return [rng.randint(1, max_value) for _ in range(size)]


def property_check(func, seed, rounds, max_size=8, max_value=4):
    """Tạo random.Random(seed), sinh rounds bộ, gọi func trên bản sao của từng bộ và xét violations. Trả (số bộ vi phạm, bộ vi phạm đầu tiên hoặc None, list vi phạm của bộ đó hoặc [])."""
    rng = random.Random(seed)
    violation_count = 0
    first_case = None
    first_violations = []

    for _ in range(rounds):
        minutes = random_case(rng, max_size, max_value)
        answer = func(list(minutes))
        current_violations = violations(minutes, answer)
        if current_violations:
            violation_count += 1
            if first_case is None:
                first_case = list(minutes)
                first_violations = current_violations

    return violation_count, first_case, first_violations


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2) trên n lượt xem có 45 mức khác nhau."""
    rows = []
    for size in sizes:
        rng = random.Random(24)
        minutes = [rng.randint(1, 45) for _ in range(size)]
        rows.append((size, min(timeit.repeat(lambda: mode_v1(minutes), number=1, repeat=3)) * 1000,
                     min(timeit.repeat(lambda: mode_v2(minutes), number=1, repeat=3)) * 1000))
    return rows
