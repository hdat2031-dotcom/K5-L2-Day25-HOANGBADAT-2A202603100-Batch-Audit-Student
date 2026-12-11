# Báo cáo nhóm · Day 25

- **Mã nhóm và level:** `nhom3`, lớp L2 (nhóm 3 người: `P1` Hoàng Bá Đạt `03100`, `P2` Nguyễn Đức Anh `03209`, `P3` Nguyễn Hồng Sơn `03098`).
- **Phân công:** xem [TEAM.md](../../TEAM.md).
- **Trạng thái:** Hoàn tất đầy đủ T1–T8 (đã khóa tag `lock-d25` với `26/40` lượt soi T4 trong `audit_log.csv` và `60/60` box QC hợp lệ trong `qc.csv`: `P1` 20, `P2` 20, `P3` 20; đã tổng hợp 3 báo cáo cá nhân và 5 slide `ket-qua/present.pdf` cho mốc `submit-d25`).

## Bảng 6 batch

Số liệu lấy từ `ket-qua/batch_report.json` (trước sửa), `ket-qua/batch_report_sau_sua.json` (sau sửa), `ket-qua/fix_log.csv` và `ket-qua/qc.csv` (`60/60` box).

| Batch | Chẩn đoán ban đầu | Phép sửa giữ lại | Kết quả QC (`60/60`) | Quyết định cuối |
|---|---|---|---|---|
| lo1 | L-XY: dịch thử (−0,375; +0,325) m làm Car +44,6%, Cyclist +72,3% điểm trong box | `--dx -0.38 --dy 0.36` (220 box) | 10/10 (`P1`): 1 OK, 1 E4 (`chinh`), 8 E6 (`nang`), 0 lỗi hình học | Release |
| lo2 | L-NONE: Car 4,39×1,83×1,56, E2 11,5%, E6 0% | không sửa | 8/8 (`P1`): 5 OK, 3 E6 (`nang`), 0 lỗi hình học | Release |
| lo3 | L-YAW: Cyclist ngược Car song song 7/10 (70,0%), lô khác ≤ 47,6% | `--class Cyclist --dyaw 3.1416` (38 box) | 11/11 (`P1`: 2 E6; `P2`: 3 OK, 5 E6, 1 E4 `chinh`), 0 lỗi E1 | Release |
| lo4 | L-SIZE: Car 3,54×1,49×1,27, 0/135 trong Bảng 4.3, E3 35,6% | `--class Car --scale-* 1.17 --keep-base` (135 box) | 10/10 (`P2`): 5 OK, 5 E6 (`nang`), 0 lỗi E3 | Release |
| lo5 | L-NONE: không chỉ số nào vượt ngưỡng | không sửa | 9/9 (`P2`: 1 E6; `P3`: 1 OK, 7 E6), 0 lỗi hình học | Release |
| lo6 | L-Z: dz_ground Car +0,518, Cyclist +0,555 so với lô sạch ≈ +0,09 m | `--dz -0.45` (192 box) | 12/12 (`P3`): 5 OK, 7 E6 (`nang`), 0 lỗi E2 | Release |

Sau sửa, `batch_report_sau_sua.json` báo 6/6 lô là `L-NONE`.

## Mốc đối chiếu T1

- **Đo chuẩn trên `s01f12` (máy chung `P1`, ghi trong `ket-qua/prelabel_report.md`):** Chạy Day 14 `pp_prelabel.py` (`best_config.json`) sinh `24` box → dọn và vẽ bổ sung `Bus` trên CVAT Task 77 / Job 78 còn `11` box (`local/t1_final.csv`), đối chiếu bản Day 24 `r2_L2_K2.csv` (`10` box ≤ `50 m`):
  - `pre-label → bản bạn sửa`: giữ `8`, sửa `2`, xóa `14`, thêm `1` → công sửa **`6,2`** so với vẽ mới `11` (**tiết kiệm `43,6%`**).
  - `pre-label → Day 24 v1`: giữ `7`, sửa `2`, xóa `15`, thêm `1` → công sửa **`6,5`** so với vẽ mới `10` (**tiết kiệm `35,0%`**).
  - `bản bạn sửa → Day 24 v1`: công sửa còn **`2,6`** (`kept=7, edited=2, deleted=2, added=1`).
  - `checks.py` Day 24 bắt đúng `R_EGO (E6)` + `R_DAY (E2)` trên `p16` (`pp_id=15`) và `R_DAY + R_CENTER_SHIFT` trên `p9`; bỏ sót `Bus` (`E5`, phải vẽ tay), ngược hướng `p8` (`~171,8°`) và `7/14` box giả bị xóa không có cờ.
