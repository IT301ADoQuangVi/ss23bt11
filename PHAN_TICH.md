# PHAN_TICH.md: Kỳ nghỉ k đêm rẻ nhất trên iVIVU

## 1. Phân tích Input / Output

Quy ước: `nightly` là list số nguyên hoặc số thực, trong đó `nightly[d]` là giá đêm thứ `d`; `k` là số nguyên dương; `budget` là ngân sách dạng số. Chỉ số ngày nhận phòng bắt đầu từ 0.

| Hàm | Input | Output khi có dữ liệu phù hợp | Trường hợp biên / bẫy |
|---|---|---|---|
| `window_totals(nightly, k)` | `nightly: list`, `k: int` | List tổng của từng đoạn liên tiếp dài `k`, có `n-k+1` phần tử. | `k > n` hoặc `nightly=[]` với `k>0`: `[]`. `k=1`: các giá từng đêm. `k=n`: list một tổng. `k<=0`: `ValueError("số đêm phải lớn hơn 0")`. |
| `cheapest_stay(nightly, k)` | `nightly: list`, `k: int` | Tuple `(ngày_nhận_phòng, tổng_giá)` của cửa sổ có tổng nhỏ nhất. | Nếu nhiều cửa sổ cùng thấp nhất, chọn ngày nhỏ nhất. Nếu `k>n` hoặc bảng rỗng: `None`. `k<=0`: cùng `ValueError` như trên. |
| `stays_within(nightly, k, budget)` | `nightly: list`, `k: int`, `budget: number` | List chỉ số ngày nhận phòng tăng dần, gồm mọi tổng `<= budget`. | Tổng bằng ngân sách vẫn được nhận. Không có ngày phù hợp hoặc `k>n`: `[]`. `k<=0`: cùng `ValueError`. |
| `stay_report(nightly, k, budget)` | `nightly: list`, `k: int`, `budget: number` | List gồm hai chuỗi: dòng kỳ nghỉ rẻ nhất và dòng các ngày vừa ngân sách. | `k>n`: chỉ một dòng `"{k} đêm: bảng giá chỉ có {n} đêm"`. `k<=0`: cùng `ValueError`. Không ngày vừa ngân sách: ghi `nhận ngày không có ngày nào`. |

## 2. Quy trình thiết kế bốn bước (Lesson 01)

1. **Tính lại từ đầu:** Với mỗi ngày nhận phòng `d`, cộng `nightly[d]` đến `nightly[d+k-1]`. Có `n-k+1` cửa sổ, mỗi cửa sổ cần `k` số hạng nên thời gian là `O((n-k+1)k)`, xấp xỉ `O(nk)`.
2. **Tìm phần lặp thừa:** Hai cửa sổ liên tiếp gần như giống hệt nhau. Cửa sổ sau bỏ `nightly[d]` và thêm `nightly[d+k]`; `k-1` giá ở giữa không đổi nhưng cách tính lại vẫn cộng chúng lần nữa.
3. **Bỏ phần lặp:** Tính tổng cửa sổ đầu một lần. Khi trượt sang phải, cập nhật `total = total + nightly[i] - nightly[i-k]`. Mỗi lần trượt chỉ có một phép cộng và một phép trừ, vì thế tổng thời gian là `O(n)`.
4. **Đối chiếu:** Dùng cách tính lại bằng `sum(nightly[d:d+k])` làm lời giải tham chiếu trên các dữ liệu nhỏ và ngẫu nhiên. So sánh toàn bộ `window_totals`, các ngày vừa ngân sách và kết quả rẻ nhất. Dữ liệu lớn kiểm tra riêng thời gian chạy để bảo đảm không vô tình dùng cách `O(nk)`.

## 3. Giải thuật `window_totals` từng bước

- **B1.** Nếu `k <= 0`, phát sinh `ValueError("số đêm phải lớn hơn 0")`.
- **B2.** Gọi `n = len(nightly)`. Nếu `k > n`, trả `[]` ngay.
- **B3.** Tính tổng `k` đêm đầu bằng `sum(nightly[:k])`, lưu vào `total`; khởi tạo `totals = [total]`.
- **B4.** Duyệt `i` từ `k` đến `n-1`. Đêm mới đi vào là `nightly[i]`; đêm cũ rời cửa sổ là `nightly[i-k]`.
- **B5.** Cập nhật `total = total + nightly[i] - nightly[i-k]`, rồi thêm `total` vào `totals`.
- **B6.** Trả `totals`. Danh sách có đúng `n-k+1` tổng.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{ k <= 0? }
    B -- Có --> C[Phát sinh ValueError]
    B -- Không --> D[n = len nightly]
    D --> E{k > n?}
    E -- Có --> F[Trả về danh sách rỗng]
    E -- Không --> G[Tính tổng k đêm đầu]
    G --> H[Khởi tạo totals với total]
    H --> I[i = k]
    I --> J{i < n?}
    J -- Có --> K[total = total + nightly i - nightly i-k]
    K --> L[Thêm total vào totals]
    L --> M[i = i + 1]
    M --> J
    J -- Không --> N[Trả totals]
    C --> O([Kết thúc])
    F --> O
    N --> O
