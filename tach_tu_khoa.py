import re


def make_keywords():
    return {
        "sac", "du", "phong", "sacdu", "duphong",
        "dien", "thoai", "may", "tinh", "laptop",
        "man", "hinh", "ban", "phim", "chuot",
        "tai", "nghe", "loa",
    }


def normalize(text):
    return "".join(text.lower().split())


def count_slow(text, keywords):
    if text == "":
        return 1

    total = 0
    for end in range(1, len(text) + 1):
        if text[:end] in keywords:
            total += count_slow(text[end:], keywords)
    return total


def count_fast(text, keywords):
    """Đếm số cách tách bằng quy hoạch động, không lặp lại bài toán con."""
    n = len(text)
    dp = [0] * (n + 1)
    dp[n] = 1

    words = set(keywords)
    max_length = max((len(word) for word in words), default=0)

    for start in range(n - 1, -1, -1):
        limit = min(n, start + max_length)
        for end in range(start + 1, limit + 1):
            if text[start:end] in words:
                dp[start] += dp[end]

    return dp[0]


def best_split(text, keywords):
    """Trả về cách tách ít từ nhất; hòa thì chọn danh sách từ nhỏ nhất từ điển."""
    n = len(text)
    best = [None] * (n + 1)
    best[n] = ()

    words = set(keywords)
    max_length = max((len(word) for word in words), default=0)

    for start in range(n - 1, -1, -1):
        candidates = []
        limit = min(n, start + max_length)
        for end in range(start + 1, limit + 1):
            word = text[start:end]
            if word in words and best[end] is not None:
                candidates.append((word,) + best[end])
        if candidates:
            best[start] = min(candidates, key=lambda parts: (len(parts), parts))

    return list(best[0]) if best[0] is not None else None


def is_valid_keyword(word):
    return re.fullmatch(r"[a-z]{2,20}", word) is not None
