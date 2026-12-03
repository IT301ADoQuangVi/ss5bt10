from time import perf_counter

from tach_tu_khoa import (
    best_split,
    count_fast,
    count_slow,
    is_valid_keyword,
    make_keywords,
    normalize,
)


def split_query(keywords):
    raw = input("Nhập chuỗi tìm kiếm: ")
    query = normalize(raw)
    ways = count_fast(query, keywords)
    suggestion = best_split(query, keywords)

    if ways == 0:
        print("Không tách được: có đoạn chưa có trong từ điển.")
    else:
        print(f"Có {ways} cách tách. Gợi ý: {' '.join(suggestion)}")


def add_keyword(keywords):
    word = input("Nhập từ khóa mới (2-20 chữ cái a-z): ").strip()
    if not is_valid_keyword(word):
        print("Từ khóa không hợp lệ: chỉ dùng 2-20 chữ cái a-z.")
    elif word in keywords:
        print("Từ khóa đã tồn tại trong từ điển.")
    else:
        keywords.add(word)
        print(f"Đã thêm từ khóa: {word}")


def show_keywords(keywords):
    print("Từ điển từ khóa:")
    for word in sorted(keywords):
        print(word)


def benchmark(keywords):
    print("Benchmark chuỗi 'sacduphong' lặp 6, 8, 10 lần:")
    print(f"{'Số lần':<10}{'count_slow (s)':<20}{'count_fast (s)':<20}{'Số cách':<15}")
    for repeat in (6, 8, 10):
        query = "sacduphong" * repeat

        start = perf_counter()
        slow_count = count_slow(query, keywords)
        slow_time = perf_counter() - start

        start = perf_counter()
        fast_count = count_fast(query, keywords)
        fast_time = perf_counter() - start

        print(f"{repeat:<10}{slow_time:<20.6f}{fast_time:<20.6f}{fast_count:<15}")
        if slow_count != fast_count:
            print("Cảnh báo: kết quả hai thuật toán không khớp.")


def main():
    keywords = make_keywords()
    while True:
        print("\n===== ĐIỆN MÁY XANH - TÌM KIẾM TỪ KHÓA =====")
        print("1. Tách chuỗi tìm kiếm")
        print("2. Thêm từ khóa")
        print("3. Xem từ điển")
        print("4. So sánh tốc độ")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            split_query(keywords)
        elif choice == "2":
            add_keyword(keywords)
        elif choice == "3":
            show_keywords(keywords)
        elif choice == "4":
            benchmark(keywords)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
