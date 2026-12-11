# TK-2 · Lô lo1: toàn lô lệch ngang ~(-0,38; +0,36) m (L-XY)

- **Mã:** TK-2
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Khi dịch thử toàn bộ box `lo1` theo (dx, dy) ≈ (−0,375; +0,325) m, số điểm LiDAR nằm trong box tăng +44,6% ở Car (25.086 → 36.281) và +72,3% ở Cyclist (5.164 → 8.895); ở các lô khác mức tăng tối đa khi dịch thử chỉ 0,0–20,7%.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo1: L-XY`, `batch_rule_xy`: `pts_gain_pct_car = 0.446`, `pts_gain_pct_cyclist = 0.723`, `best_dx_car = -0.4`, `best_dy_car = 0.3`); tìm lưới mịn bước 0,025 m cho Car tại (−0,375; +0,325), Cyclist tại (−0,400; +0,350). `ket-qua/audit_log.csv` (`5` lượt: `P1` Vòng 2 + `P3` Vòng 3): `P1` soi 3 box BEV trên Task 67 (`pp_id` 64, 72, 823) thấy cụm điểm thân xe trượt lệch ra khỏi khung box; `P3` soi Vòng 3 trên Task 74 (`s01f29:p33 pp_id=978` `1760 pts`, `s03f49:p1 pp_id=49` `1022 pts`) xác nhận góc BEV khung ôm gọn cụm điểm. Ngoài ra `P2` có đối chiếu thêm trên máy cá nhân (`local/`, `69` box còn lại sau lọc tay); nhóm thống nhất giữ `ket-qua/lo1_fixed.json` (`220` box sửa đồng loạt cả lô) làm bản cuối để rút QC và nộp.
- **Ví dụ:** `s04f15:p1` (`pp_id=64`, Car 6,5 m: điểm trong box 894 → 2788 khi dịch thử), `s04f15:p22` (`pp_id=72`, Car 14,5 m: 200 → 925), `s03f49:p7` (`pp_id=823`, Cyclist 7,9 m: 158 → 448); sau sửa `s01f29:p33` (`pp_id=978`) & `s03f49:p1` (`pp_id=49`).
- **Tác động:** 220 box (Car 141, Cyclist 69, Pedestrian 9) lệch ~0,5 m trên mặt bằng; vượt ngưỡng E7 (tâm lệch > 0,3 m) và làm box ôm lệch vật thể.
- **Đề nghị:** Đội model/pipeline kiểm tra lại calibration ngoại tham số (dịch x, y) giữa LiDAR và hệ tọa độ pre-label cho lô `lo1`, đồng thời lọc giảm box ma.
- **Đã làm:** Chạy `fix_lot.py --dx -0.38 --dy 0.36` (220 box) → `lo1_fixed.json`. Sau sửa: Car 36.269 điểm, Cyclist 8.915 điểm, dịch thử không còn cải thiện (`shift_xy = 0.0`), E6 Car giảm 8,5% → 3,5%; `batch_report_sau_sua.json` báo `lo1: L-NONE`. `P3` đã xác minh mắt Vòng 3 trên CVAT Task 74 (`pp_id=978`, `pp_id=49`): góc BEV khung ôm gọn cụm điểm, chỉ còn box ma lẻ của model.
