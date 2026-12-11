# Báo cáo nhóm · Day 25

- **Mã nhóm và level:** `nhom3`, lớp L2 (nhóm 3 người: P1 Hoàng Bá Đạt, P2 Nguyễn Đức Anh, P3 Nguyễn Hồng Sơn).
- **Phân công:** xem [TEAM.md](../../TEAM.md).
- **Trạng thái:** bản nháp (T1 đã xong; T4 đã xác nhận mắt đủ 6/6 lô với `26/40` lượt trong `audit_log.csv` do `P1` và `P3` thực hiện). Chỉ còn chấm `60` box QC trong `qc.csv` trước khi gắn `lock-d25`, và phần T7–T8 sau phản biện.

## Bảng 6 batch

Số liệu lấy từ `ket-qua/batch_report.json` (trước sửa), `ket-qua/batch_report_sau_sua.json` (sau sửa) và `ket-qua/fix_log.csv`.

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại | Kết quả QC | Quyết định (tạm) |
|---|---|---|---|---|
| lo1 | L-XY: dịch thử (−0,375; +0,325) m làm Car +44,6%, Cyclist +72,3% điểm trong box | `--dx -0.38 --dy 0.36` (220 box) | chưa chấm | Release |
| lo2 | L-NONE: Car 4,39×1,83×1,56, E2 11,5%, E6 0% | không sửa | chưa chấm | Release |
| lo3 | L-YAW: Cyclist ngược Car song song 7/10 (70,0%), lô khác ≤ 47,6% | `--class Cyclist --dyaw 3.1416` (38 box) | chưa chấm | Release |
| lo4 | L-SIZE: Car 3,54×1,49×1,27, 0/135 trong Bảng 4.3, E3 35,6% | `--class Car --scale-* 1.17 --keep-base` (135 box) | chưa chấm | Release |
| lo5 | L-NONE: không chỉ số nào vượt ngưỡng | không sửa | chưa chấm | Release |
| lo6 | L-Z: dz_ground Car +0,518, Cyclist +0,555 so với lô sạch ≈ +0,09 m | `--dz -0.45` (192 box) | chưa chấm | Release |

Sau sửa, `batch_report_sau_sua.json` báo 6/6 lô là `L-NONE`.

## Mốc đối chiếu T1 (`s01f12`)

- **Dữ liệu đo:** Chạy Day 14 `pp_prelabel.py` (`best_config.json`) trên frame `s01f12` sinh `24` box → dọn và vẽ bổ sung `Bus` trên CVAT Task 77 / Job 78 còn `11` box (`local/t1_final.csv`), đối chiếu với bản Day 24 `r2_L2_K2.csv` (`10` box trong bán kính `50 m`).
- **Chi phí sửa (`prelabel.py cost`):**
  - `pre-label → bản bạn sửa`: giữ `8`, sửa `2`, xóa `14`, thêm `1` → công sửa **`6,2`** so với vẽ mới `11` (**tiết kiệm `43,6%`**).
  - `pre-label → Day 24 v1`: giữ `7`, sửa `2`, xóa `15`, thêm `1` → công sửa **`6,5`** so với vẽ mới `10` (**tiết kiệm `35,0%`**).
  - `bản bạn sửa → Day 24 v1`: công sửa còn **`2,6`** (`kept=7, edited=2, deleted=2, added=1`).
- **`checks.py` Day 24:** Bắt đúng `R_EGO (E6)` + `R_DAY (E2)` trên `p16` (`pp_id=15`, `Car` giả quanh xe ego) và `R_DAY + R_CENTER_SHIFT` trên `p9`; bỏ sót **`Bus` (`E5`, phải vẽ tay)**, ngược hướng **`p8`** (~`171,8°`) và `7/14` box giả bị xóa không có cờ.
- **Chi tiết:** [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md).

## Ngân sách và bằng chứng

- **Lượt soi đã dùng:** 26/40 (`ket-qua/audit_log.csv`, còn dư 14 lượt — `P1`: 12, `P3`: 14): `lo1` 5 box (3 V2 BEV `P1` + 2 V3 `P3`), `lo2` 2 box (`P1`), `lo3` 7 box (`P3`: 3 E6 + 2 E1 + 2 V3 kèm 7 camera), `lo4` 5 box (`P3`: 1 E6 + 2 E3 + 2 V3), `lo5` 2 box (`P1`), `lo6` 5 box (`P1`: 3 V2 góc nhìn bên + 2 V3).
- **Script:** `src/batch_checks.py` v2, ghi chú ở `ket-qua/script_note.md`. Bản v1 báo nhầm 7 cảnh báo (L-SIZE trên 5 lô sạch, L-XY trên `lo2`/`lo6`, L-Z trên `lo5`) và bỏ sót `lo3`; v2 chỉnh ngưỡng để khớp.
- **Phiếu lỗi:** `TK-1` (lo4 L-SIZE), `TK-2` (lo1 L-XY), `TK-3` (lo6 L-Z), `TK-4` (lo3 L-YAW). Báo cáo lỗi model: `ket-qua/model_defect_report.md`.
- **Dẫn chứng:** [thư mục bài nộp](../../ket-qua/).

## Hạn chế đã biết

- Sau khi sửa lỗi cả lô, trên các lô PointPillars (`lo1, lo3, lo4, lo5, lo6`) vẫn còn lỗi thừa box / box ma lẻ lặp chung giữa các lô của model; chờ thống kê định lượng từ mẫu QC 60 box (`qc.csv`).
- Hệ số sửa `lo4` (1,17) và `lo1` (−0,38; +0,36) chọn từ số liệu đối chiếu liên lô và đã kiểm lại trên 2 box Vòng 3/lô trên CVAT, chưa kiểm từng box toàn lô.
- Nguyên nhân gốc của từng lô mới là giả thuyết (xem `model_defect_report.md`, mục 3).
- Lock tag `lock-d25` và hạn 17:25 đã qua; nhóm làm tiếp theo cho phép nộp muộn của Coach.

## Kết luận sau phản biện và điều nhóm bỏ sót

Chưa điền: cần đáp án Coach công bố ở T7 và buổi phản biện T8.
