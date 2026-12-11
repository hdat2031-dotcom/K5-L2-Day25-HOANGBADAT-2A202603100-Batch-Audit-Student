# TK-1 · Lô lo4: Car bị co nhỏ ~0,855× đồng loạt (L-SIZE)

- **Mã:** TK-1
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** 135 box Car của `lo4` có trung vị dài × rộng × cao = 3,540 × 1,486 × 1,274 m, 0/135 (0,0%) nằm trong Bảng 4.3 và E3 = 35,6%; các lô khác có Car 3,99–4,39 × 1,72–1,83 × 1,49–1,56 m và E3 ≤ 1,6%.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo4: L-SIZE`, `batch_rule_size`: `in_table_rate_car = 0.0`, `e3_rate_car = 0.356`); `ket-qua/flags.csv` (E3 của `lo4`: Car 15/28, 18/51, 15/56 theo dải < 15 m, 15–30 m, 30–50 m, tức không phụ thuộc khoảng cách). Cyclist của `lo4` bình thường (in_table 96,7%) và đáy Car vẫn ở −1,70 m, nên chỉ kích thước Car bị co. Lưu ý: bằng chứng hiện chỉ từ script; chưa mở box trên CVAT, chưa có dòng nào trong `audit_log.csv` cho `lo4`.
- **Ví dụ:** `s02f06:p26` (`pp_id=255`, Car 3,02×1,41×1,24 m, cách 9,7 m), `s03f52:p14` (`pp_id=792`, Car 3,72×1,44×1,24 m, 11,0 m), `s04f27:p1` (`pp_id=691`, Car 3,80×1,39×1,21 m, 9,9 m).
- **Tác động:** 135 box Car (toàn bộ Car của lô); nếu Release bản gốc, kích thước Car sai ~14,5% ở cả ba chiều, vượt ngưỡng E3 (> 15%) ở nhiều box.
- **Đề nghị:** Đội model kiểm tra bước tính kích thước/hậu xử lý riêng cho Car ở lô `lo4` (hệ số co ~0,855, nghịch đảo ~1,17).
- **Đã làm:** Chạy `fix_lot.py --class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` (135 box) → `lo4_fixed.json`. Sau sửa: Car 4,142 × 1,739 × 1,491 m, trong Bảng 4.3 = 60,7%, E3 = 0,7%, `batch_report_sau_sua.json` báo `lo4: L-NONE`. Còn lại: chưa xác nhận bằng mắt trên CVAT (Task 70 gốc, Task 76 sau sửa); hệ số 1,17 chọn theo số liệu so với các lô sạch, chưa kiểm trên box thật.
