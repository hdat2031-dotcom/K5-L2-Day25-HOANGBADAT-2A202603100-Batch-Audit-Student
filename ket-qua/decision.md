# Quyết định cho 6 batch · Nhóm nhom3

Toàn bộ 6 lô (`lo1`–`lo6`) đã được xác nhận bằng mắt trên CVAT với **`26/40` lượt soi T4** (`P1`: 12 lượt, `P3`: 14 lượt trong `audit_log.csv`, còn dư `14` lượt) và chấm đủ **`60/60` box QC** (`P1`: 20, `P2`: 20, `P3`: 20 trong `qc.csv`). Tất cả 4 phép sửa cả lô đều khớp thực tế; **0/60 box mẫu QC** còn lỗi hình học cả lô (`E1/E2/E3/E7 = 0`), chỉ ghi nhận `20 OK`, `2 E4` (`chinh`, `lo1` và `lo3`) và `38 E6` (`nang`, box ma không có vật — lỗi thừa box chung của model PointPillars).

Seed QC: `random.seed("nhom3")` · lệnh: `python scripts/qc_sample.py draw data --group nhom3 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 10, lo2 8, lo3 11, lo4 10, lo5 9, lo6 12), đã chấm đủ 60/60.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY, đã sửa dx −0,38 dy +0,36 | 1 (1 E4) | 8 (8 E6) | không ghi (Release) | Car +44,6% điểm; sau sửa 6/6 L-NONE; soi 5 box (V2 P1 64/72/823; V3 P3 978/49 OK); QC 10 box: 1 OK, 1 E4 (sai class Bus), 8 E6, 0 lỗi hình học |
| lo2 | Release | L-NONE, không sửa | 0 | 3 (3 E6) | không ghi (Release) | Car 4,39×1,83×1,56, E2 11,5%, E6 0%; P1 soi 2 box gốc ôm chuẩn; QC 8 box: 5 OK, 3 E6, 0 lỗi hình học |
| lo3 | Release | L-YAW, đã xoay Cyclist 3,1416 rad | 1 (1 E4) | 7 (7 E6) | không ghi (Release) | ngược 7/10 → 3/10; P3 soi 7 box (3 E6 ma + 2 E1 thật trên 7 cam + 2 V3 483/817 OK); QC 11 box: 3 OK, 1 E4, 7 E6, 0 lỗi E1 |
| lo4 | Release | L-SIZE, đã nhân 1,17 giữ đáy | 0 | 5 (5 E6) | không ghi (Release) | Car 3,54×1,49×1,27 → 4,14×1,74×1,49 (60,7% B4.3); P3 soi 5 box (1 E6 + 2 E3 + 2 V3 405/638 OK); QC 10 box: 5 OK, 5 E6, 0 lỗi E3 |
| lo5 | Release | L-NONE, không sửa | 0 | 8 (8 E6) | không ghi (Release) | P1 soi 2 box: 0 lỗi; E6 Car 8,1% ban đầu ở dải xa; QC 9 box: 1 OK, 8 E6 (88,9%) — chứng tỏ E6 là lỗi box ma chung của model |
| lo6 | Release | L-Z, đã sửa dz −0,45 | 0 | 7 (7 E6) | không ghi (Release) | dz_ground Car +0,518 → +0,068; P1 soi 5 box đáy chạm đường; QC 12 box: 5 OK, 7 E6, 0 lỗi E2 |

Luật quyết định nhóm dùng: giữ nguyên luật trong README (xét trên tệp cuối `final_file`; còn lỗi cả lô → `Rework`; bằng chứng mơ hồ/thiếu mẫu → `Hold`; lỗi lặp giống nhau giữa các lô cùng model → ghi vào báo cáo lỗi model, lô vẫn `Release`). Khi chạy `scripts/qc_sample.py summary`, script gợi ý cơ học `Rework` cho cả 6/6 lô vì một mã `E6` (box ma) vượt ngưỡng `30%` trên mọi lô (`lo1` `8/10 = 80,0%`, `lo2` `3/8 = 37,5%`, `lo3` `7/11 = 63,6%`, `lo4` `5/10 = 50,0%`, `lo5` `8/9 = 88,9%`, `lo6` `7/12 = 58,3%`). Tuy nhiên, chính lô sạch gốc `lo5` (`L-NONE`, không sửa) lại có tỉ lệ `E6` cao nhất (`88,9%`), trong khi `0/60` box QC mắc lỗi hình học cả lô (`E1/E2/E3/E7 = 0`) và `batch_report_sau_sua.json` báo `6/6` lô đạt `L-NONE`. Do đó theo đúng README/RUBRIC (*"Các lô khác của cùng model cũng lệch y như vậy → Đó là lỗi của model: ghi vào báo cáo lỗi model, lô vẫn Release"* và *"Lô đã sửa xong thì chọn Release"*), nhóm quyết định **`Release` cả 6 lô** và ghi rõ lỗi box ma `E6` vào `ket-qua/model_defect_report.md`.
