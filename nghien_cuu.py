from functools import lru_cache

from tach_tu_khoa import make_keywords


def cached_counter(maxsize):
    keywords = tuple(sorted(make_keywords()))

    @lru_cache(maxsize=maxsize)
    def solve(index, text):
        if index == len(text):
            return 1
        total = 0
        for word in keywords:
            if text.startswith(word, index):
                total += solve(index + len(word), text)
        return total

    return solve


def demonstrate_unhashable_argument():
    @lru_cache(maxsize=None)
    def total(values):
        return sum(values)

    try:
        total([1, 2, 3])
    except TypeError as error:
        print("List không dùng trực tiếp làm khóa cache:", error)

    @lru_cache(maxsize=None)
    def total_tuple(values):
        return sum(values)

    print("Sửa bằng tuple:", total_tuple((1, 2, 3)))


def main():
    text = "sacduphong" * 10

    unlimited = cached_counter(None)
    print("Kết quả maxsize=None:", unlimited(0, text))
    print("cache_info maxsize=None:", unlimited.cache_info())

    limited = cached_counter(2)
    print("Kết quả maxsize=2:", limited(0, text))
    print("cache_info maxsize=2:", limited.cache_info())

    demonstrate_unhashable_argument()


if __name__ == "__main__":
    main()
