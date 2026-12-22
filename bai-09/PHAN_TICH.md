# PHÂN TÍCH & THIẾT KẾ — HỆ THỐNG XẾP HẠNG SHOP NỔI BẬT

## 1. Phân tích Input / Output

Quy ước chuẩn hóa: mọi mã đầu vào đều đi qua `code = normalize(code)` trước khi kiểm tra, tra cứu hoặc in thông báo. Điểm hợp lệ là số hữu hạn (`int` hoặc `float`, không phải `bool`, `NaN`, `±inf`) thỏa mãn `0.0 <= rating <= 5.0`.

| Phương thức | Input (kiểu) | Output bình thường | Output khi gặp bẫy / lỗi |
| :--- | :--- | :--- | :--- |
| `add(code, rating)` | `code: str`, `rating: float \| int` | In & trả về `"Đã thêm <CODE>: <rating> sao"` | - Bẫy 1 (mã sai): `"Mã không hợp lệ: <CODE>"`<br>- Bẫy 3 (điểm ngoài `[0, 5]`): `"Điểm không hợp lệ: <rating>"`<br>- Trùng mã: `"Shop đã có: <CODE>"` |
| `update(code, rating)` | `code: str`, `rating: float \| int` | In & trả về `"Đã cập nhật <CODE>: <old> -> <new> sao"` | - Bẫy 3 (điểm ngoài `[0, 5]`, kiểm tra **trước**): `"Điểm không hợp lệ: <rating>"`<br>- Không tồn tại: `"Không có shop <CODE>"` |
| `top(k)` | `k: int` | `list[str]` tối đa `k` dòng dạng `"<hang>. <CODE> <rating> sao"` | - `k <= 0`: `[]`<br>- `k > n`: trả về toàn bộ `n` dòng |
| `rank_of(code)` | `code: str` | `"<CODE> đứng thứ <rank>/<n>"` | - Bẫy 1 / không có shop: `"Không có shop <CODE>"` |

---

## 2. Thiết kế cấu trúc dữ liệu & hàm so sánh

### Cấu trúc lưu trữ
- `board: list[tuple[float, str]]` — danh sách đã xếp giảm dần theo quy tắc xếp hạng (bất biến: luôn đúng thứ tự sau mỗi thao tác).
- `ratings: dict[str, float]` — ánh xạ `code -> rating` để kiểm tra "shop đã có" và lấy điểm cũ trong $O(1)$ mà không cần quét toàn bộ `board`.

