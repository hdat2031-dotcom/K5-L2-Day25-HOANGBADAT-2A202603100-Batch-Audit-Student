# TK-1 · Lô lo4: Car bị co nhỏ ~0,855× đồng loạt (L-SIZE)

- **Mã:** TK-1
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** 135 box Car của `lo4` có trung vị dài × rộng × cao = 3,540 × 1,486 × 1,274 m, 0/135 (0,0%) nằm trong Bảng 4.3 và E3 = 35,6%; các lô khác có Car 3,99–4,39 × 1,72–1,83 × 1,49–1,56 m và E3 ≤ 1,6%.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo4: L-SIZE`, `batch_rule_size`: `in_table_rate_car = 0.0`, `e3_rate_car = 0.356`); `ket-qua/flags.csv` (E3 của `lo4`: Car 15/28, 18/51, 15/56 theo dải < 15 m, 15–30 m, 30–50 m, tức không phụ thuộc khoảng cách). Cyclist của `lo4` bình thường (in_table 96,7%) và đáy Car vẫn ở −1,70 m, nên chỉ kích thước Car bị co. `ket-qua/audit_log.csv` (`P3`, Vòng 2–3, `opened=Y`, `5` lượt): khi mở trên Task 70, `s02f06:p26` (`pp_id=255`, `sc=0.321`) là box ma lẻ `E6`; `P3` kiểm 2 xe Car thật (`pp_id=792` `315 pts sc=0.814`, `pp_id=691` `310 pts sc=0.659`) xác nhận khung bị co ~0,85× nhưng đáy chạm đất (`L-SIZE`), và sau sửa soi 2 box trên Task 76 (`pp_id=405` `2489 pts`, `pp_id=638` `1273 pts`) đều ôm khít thân xe và chạm đất.
- **Ví dụ:** `s03f52:p14` (`pp_id=792`, Car thật 3,72×1,44×1,24 m, 315 pts), `s04f27:p1` (`pp_id=691`, Car thật 3,80×1,39×1,21 m, 310 pts); xác minh sau sửa `s04f27:p7` (`pp_id=405`) & `s03f52:p31` (`pp_id=638`).
- **Tác động:** 135 box Car (toàn bộ Car của lô); nếu Release bản gốc, kích thước Car sai ~14,5% ở cả ba chiều, vượt ngưỡng E3 (> 15%) ở nhiều box.
- **Đề nghị:** Đội model kiểm tra bước tính kích thước/hậu xử lý riêng cho Car ở lô `lo4` (hệ số co ~0,855, nghịch đảo ~1,17), đồng thời giảm box ma / box thừa điểm thấp (`pp_id=255`).
- **Đã làm:** Chạy `fix_lot.py --class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` (135 box) → `lo4_fixed.json`. Sau sửa: Car 4,142 × 1,739 × 1,491 m, trong Bảng 4.3 = 60,7%, E3 = 0,7%, `batch_report_sau_sua.json` báo `lo4: L-NONE`. `P3` đã xác minh mắt Vòng 3 trên CVAT Task 76 (`s04f27:p7 pp_id=405`, `s03f52:p31 pp_id=638`): khung ôm khít xe và đáy chạm đất; chỉ còn box ma lẻ của model.
