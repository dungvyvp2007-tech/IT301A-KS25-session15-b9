"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        self.codes = []
        self.ratings = {}

    def _place(self, code, rating):
        self.ratings[code] = rating
        i = len(self.codes)
        self.codes.append(code)
        # Một lượt chèn dịch tối đa n mã sang phải.
        while i > 0:
            prev = self.codes[i - 1]
            score = self.ratings[prev]
            if score > rating or (score == rating and prev < code):
                break
            self.codes[i] = prev
            i -= 1
        self.codes[i] = code

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        if not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        if code in self.ratings:  # Tra bảng băm trung bình O(1).
            return f"Shop đã có: {code}"
        self._place(code, rating)
        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)
        if not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        if code not in self.ratings:
            return f"Không có shop {code}"
        old_rating = self.ratings[code]
        self.codes.remove(code)  # Tìm và dịch các mã phía sau mất O(n).
        self._place(code, rating)
        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        lines = []
        for i in range(min(k, len(self.codes))):
            code = self.codes[i]
            lines.append(f"{i + 1}. {code} {self.ratings[code]} sao")
        return lines

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)
        if code not in self.ratings:
            return f"Không có shop {code}"
        rank = self.codes.index(code) + 1  # Tìm tuyến tính O(n).
        return f"{code} đứng thứ {rank}/{len(self.codes)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