### Hàm so sánh `comes_before(a, b)`
- **Bằng lời:** Cặp `a = (rating_a, code_a)` đứng trước cặp `b = (rating_b, code_b)` nếu `rating_a > rating_b`; khi `rating_a == rating_b`, shop có `code_a < code_b` (so sánh chuỗi theo thứ tự từ điển) đứng trước.
- **Mã giả:**
  ```text
  FUNCTION comes_before(a, b):
      IF a.rating != b.rating:
          RETURN a.rating > b.rating
      RETURN a.code < b.code
3. Giải thuật update(code, rating) & lý do gỡ trước khi chènCác bước thực hiệnB1. Chuẩn hóa code = normalize(code).B2. Kiểm tra rating có hợp lệ (0 <= rating <= 5, hữu hạn). Nếu sai, trả về "Điểm không hợp lệ: <rating>".B3. Tra old_rating = ratings.get(code). Nếu không có, trả về "Không có shop <code>".B4. Gỡ phần tử cũ (old_rating, code) khỏi board (tìm vị trí và dịch trái các phần tử sau nó).B5. Tạo mục mới entry = (float(rating), code), cập nhật ratings[code] = entry[0].B6. Chèn entry vào đúng vị trí theo kiểu 1 lượt Insertion sort (nới rộng 1 ô, dịch phải các phần tử đứng sau entry theo comes_before, rồi gán vào vị trí tìm được).B7. Trả về "Đã cập nhật <code>: <old_rating> -> <rating> sao".Lưu đồ giải thuật updateflowchart TD
    A[B1: code = normalize code] --> B{B2: rating hop le 0..5?}
    B -- Khong --> C[Tra ve Diem khong hop le]
    B -- Co --> D{B3: code co trong ratings?}
    D -- Khong --> E[Tra ve Khong co shop code]
    D -- Co --> F[B4: Go old_rating, code khoi board]
    F --> G[B5: Cap nhat ratings code = rating]
    G --> H[B6: Chen entry bang 1 luot Insertion sort]
    H --> I[B7: Tra ve Da cap nhat]
Vì sao phải bỏ shop khỏi bảng trước khi chèn lại?Tránh trùng lặp (Bẫy 4): Nếu chèn bản ghi mới mà không gỡ bản ghi cũ, shop sẽ xuất hiện 2 lần và làm sai lệch tổng số shop n.Giữ đúng bất biến khi dịch chuyển: Điểm cũ có thể nằm ở cuối bảng (nhảy lên đầu) hoặc đầu bảng (rơi xuống cuối). Gỡ trước giúp thao tác dịch chuyển chỉ xử lý đúng n - 1 phần tử còn lại, không bị vướng chính phần tử cũ ở giữa khoảng dịch.4. Chạy tay 7 lệnh add của kịch bản#Lệnh addKết quảTrạng thái board sau lệnh (nếu thành công)1add("SL101", 4.6)Đã thêm SL101: 4.6 sao[(4.6, "SL101")]2add("SL102", 4.9)Đã thêm SL102: 4.9 sao[(4.9, "SL102"), (4.6, "SL101")]3add("SL103", 4.6)Đã thêm SL103: 4.6 sao[(4.9, "SL102"), (4.6, "SL101"), (4.6, "SL103")]4add("SL1A4", 4.5)Mã không hợp lệ: SL1A4Không đổi5add("SL104", 5.3)Điểm không hợp lệ: 5.3Không đổi6add("SL101", 4.8)Shop đã có: SL101Không đổi7add("SL105", 3.8)Đã thêm SL105: 3.8 sao[(4.9, "SL102"), (4.6, "SL101"), (4.6, "SL103"), (3.8, "SL105")]5. Bộ dữ liệu thử (phủ đủ 5 bẫy)BẫyĐầu vàoKết quả mong đợi (tính tay)Kết quả chạy thậtBẫy 1add(" sl10 ", 4.0), rank_of("sl1a4")Mã không hợp lệ: SL10, Không có shop SL1A4KhớpBẫy 2add SL109, SL101, SL105 cùng 4.6Thứ tự: SL101, SL105, SL109KhớpBẫy 3add("SL200", -0.1), update("SL101", 7)Điểm không hợp lệ: -0.1, Điểm không hợp lệ: 7KhớpBẫy 4update("SL105", 4.95) rồi rank_of("SL105")SL105 đứng thứ 1/4, không trùngKhớpBẫy 51.000 shop + 2.000 updateHoàn thành < 3s, bảng đúng thứ tựKhớpBiên toptop(0), top(99)[], toàn bộ bảngKhớp6. Độ phức tạp (theo số shop n)Thao tácThời gian (trung bình / tệ nhất)Bộ nhớ phụLý doadd$O(n)$$O(1)$Tra dict $O(1)$, dịch phải tìm chỗ chèn trên board tối đa $O(n)$update$O(n)$$O(1)$Tra dict $O(1)$, gỡ + dịch chèn lại trên board tối đa $O(n)$top(k)$O(\min(k, n))$$O(k)$Duyệt trực tiếp k phần tử đầu của boardrank_of$O(n)$$O(1)$Quét tuyến tính board để tìm vị trí của codeSo với xếp lại cả bảng bằng Insertion sort sau mỗi update:Xếp lại toàn bộ có chi phí $O(n^2)$ mỗi lần cập nhật; với 1.000 shop và 2.000 lần cập nhật, tổng số phép dịch lớn hơn nhiều.Cách giữ board đã xếp và chỉ 1 lượt chèn tránh quét lại toàn bộ khi điểm ít đổi, đồng thời ratings giúp kiểm tra tồn tại $O(1)$.