```

## 4. Bảng chạy tay với k = 3

Bảng giá đầu vào:

`nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`

Tổng cửa sổ đầu (ngày 0) là `800 + 800 + 950 = 2550`. Mỗi hàng sau là một lần trượt:

| Ngày nhận phòng mới | Đêm thêm | Đêm bớt | Phép cập nhật | Tổng mới |
|---:|---:|---:|---|---:|
| 1 | 1200 (đêm 3) | 800 (đêm 0) | 2550 + 1200 - 800 | 2950 |
| 2 | 1200 (đêm 4) | 800 (đêm 1) | 2950 + 1200 - 800 | 3350 |
| 3 | 800 (đêm 5) | 950 (đêm 2) | 3350 + 800 - 950 | 3200 |
| 4 | 750 (đêm 6) | 1200 (đêm 3) | 3200 + 750 - 1200 | 2750 |
| 5 | 750 (đêm 7) | 1200 (đêm 4) | 2750 + 750 - 1200 | 2300 |
| 6 | 800 (đêm 8) | 800 (đêm 5) | 2300 + 800 - 800 | 2300 |
| 7 | 950 (đêm 9) | 750 (đêm 6) | 2300 + 950 - 750 | 2500 |

Sau sáu lần trượt đầu, tổng ngày 5 là `2300`. Ngày 6 cũng có tổng `2300`, nhưng ngày 5 sớm hơn nên được chọn.

## 5. Bộ dữ liệu kiểm thử và kết quả

| Dữ liệu đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|
| `nightly` của đề, `k=3`, `budget=2500` | Tổng các cửa sổ: `[2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]`; rẻ nhất `(5, 2300)`; vừa ngân sách `[5,6,7]`. | Đúng hai dòng đề bài: `3 đêm rẻ nhất: nhận ngày 5, tổng 2300`; `Vừa ngân sách 2500: nhận ngày 5, 6, 7`. |
| Cùng bảng, `k=3`, `budget=2000` | Rẻ nhất `(5,2300)`; không có tổng nào `<=2000`. | `3 đêm rẻ nhất: nhận ngày 5, tổng 2300`; `Vừa ngân sách 2000: nhận ngày không có ngày nào`. |
| Cùng bảng, `k=14`, `budget=14000` | Chỉ một cửa sổ, tổng `13150`, ngày 0. | `14 đêm rẻ nhất: nhận ngày 0, tổng 13150`; `Vừa ngân sách 14000: nhận ngày 0`. |
| Cùng bảng, `k=15` | `15 > 14`, không có cửa sổ. | `15 đêm: bảng giá chỉ có 14 đêm`. |
| `nightly=[700,700,700]`, `k=1` | Tổng `[700,700,700]`; ba ngày đồng hạng, chọn `(0,700)`. | `cheapest_stay` trả `(0,700)`; `window_totals` trả `[700,700,700]`. |
| `nightly=[]`, `k=1` hoặc `nightly=[700]`, `k=2` | Không có kỳ nghỉ; tổng `[]`, ngày rẻ nhất `None`, ngày vừa ngân sách `[]`. | Các hàm trả đúng các giá trị trên; báo cáo với bảng rỗng và `k=1` thông báo bảng giá có 0 đêm. |
| Bất kỳ bảng giá nào, `k=0` hoặc `k=-1` | Báo `ValueError` với thông điệp chính xác. | Các hàm phát sinh `ValueError("số đêm phải lớn hơn 0")`. |
| `nightly=[500,300,300,500,300,300]`, `k=2` | Hai cửa sổ rẻ nhất cùng tổng 600 ở ngày 1 và 4; chọn `(1,600)`. | `cheapest_stay` trả `(1,600)`. |

Kết quả chạy thật của bộ test gốc: **6/6 test đạt**. Bộ test đối chiếu ngẫu nhiên thực hiện 300 trường hợp nhỏ với cách tính lại từ đầu; bài test hiệu năng sử dụng 365.000 đêm và `k=90.000` với giới hạn 2 giây.

## 6. Độ phức tạp và số phép cộng

Gọi `n` là số đêm và `k` là kích thước cửa sổ.

- **Tính lại từ đầu:** Có `n-k+1` cửa sổ, mỗi cửa sổ cộng `k` giá. Số số hạng được cộng vào các tổng là `k(n-k+1)`; số phép cộng nhị phân chính xác là `(k-1)(n-k+1)`. Độ phức tạp `O(nk)`.
- **Cửa sổ trượt:** Tính tổng đầu tiên cần `k-1` phép cộng; có `n-k` lần trượt, mỗi lần một phép cộng để thêm đêm mới và một phép trừ để bỏ đêm cũ. Tổng số phép cộng là `(k-1)+(n-k)=n-1`; thêm `n-k` phép trừ. Độ phức tạp `O(n)`, bộ nhớ `O(n)` để lưu danh sách tổng.

Với `n=365.000`, `k=90.000`:

- Tính lại từ đầu: `90.000 × 275.001 = 24.750.090.000` số hạng được cộng vào các tổng; tương đương `(90.000-1) × 275.001 = 24.749.814.999` phép cộng nhị phân nếu mỗi cửa sổ dùng `k-1` phép cộng.
- Cửa sổ trượt: `364.999` phép cộng tổng cộng (89.999 để tạo tổng đầu và 275.000 lần cộng đêm mới), cùng `275.000` phép trừ.

Cửa sổ trượt giảm từ hàng chục tỷ phép cộng xuống khoảng 365 nghìn phép cộng, đáp ứng yêu cầu dữ liệu lớn.
