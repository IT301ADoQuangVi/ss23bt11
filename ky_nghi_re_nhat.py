"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return []

    total = sum(nightly[:k])
    totals = [total]

    for i in range(k, n):
        # Cập nhật tổng bằng cách thêm đêm mới và bỏ đêm cũ khỏi cửa sổ.
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    best_day = 0
    best_total = totals[0]
    for day in range(1, len(totals)):
        # Chỉ thay ngày tốt nhất khi tổng mới nhỏ hơn, nên giữ ngày sớm nếu bằng giá.
        if totals[day] < best_total:
            best_day = day
            best_total = totals[day]

    return best_day, best_total


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return [f"{k} đêm: bảng giá chỉ có {n} đêm"]

    best = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)
    best_line = f"{k} đêm rẻ nhất: nhận ngày {best[0]}, tổng {best[1]}"
    days_text = ", ".join(str(day) for day in days) if days else "không có ngày nào"
    budget_line = f"Vừa ngân sách {budget}: nhận ngày {days_text}"
    return [best_line, budget_line]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
