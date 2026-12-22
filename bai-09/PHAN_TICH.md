# Phân tích và thiết kế bảng xếp hạng shop

## 1. Đầu vào và đầu ra

Mọi mã đều qua `normalize` để bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. Điểm hợp lệ thuộc đoạn [0, 5].

| Phương thức | Đầu vào | Kết quả hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| add | code (str), rating (int hoặc float) | Chuỗi `Đã thêm SL101: 4.6 sao` | Lần lượt kiểm tra mã, điểm và trùng mã. Trả về `Mã không hợp lệ: SL10`, `Điểm không hợp lệ: -1` hoặc `Shop đã có: SL101`. Bảng giữ nguyên khi lỗi. |
| update | code (str), rating (int hoặc float) | Chuỗi `Đã cập nhật SL105: 3.8 -> 4.95 sao`. Số shop giữ nguyên. | Ưu tiên `Điểm không hợp lệ: 7` trước `Không có shop SL999`. Cả hai lỗi đều giữ nguyên bảng. |
| top | k (int) | list[str] gồm tối đa k dòng như `1. SL102 4.9 sao` | Bảng rỗng hoặc k ≤ 0 trả về []. Nếu k > n thì lấy cả bảng. Cùng điểm thì mã nhỏ hơn đứng trước. |
| rank_of | code (str) | Chuỗi `SL103 đứng thứ 2/4`, hạng tính từ 1 | Mã chưa có hoặc sai định dạng trả về thông báo như `Không có shop SL777`. |

## 2. Dữ liệu và quy tắc so sánh

Danh sách `codes` lưu mỗi mã đúng một lần theo thứ hạng. Từ điển `ratings` ánh xạ mã sang điểm để tra điểm và phát hiện trùng mã trong O(1) trung bình. Khi hai shop bằng điểm, dùng thứ tự chuỗi của mã để phân hạng.

```text
đứng_trước(a, b):
    nếu a.điểm khác b.điểm:
        trả về a.điểm > b.điểm
    trả về a.mã < b.mã
```

## 3. Cập nhật điểm

1. **B1.** Chuẩn hóa mã và kiểm tra điểm. Nếu điểm ngoài đoạn [0, 5], trả về lỗi.
2. **B2.** Tra mã trong từ điển. Nếu thiếu, trả về thông báo không có shop.
3. **B3.** Lưu điểm cũ rồi bỏ mã khỏi danh sách. Các shop còn lại vẫn đúng thứ tự. Nếu bỏ qua bước này, lần chèn tiếp theo sẽ tạo hai hạng cho cùng một shop.
4. **B4.** Ghi điểm mới và thêm một ô cuối danh sách. Dịch từng mã đứng sau shop mới về bên phải, bắt đầu từ cuối bảng.
5. **B5.** Ghi mã vào ô trống và trả thông báo gồm điểm cũ và mới.

```mermaid
flowchart TD
    A[Chuẩn hóa mã] --> B{Điểm hợp lệ?}
    B -- Không --> C[Trả lỗi điểm]
    B -- Có --> D{Đã có mã?}
    D -- Không --> E[Trả thông báo thiếu shop]
    D -- Có --> F[Lưu điểm cũ và bỏ mã khỏi bảng]
    F --> G[Ghi điểm mới và tạo ô cuối]
    G --> H{Còn mã bên trái cần dịch?}
    H -- Có --> I[Dịch mã sang phải và lùi một ô]
    I --> H
    H -- Không --> J[Ghi mã và trả thông báo cập nhật]
```

## 4. Chạy tay bảy lệnh add

Trong cột cuối, mỗi số là phần sau tiền tố SL, theo thứ tự từ hạng nhất.

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| add("SL101", 4.6) | Đã thêm SL101: 4.6 sao | 101 |
| add("SL102", 4.9) | Đã thêm SL102: 4.9 sao | 102, 101 |
| add(" sl103 ", 4.6) | Đã thêm SL103: 4.6 sao | 102, 101, 103 |
| add("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | 102, 101, 103 |
| add("SL104", 5.3) | Điểm không hợp lệ: 5.3 | 102, 101, 103 |
| add("SL101", 3.0) | Shop đã có: SL101 | 102, 101, 103 |
| add("SL105", 3.8) | Đã thêm SL105: 3.8 sao | 102, 101, 103, 105 |

## 5. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Kết quả chạy thật |
|---|---|---|
| Đã có SL101, thêm " sl101 " | Shop đã có: SL101 | Shop đã có: SL101 |
| Thêm SL1A4 với 4.0 | Mã không hợp lệ: SL1A4 | Mã không hợp lệ: SL1A4 |
| Thêm SL109, SL101, SL105 cùng 4.6 | 101, 105, 109 | 101, 105, 109 |
| Thêm SL105 với -1 | Điểm không hợp lệ: -1 | Điểm không hợp lệ: -1 |
| Cập nhật SL101 thành 7 | Điểm không hợp lệ: 7 | Điểm không hợp lệ: 7 |
| Trong bảng mẫu, tăng SL105 lên 4.95 | SL105 đứng thứ 1/4 | SL105 đứng thứ 1/4 |
| Bảng mẫu sau cập nhật, gọi top(0) và đếm top(10) | [] và 4 | [] và 4 |
| 1.000 shop, 2.000 cập nhật, seed 9 | Dưới 3 giây, đúng top 5 và đủ 1.000 shop | Đạt cả ba điều kiện, pytest đo 0,59 giây cho ca thử |

## 6. Độ phức tạp

Gọi n là số shop và m là số dòng thực trả về. Giả sử mã có độ dài cố định và tra từ điển mất O(1) trung bình. Hai cấu trúc lưu bảng chiếm O(n).

| Phương thức | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| add | O(n) | O(1) | Dịch tối đa n mã khi chèn đầu bảng. |
| update | O(n) | O(1) | Tìm, xóa và chèn lại đều tốn tối đa O(n). |
| top | O(m + 1) | O(1) ngoài O(m) kết quả | Chỉ duyệt các hạng cần in. |
| rank_of | O(n) | O(1) | Tìm chỉ số mã trong danh sách. |

Insertion sort trên bảng bất kỳ có thể mất O(n²). Khi chỉ một điểm thay đổi, số cặp sai thứ tự tối đa là n − 1 nên chạy lại Insertion sort cũng chỉ mất O(n), nhưng vẫn phải xét toàn bộ các lượt chèn. Cách trên chỉ chèn lại shop vừa đổi điểm.
