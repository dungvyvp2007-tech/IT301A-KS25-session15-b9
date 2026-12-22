PHAN TICH & THIET KE - HE THONG XEP HANG SHOP NOI BAT (SellerRanking)

1. PHAN TICH INPUT / OUTPUT
Quy uoc chung: moi ma dau vao qua code = normalize(code) truoc khi kiem tra, tra cuu hoac in thong bao.
Diem hop le: int hoac float (khong phai bool), huu han, 0.0 <= rating <= 5.0.

- add(code, rating) -> str
  + Thuong: "Da them <CODE>: <rating> sao"
  + Bay 1 (ma sai): "Ma khong hop le: <CODE>"
  + Bay 3 (diem ngoai [0, 5]): "Diem khong hop le: <rating>"
  + Trung ma: "Shop da co: <CODE>"

- update(code, rating) -> str
  + Kiem tra diem TRUOC, roi moi tra shop.
  + Thuong: "Da cap nhat <CODE>: <old> -> <new> sao"
  + Bay 3 (diem ngoai [0, 5]): "Diem khong hop le: <rating>"
  + Khong co: "Khong co shop <CODE>"

- top(k) -> list[str]
  + Thuong: toi da k dong dang "<hang>. <CODE> <rating> sao"
  + k <= 0: []
  + k > n: toan bo n dong

- rank_of(code) -> str
  + Thuong: "<CODE> dung thu <rank>/<n>"
  + Khong co / ma sai: "Khong co shop <CODE>"

2. THIET KE CAU TRUC DU LIEU & HAM SO SANH
- _board: list[tuple[float, str]] — danh sach da xep giam dan theo quy tac xep hang.
- _ratings: dict[str, float] — anh xa code -> rating de kiem tra ton tai va lay diem cu trong O(1).

Ham so sanh _comes_before(a, b):
- Loi: cap a = (rating_a, code_a) dung truoc b = (rating_b, code_b) neu rating_a > rating_b;
  neu rating_a == rating_b thi code_a < code_b (so sanh chuoi).
- Ma gia:
  FUNCTION comes_before(a, b):
      IF a.rating != b.rating:
          RETURN a.rating > b.rating
      RETURN a.code < b.code

3. GIAI THUAT update(code, rating) & LUU DO
B1. norm_code = normalize(code)
B2. Neu rating khong hop le -> tra ve "Diem khong hop le: <rating>"
B3. Neu norm_code khong co trong _ratings -> tra ve "Khong co shop <norm_code>"
B4. Lay old_rating = _ratings[norm_code], go (old_rating, norm_code) khoi _board (dich trai cac phan tu sau)
B5. Cap nhat _ratings[norm_code] = float(rating)
B6. Chen (float(rating), norm_code) vao _board bang 1 luot Insertion sort (noi rong cuoi, dich phai theo _comes_before)
B7. Tra ve "Da cap nhat <norm_code>: <old_rating> -> <rating> sao"

Luu do (plaintext):
[Bat dau] -> [B1: chuan hoa code] -> [B2: rating hop le?]
  --Khong--> [Tra ve Diem khong hop le]
  --Co-----> [B3: co trong _ratings?]
               --Khong--> [Tra ve Khong co shop]
               --Co-----> [B4: go muc cu] -> [B5: doi _ratings] -> [B6: chen 1 luot Insertion sort] -> [B7: tra ve]

Vi sao phai go truoc khi chen lai?
- Tranh trung lap (Bay 4): shop khong bi xuat hien 2 lan, giu nguyen tong so shop n.
- Giu bat bien dich chuyen: chi xu ly n - 1 phan tu con lai, khong bi vuong muc cu khi diem nhay tu cuoi len dau hoac nguoc lai.

4. CHAY TAY 7 LENH add CUA KICH BAN
1. add("SL101", 4.6)   -> Da them SL101: 4.6 sao | [(4.6, "SL101")]
2. add("SL102", 4.9)   -> Da them SL102: 4.9 sao | [(4.9, "SL102"), (4.6, "SL101")]
3. add(" sl103 ", 4.6)-> Da them SL103: 4.6 sao | [(4.9, "SL102"), (4.6, "SL101"), (4.6, "SL103")]
4. add("SL1A4", 4.0)   -> Ma khong hop le: SL1A4 | khong doi
5. add("SL104", 5.3)   -> Diem khong hop le: 5.3 | khong doi
6. add("SL101", 3.0)   -> Shop da co: SL101 | khong doi
7. add("SL105", 3.8)   -> Da them SL105: 3.8 sao | [(4.9, "SL102"), (4.6, "SL101"), (4.6, "SL103"), (3.8, "SL105")]

5. BO DU LIEU THU (PHU DU 5 BAY)
- Bay 1: add(" sl10 ", 4.0) -> ky vong: "Ma khong hop le: SL10" | thuc te: khop
- Bay 2: add SL109, SL101, SL105 cung 4.6 -> ky vong: SL101, SL105, SL109 | thuc te: khop
- Bay 3: add("SL200", -0.1), update("SL101", 7) -> ky vong: "Diem khong hop le: ..." | thuc te: khop
- Bay 4: update("SL105", 4.95) -> ky vong: SL105 dung thu 1/4, khong trung | thuc te: khop
- Bay 5: 1.000 shop + 2.000 update -> ky vong: < 3s, dung thu tu | thuc te: khop

6. DO PHUC TAP (theo so shop n)
- add: thoi gian O(n), bo nho phu O(1) (tra dict O(1), dich chen tren _board O(n))
- update: thoi gian O(n), bo nho phu O(1) (go + dich chen tren _board O(n))
- top(k): thoi gian O(min(k, n)), bo nho phu O(k)
- rank_of: thoi gian O(n), bo nho phu O(1)
So voi xep lai ca bang bang Insertion sort sau moi update (O(n^2) moi lan): giu _board da xep va chen 1 luot giam chi phi quet toan bo bang.