- **Đo song song của `P2` trên `s04f01` (`03209_DucAnh.md`):** `25 → 22` box ≤ `50 m` (giữ `15`, sửa `2`, xóa `8`, thêm `5` → công sửa `8,4` vs `22`, tiết kiệm **`61,8%`**; so với `Day 24 r2_L1_K2.csv` `20` box: công sửa `11,0` vs `20`, tiết kiệm **`45,0%`**; còn sau sửa `6,9` vs `20`, `65,5%`).
- **Đo song song của `P3` trên `s03f53` (`03098_NguyenHongSon.md`):** giữ `5`, sửa `1`, xóa `4`, thêm `3` → công sửa `4,7 / 9` (tiết kiệm **`47,8%`** so với vẽ từ đầu) và `7,2 / 11` so với `day24_v1` (tiết kiệm **`34,5%`**; sau sửa `t1_final → day24_v1` còn `3,5`).
- **Chi tiết chính:** [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md).

## Ngân sách và bằng chứng

- **Lượt soi đã dùng:** 26/40 (`ket-qua/audit_log.csv`, còn dư 14 lượt — `P1`: 12, `P3`: 14): `lo1` 5 box (3 V2 BEV `P1` + 2 V3 `P3`), `lo2` 2 box (`P1`), `lo3` 7 box (`P3`: 3 E6 + 2 E1 + 2 V3 kèm 7 camera), `lo4` 5 box (`P3`: 1 E6 + 2 E3 + 2 V3), `lo5` 2 box (`P1`), `lo6` 5 box (`P1`: 3 V2 góc nhìn bên + 2 V3). Ngoài ra `P2` có tự rà thêm `lo1`/`lo2` trên máy cá nhân (`local/`, `69` và `116` cuboid), nhóm thống nhất giữ `ket-qua/lo1_fixed.json` (`220` box) và `data/lo2/prelabel.json` gốc để chấm QC đồng bộ.
- **Script:** `src/batch_checks.py` v2, ghi chú ở `ket-qua/script_note.md`. Bản v1 báo nhầm 7 cảnh báo (L-SIZE trên 5 lô sạch, L-XY trên `lo2`/`lo6`, L-Z trên `lo5`) và bỏ sót `lo3`; v2 chỉnh ngưỡng để khớp.
- **Phiếu lỗi:** `TK-1` (lo4 L-SIZE), `TK-2` (lo1 L-XY), `TK-3` (lo6 L-Z), `TK-4` (lo3 L-YAW). Báo cáo lỗi model: `ket-qua/model_defect_report.md`.
- **Dẫn chứng:** [thư mục bài nộp](../../ket-qua/).

## Hạn chế đã biết

- Sau khi sửa lỗi cả lô, cả 6 lô PointPillars (`lo1`–`lo6`) vẫn có tỉ lệ lỗi thừa box / box ma `E6` cao đồng loạt trong mẫu QC 60 box (`38/60`), đặc biệt lô sạch `lo5` chiếm `8/9` (`88,9%`), đã được ghi nhận thành lỗi chung của model trong `ket-qua/model_defect_report.md`.
- Hệ số sửa `lo4` (1,17) và `lo1` (−0,38; +0,36) chọn từ số liệu đối chiếu liên lô và đã kiểm lại trên 2 box Vòng 3/lô trên CVAT, chưa kiểm từng box toàn lô.
- Nguyên nhân gốc của từng lô mới là giả thuyết (xem `model_defect_report.md`, mục 3).
- Cả hai mốc `15:00` (`audit_plan.md`) và `lock-d25` + `submit-d25` được hoàn tất đầy đủ theo cho phép nộp muộn của Coach.

## Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ nguyên phán quyết `Release` cho cả 6 lô (không tạo `ket-qua/verdict_revised.json`):** Tổng kết `60/60` box QC cho `20 OK`, `2 E4 (chinh)` (`lo1`, `lo3`) và `38 E6 (nang)`, **`0/60` box mắc lỗi hình học cả lô (`E1/E2/E3/E7 = 0`)**, khớp `batch_report_sau_sua.json` (`6/6 L-NONE`). Dù `scripts/qc_sample.py summary` gợi ý cơ học `Rework` cả 6 lô do `E6 > 30%`, lô sạch gốc `lo5` (`L-NONE`, không sửa) lại có tỉ lệ `E6` cao nhất (`8/9 = 88,9%`), chứng tỏ `E6` là lỗi ngưỡng score / false positive chung của PointPillars chứ không phải lỗi riêng của từng lô sau sửa — đúng quy tắc `README.md` / `RUBRIC.md` để giữ `Release` và ghi vào báo cáo lỗi model.
- **Điều nhóm bỏ sót:** (1) Khi rút box nghi vấn ban đầu cho `lo3` (`pp_id` `802, 957, 418`) và `lo4` (`255`), bộ lọc chỉ dựa theo `dyaw`/`lwh` mà bỏ qua cao độ `base` & `pp_score`, dẫn tới rút nhầm 4 box ma `E6` trước khi đổi sang kiểm vật thật sát đường; (2) Script không tự phát hiện được `E5` (sót `Bus` ở T1 `s01f12` và `s03f53`) hay `E4` (`2/60` box QC gắn nhầm class ở `lo1`, `lo3`); (3) Chưa tự động hóa lọc `E6` ở hậu xử lý do yêu cầu bài lab chỉ biến đổi hình học cả lô.
