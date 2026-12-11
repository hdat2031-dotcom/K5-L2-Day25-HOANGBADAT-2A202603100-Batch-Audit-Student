# TK-2 · Lô lo1: toàn lô lệch ngang ~(-0,38; +0,36) m (L-XY)

- **Mã:** TK-2
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Khi dịch thử toàn bộ box `lo1` theo (dx, dy) ≈ (−0,375; +0,325) m, số điểm LiDAR nằm trong box tăng +44,6% ở Car (25.086 → 36.281) và +72,3% ở Cyclist (5.164 → 8.895); ở các lô khác mức tăng tối đa khi dịch thử chỉ 0,0–20,7%.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo1: L-XY`, `batch_rule_xy`: `pts_gain_pct_car = 0.446`, `pts_gain_pct_cyclist = 0.723`, `best_dx_car = -0.4`, `best_dy_car = 0.3`); tìm lưới mịn bước 0,025 m cho Car tại (−0,375; +0,325), Cyclist tại (−0,400; +0,350). Nhật ký hiện có hai box vòng 3 ở `lo1` do P3 kiểm tra (`s01f29:p33`, `s03f49:p1`), đều OK sau sửa tự động. Người dùng cũng đã kiểm/sửa task CVAT `lo1`; bản xuất mới nhất có 69 cuboid, nhưng chưa có các lượt vòng 2 hoặc lý do xóa/sửa từng box trong `audit_log.csv`.
- **Ví dụ:** `s04f15:p1` (`pp_id=64`, Car 6,5 m: điểm trong box 894 → 2788 khi dịch thử), `s04f15:p22` (`pp_id=72`, Car 14,5 m: 200 → 925), `s03f49:p7` (`pp_id=823`, Cyclist 7,9 m: 158 → 448).
- **Tác động:** 220 box (Car 141, Cyclist 69, Pedestrian 9) lệch ~0,5 m trên mặt bằng; vượt ngưỡng E7 (tâm lệch > 0,3 m) và làm box ôm lệch vật thể.
- **Đề nghị:** Đội model/pipeline kiểm tra lại calibration ngoại tham số (dịch x, y) giữa LiDAR và hệ tọa độ pre-label cho lô `lo1`.
- **Đã làm:** Chạy `fix_lot.py --dx -0.38 --dy 0.36` trên 220 box → `lo1_fixed.json`. Bản sửa tự động tăng điểm trong box Car lên 36.269, Cyclist lên 8.915; `batch_report_sau_sua.json` báo `lo1: L-NONE`. Sau đó task CVAT `D25-NHOM3-lo1` (ID 43) được người dùng kiểm/sửa và xuất ra `local/lo1_cvat_final.csv` (69 cuboid). File `ket-qua/lo1_fixed.json` hiện vẫn là bản sửa tự động, chưa đồng bộ với snapshot thủ công; không suy ra lý do 151 box chênh lệch khi chưa có nhật ký chi tiết.
