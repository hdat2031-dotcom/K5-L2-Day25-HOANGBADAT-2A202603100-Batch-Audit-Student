# Báo cáo nhóm · Day 25

- **Mã nhóm và level:** `nhom3`, lớp L2 (nhóm 3 người: `P1` Hoàng Bá Đạt `03100`, `P2` Nguyễn Đức Anh `03209`, `P3` Nguyễn Hồng Sơn `03098`).
- **Phân công:** xem [TEAM.md](../../TEAM.md).
- **Trạng thái:** bản nháp (T1 đã xong; T4 đã xác nhận mắt đủ 6/6 lô với `26/40` lượt trong `audit_log.csv` do `P1` và `P3` thực hiện; `qc.csv` mới chấm xong `20/60` box phần `P1`, còn chờ `40` box của `P2`/`P3`, sau đó gắn `lock-d25` và hoàn tất T7–T8).

## Bảng 6 batch

Số liệu lấy từ `ket-qua/batch_report.json` (trước sửa), `ket-qua/batch_report_sau_sua.json` (sau sửa) và `ket-qua/fix_log.csv`.

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại | Kết quả QC | Quyết định (tạm) |
|---|---|---|---|---|
| lo1 | L-XY: dịch thử (−0,375; +0,325) m làm Car +44,6%, Cyclist +72,3% điểm trong box | `--dx -0.38 --dy 0.36` (220 box) | đã chấm 10/10 (`P1`): 1 OK, 8 E6, 1 E4 | Release |
| lo2 | L-NONE: Car 4,39×1,83×1,56, E2 11,5%, E6 0% | không sửa | đã chấm 8/8 (`P1`): 5 OK, 3 E6 | Release |
| lo3 | L-YAW: Cyclist ngược Car song song 7/10 (70,0%), lô khác ≤ 47,6% | `--class Cyclist --dyaw 3.1416` (38 box) | đã chấm 2/11 (`P1`: 2 E6), còn 9 box chờ `P2` | Release |
| lo4 | L-SIZE: Car 3,54×1,49×1,27, 0/135 trong Bảng 4.3, E3 35,6% | `--class Car --scale-* 1.17 --keep-base` (135 box) | chưa chấm (chờ `P2`) | Release |
| lo5 | L-NONE: không chỉ số nào vượt ngưỡng | không sửa | chưa chấm (chờ `P2`/`P3`) | Release |
| lo6 | L-Z: dz_ground Car +0,518, Cyclist +0,555 so với lô sạch ≈ +0,09 m | `--dz -0.45` (192 box) | chưa chấm (chờ `P3`) | Release |

Sau sửa, `batch_report_sau_sua.json` báo 6/6 lô là `L-NONE`.

## Mốc đối chiếu T1

- **Đo chuẩn trên `s01f12` (máy chung `P1`, ghi trong `ket-qua/prelabel_report.md`):** Chạy Day 14 `pp_prelabel.py` (`best_config.json`) sinh `24` box → dọn và vẽ bổ sung `Bus` trên CVAT Task 77 / Job 78 còn `11` box (`local/t1_final.csv`), đối chiếu bản Day 24 `r2_L2_K2.csv` (`10` box ≤ `50 m`):
  - `pre-label → bản bạn sửa`: giữ `8`, sửa `2`, xóa `14`, thêm `1` → công sửa **`6,2`** so với vẽ mới `11` (**tiết kiệm `43,6%`**).
  - `pre-label → Day 24 v1`: giữ `7`, sửa `2`, xóa `15`, thêm `1` → công sửa **`6,5`** so với vẽ mới `10` (**tiết kiệm `35,0%`**).
  - `bản bạn sửa → Day 24 v1`: công sửa còn **`2,6`** (`kept=7, edited=2, deleted=2, added=1`).
  - `checks.py` Day 24 bắt đúng `R_EGO (E6)` + `R_DAY (E2)` trên `p16` (`pp_id=15`) và `R_DAY + R_CENTER_SHIFT` trên `p9`; bỏ sót `Bus` (`E5`, phải vẽ tay), ngược hướng `p8` (`~171,8°`) và `7/14` box giả bị xóa không có cờ.
- **Đo song song của `P2` trên `s04f01` (báo cáo cá nhân `03209_DucAnh.md`):** `25 → 22` box ≤ `50 m` (giữ `15`, sửa `2`, xóa `8`, thêm `5` → công sửa `8,4` vs `22`, tiết kiệm **`61,8%`**; so với `Day 24 r2_L1_K2.csv` `20` box: công sửa `11,0` vs `20`, tiết kiệm **`45,0%`**; còn sau sửa `6,9` vs `20`, `65,5%`).
- **Chi tiết chính:** [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md).

## Ngân sách và bằng chứng

- **Lượt soi đã dùng:** 26/40 (`ket-qua/audit_log.csv`, còn dư 14 lượt — `P1`: 12, `P3`: 14): `lo1` 5 box (3 V2 BEV `P1` + 2 V3 `P3`), `lo2` 2 box (`P1`), `lo3` 7 box (`P3`: 3 E6 + 2 E1 + 2 V3 kèm 7 camera), `lo4` 5 box (`P3`: 1 E6 + 2 E3 + 2 V3), `lo5` 2 box (`P1`), `lo6` 5 box (`P1`: 3 V2 góc nhìn bên + 2 V3). Ngoài ra `P2` có tự rà thêm `lo1`/`lo2` trên máy cá nhân (`local/`, `69` và `116` cuboid), nhóm thống nhất giữ `ket-qua/lo1_fixed.json` (`220` box) và `data/lo2/prelabel.json` gốc để chấm QC đồng bộ.
- **Script:** `src/batch_checks.py` v2, ghi chú ở `ket-qua/script_note.md`. Bản v1 báo nhầm 7 cảnh báo (L-SIZE trên 5 lô sạch, L-XY trên `lo2`/`lo6`, L-Z trên `lo5`) và bỏ sót `lo3`; v2 chỉnh ngưỡng để khớp.
- **Phiếu lỗi:** `TK-1` (lo4 L-SIZE), `TK-2` (lo1 L-XY), `TK-3` (lo6 L-Z), `TK-4` (lo3 L-YAW). Báo cáo lỗi model: `ket-qua/model_defect_report.md`.
- **Dẫn chứng:** [thư mục bài nộp](../../ket-qua/).

## Hạn chế đã biết

- Sau khi sửa lỗi cả lô, trên các lô PointPillars (`lo1, lo3, lo4, lo5, lo6`) vẫn còn lỗi thừa box / box ma lẻ lặp chung giữa các lô của model (ví dụ ở `20` box QC đầu tiên của `P1`, gặp nhiều box ma `E6` rải rác); chờ chấm đủ `60` box để tổng hợp đầy đủ.
- Hệ số sửa `lo4` (1,17) và `lo1` (−0,38; +0,36) chọn từ số liệu đối chiếu liên lô và đã kiểm lại trên 2 box Vòng 3/lô trên CVAT, chưa kiểm từng box toàn lô.
- Nguyên nhân gốc của từng lô mới là giả thuyết (xem `model_defect_report.md`, mục 3).
- Lock tag `lock-d25` và hạn 17:25 đã qua; nhóm làm tiếp theo cho phép nộp muộn của Coach.

## Kết luận sau phản biện và điều nhóm bỏ sót

Chưa điền: cần hoàn tất `60` box `qc.csv`, gắn `lock-d25`, đáp án Coach ở T7 và buổi phản biện T8.
