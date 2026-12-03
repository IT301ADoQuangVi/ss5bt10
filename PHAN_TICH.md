# PHÂN TÍCH BÀI 10: TỐI ƯU TÁCH CHUỖI TÌM KIẾM

## 1. Đầu vào và đầu ra

| Chức năng | Đầu vào | Đầu ra |
|---|---|---|
| Tách chuỗi | Chuỗi người dùng nhập; từ điển từ khóa | Số cách tách và gợi ý ít từ nhất; hoặc thông báo không tách được |
| Thêm từ khóa | Một từ gồm 2-20 ký tự `a-z` | Thông báo thêm thành công, trùng lặp hoặc không hợp lệ |
| Xem từ điển | Không có | Các từ khóa được sắp xếp alphabet |
| Benchmark | Từ điển mặc định | Thời gian `count_slow` và `count_fast` với 6, 8, 10 lần lặp |

Chuỗi tìm kiếm được chuẩn hóa bằng cách chuyển chữ thường và bỏ khoảng trắng. Từ khóa mới chỉ chấp nhận chữ thường `a-z`, độ dài từ 2 đến 20 và không được trùng.

## 2. Luồng xử lý

1. Khởi tạo từ điển.
2. Hiển thị menu cho đến khi người dùng chọn thoát.
3. Với chức năng tách: chuẩn hóa chuỗi, đếm số cách, tìm gợi ý tốt nhất rồi in kết quả.
4. Với chức năng thêm: kiểm tra định dạng và trùng lặp trước khi cập nhật set.
5. Với chức năng xem: sắp xếp từ khóa trước khi in.
6. Với benchmark: chạy hai thuật toán trên cùng dữ liệu và so sánh kết quả.

## 3. Thuật toán đệ quy chậm

`count_slow(text, keywords)` thử mọi tiền tố của chuỗi. Nếu tiền tố nằm trong từ điển, hàm gọi đệ quy với phần còn lại. Chuỗi rỗng có đúng một cách tách: không chọn thêm từ nào.

Ví dụ với `sacduphong`, từ điển có ba cách tách trong một khối:

- `sac | du | phong`
- `sacdu | phong`
- `sac | duphong`

Cây lời gọi có thể mô tả rút gọn:

```text
count_slow(sacduphong)
├── count_slow(duphong)       # chọn sac
│   ├── count_slow(phong)     # chọn du
│   │   └── count_slow("")
│   └── count_slow("")       # chọn duphong
└── count_slow(phong)         # chọn sacdu
    └── count_slow("")
```

Ở đây các nhánh có phần hậu tố giống nhau nhưng vẫn tính lại. Với `sacduphong` lặp `k` lần, mỗi khối tạo ba lựa chọn độc lập, nên số cách là `3^k`. Cây đệ quy có số lá tăng theo hàm mũ, do đó thời gian xấu nhất là O(3^k) trên dữ liệu này. Tổng quát, số lời gọi phụ thuộc số cách phân đoạn hợp lệ và có thể tăng theo hàm mũ theo độ dài chuỗi.

## 4. Thiết kế tối ưu `count_fast`

Dùng quy hoạch động từ phải sang trái. Gọi `dp[i]` là số cách tách hậu tố bắt đầu tại vị trí `i`.

- `dp[n] = 1`: hậu tố rỗng có một cách hoàn tất.
- Với mỗi vị trí `i`, thử các đoạn `text[i:j]` có trong từ điển.
- Nếu đoạn đó hợp lệ, cộng `dp[j]` vào `dp[i]`.
- Kết quả là `dp[0]`.

Mỗi trạng thái được tính đúng một lần, vì vậy các hậu tố trùng lặp không bị giải lại. Với `n` là độ dài chuỗi và `m` là số từ khóa, cài đặt hiện tại thử tối đa `L` độ dài từ tại mỗi vị trí, trong đó `L` là độ dài từ khóa lớn nhất. Tra cứu set trung bình O(1), nên thời gian O(nL), bộ nhớ O(n + m). Nếu xem `L` bị chặn bởi độ dài từ khóa tối đa, thời gian gần tuyến tính theo `n`.

## 5. Thiết kế `best_split`

`best[i]` lưu bộ từ tốt nhất để tách hậu tố bắt đầu ở `i`; `None` nghĩa là không thể tách. Từ vị trí cuối đi ngược lên đầu, ghép mỗi từ hợp lệ với lời giải của phần đuôi. Chọn ứng viên theo khóa `(số lượng từ, tuple các từ)`. Vì vậy ưu tiên ít từ nhất; nếu hòa, tuple được so sánh từ điển.

Với `abab` và từ điển `{ab, a, b, ba, aba, bab}`, các cách hai từ gồm `a bab`, `ab ab`, `aba b`. So sánh từ điển chọn `a bab`.

Độ phức tạp của `best_split` là O(nL) phép thử đoạn; bộ nhớ O(n) trạng thái, chưa tính tổng độ dài các tuple được tạo trong quá trình ghép. Có thể tối ưu thêm bằng cấu trúc trie hoặc lưu liên kết lựa chọn thay vì sao chép tuple, nhưng không cần thiết cho giới hạn bài này.

## 6. Kiểm thử biên

- So sánh `count_fast` với `count_slow` trên 100 chuỗi ngẫu nhiên với từ điển có tiền tố chồng lấn.
- Chuỗi không thể tách phải trả về số cách 0 và gợi ý `None`.
- Chuỗi `sacduphong` lặp 30 lần có kết quả `3^30`; thuật toán nhanh phải hoàn thành dưới 1 giây trên máy chạy kiểm thử.
- Trường hợp hòa `abab` phải trả về `['a', 'bab']`.
- Kiểm tra chuẩn hóa, định dạng từ khóa, lựa chọn menu sai và luồng CLI qua subprocess.

Chạy toàn bộ kiểm thử:

```bash
python kiem_tra.py
```

## 7. Nghiên cứu `functools.lru_cache`

`lru_cache` lưu kết quả lời gọi hàm theo bộ đối số đã băm. `cache_info()` trả về `hits`, `misses`, `maxsize`, `currsize`. `maxsize=None` giữ toàn bộ mục cache; giới hạn nhỏ như `maxsize=2` khiến các mục ít được dùng gần đây bị loại bỏ và có thể phải tính lại.

Đối số phải hashable. `tuple` có thể dùng làm khóa nếu các phần tử bên trong hashable; `list` không hashable nên truyền list vào hàm có `lru_cache` sẽ phát sinh `TypeError`. Chuyển list thành tuple trước khi gọi là cách khắc phục trong ví dụ `nghien_cuu.py`.

Chạy nghiên cứu:

```bash
python nghien_cuu.py
```

Tài liệu tham khảo: [Python functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache).

## 8. Đo đạc trên môi trường chạy hiện tại

Lệnh benchmark đã chạy bằng Python 3 trên môi trường thực thi hiện tại. Thời gian có thể thay đổi theo CPU, phiên bản Python và tải hệ thống.

| Số lần lặp | count_slow (giây) | count_fast (giây) | Số cách |
|---:|---:|---:|---:|
| 6 | 0.001663 | 0.000047 | 729 |
| 8 | 0.010647 | 0.000050 | 6,561 |
| 10 | 0.099369 | 0.000091 | 59,049 |

Kết quả hai thuật toán khớp nhau. Khi số lần lặp tăng thêm 2, thời gian của cách đệ quy tăng mạnh do số nhánh tăng theo lũy thừa; quy hoạch động chỉ tính mỗi vị trí một lần.

Chạy lại benchmark trên máy cá nhân bằng cách chạy `python main.py` và chọn chức năng 4.
