# Báo cáo cá nhân · Hoàng Bá Đạt (`P1`) · MSSV `03100` (5 số cuối của `2A202603100`)

- **Họ và tên:** Hoàng Bá Đạt
- **MSSV:** `03100` *(5 số cuối của `2A202603100`)*
- **Mã vai:** `P1`
- **Nhóm / Lớp:** `nhom3` / `L2`

## Phần việc của tôi

- **T1 (`s01f12`, CVAT Task 77 / Job 78):** Xử lý `24 → 11` cuboid (giữ `8`, xoay hướng `2` gồm `p6` và `p8`, xóa `14` box giả gồm box ma quanh xe ego `p16`, vẽ bổ sung `1` xe `Bus` bị bỏ sót), xuất `local/t1_final.csv`, chạy `prelabel.py cost` (tiết kiệm `43,6%` công so với vẽ từ đầu; `6,5` so với `Day 24 v1`) và viết hoàn chỉnh `ket-qua/prelabel_report.md`.
- **T2:** Chạy `check_setup.py --counts`, lập `ket-qua/audit_plan.md` (4 giả thuyết bác bỏ được, 5 chỉ số, chia ngân sách `40` lượt) và push trước `15:00`.
- **T3:** Chỉnh `src/batch_checks.py` v2 và viết `ket-qua/script_note.md` (xử lý `7` cảnh báo nhầm và `1` lần bỏ sót `lo3` của bản v1).
- **T4 (`lo1`, `lo2`, `lo5`, `lo6`):** Mở `12/40` lượt soi của `P1` trong tổng `26/40` lượt cả nhóm (`ket-qua/audit_log.csv`), xác nhận V2 BEV cho `lo1` (`pp_id` 64, 72, 823), kiểm `lo2` (`2` box), kiểm `lo5` (`2` box), sửa và xác minh V2+V3 cho `lo6` (`--dz -0.45`); phối hợp cùng `P3` chốt xác nhận V2+V3 cho cả `lo1`, `lo3`, `lo4`.
- **T5–T8:** Viết `ket-qua/tickets/TK-3.md`, hoàn thiện `model_defect_report.md`, `TK-1`, `TK-2`, `TK-4`, rút mẫu 60 box `ket-qua/qc.csv` (seed `"nhom3"`), chấm đủ `20/20` box QC (`#1–#20`: `lo1` 10, `lo2` 8, `lo3` 2), tổng hợp `60/60` box QC toàn nhóm, chốt `decision.md`/`diagnosis.json`, khóa tag `lock-d25`, hoàn thiện `group_report.md`, 5 slide `ket-qua/present.pdf` và gắn tag nộp `submit-d25`.

## Phiếu cá nhân (theo `ngay-25/phieu-ca-nhan.md`)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| **T1 · Frame đo mốc đối chiếu (`s01f12`)** | Pre-label giảm **`43,6%`** công sửa (`6,2` vs `11`); tin `Car` `score ≥ 0,85` nhưng phải xóa box `< 0,60` và vẽ thêm `Bus` sót | `5/5` Car `pp_score ≥ 0,85` giữ nguyên khớp `Day 24 v1`; `p16` (`score=0,43`) bám ego `r=0,4 m`; thiếu `Bus` tại `(-0,48, -33,11)` | Đã xong hoàn chỉnh trong `prelabel_report.md` |
| **Lô của tôi ở vòng 1 (`lo1`, `lo2`)** | `lo1` lỗi `L-XY` (đã sửa `-0,38/+0,36` khớp); `lo2` là `L-NONE` | Trên `lo1` gốc thấy điểm thân xe trượt lệch ra nhiều phía so với khung box; sau sửa ôm gọn; `lo2` ôm chuẩn | Trong QC `lo1` 10 box có `1 OK`, `1 E4` (`p38` Bus gắn Car), `8 E6` box ma |
| **Lô của tôi ở vòng 2 (`lo5`, `lo6`)** | `lo5` là `L-NONE`; `lo6` là `L-Z` toàn lô bay `~+0,45 m` | `lo5`: `pp_id=872` Car và `pp_id=634` Ped ôm sát đất; `lo6`: `3` box góc nhìn bên (`pp_id` 500, 558, 487) đều bay `~0,5 m`, `dz_ground +0,518 m` | `lo6` đã sửa `--dz -0.45` (`pts_in` cực đại `45.884`); QC 12 box có `5 OK`, `7 E6`, `0 E2` |
| **Lô của tôi ở vòng 3 (`lo3`, `lo4`)** | `lo3` (`Cyclist 180°`) và `lo4` (`Car scale 1.17`) sau sửa đều đã khớp | Kiểm 7 camera `lo3` và kích thước thân xe `lo4` trên Task 75, 76 đều ổn; còn lỗi box ma lẻ chung của model | Đã tổng hợp đủ `60/60` box trong `qc.csv` (`0` lỗi `E1/E2/E3/E7`) |
| **Một cảnh báo của script mà tôi cho là nhầm** | Cảnh báo `L-Z` ở `lo5` của `batch_checks.py` v1 (cũng như `L-SIZE` v1 trên `lo1,lo2,lo3,lo5,lo6` và `L-XY` v1 trên `lo2,lo6`) | Soi `lo5` cho thấy nguyên nhân chỉ do `10` Ped trên vỉa hè cao hơn mặt đường `~+0,13 m`, Car vẫn sạch (`+0,084 m`) | Đã sửa điều kiện trong v2 để hết báo nhầm |
| **Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa** | Ở T1 `s01f12`: `p8` (`pp_id=7`, `Car`, `pp_score=0,62`, cách `45,6 m`) | Ban đầu định giữ vì điểm `0,62 > 0,6`, nhưng nhìn cụm điểm LiDAR thấy hướng đầu xe ngược `~172°` (`checks.py` cũng không gắn cờ) | Đã xoay `yaw` trên CVAT (`4,57 → 1,57 rad`) |

- **Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Ban đầu khi chấm 10 box QC của `lo1` thấy tới `8/10` box ma `E6` (`80,0%`), tôi phân vân liệu có phải đặt `Rework` cho `lo1`; nhưng khi gộp đủ `60/60` box cả 6 lô thấy lô sạch gốc `lo5` (`L-NONE`) cũng có tỉ lệ `E6` cao nhất (`8/9 = 88,9%`) và `0/60` box còn lỗi hình học cả lô (`E1/E2/E3/E7 = 0`), nên xác định `E6` là lỗi thừa box ma chung của model PointPillars và giữ `Release` cả 6 lô theo quy tắc README.

## Một quyết định tôi đã đổi sau khi mở box

Trước khi mở `lo5`, script v1 báo `lo5` có `L-Z`; sau khi xem số liệu và mở `2` box (`Car pp_id=872`, `Pedestrian pp_id=634`) tôi chuyển `lo5` thành `L-NONE` (cảnh báo chỉ do `10` Pedestrian trên vỉa hè có `median_base −1,33 m`, lệch `+0,13 m` so với tham chiếu `-1,46 m`, còn Car sạch).

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp cùng một hướng và độ lớn trên cả một class, còn lỗi lẻ rải rác. Ví dụ `L-Z` ở `lo6`: trung vị `base − ground_z` của Car là `+0,518 m` (`n = 128`, E2 `77,8%`) trong khi `4` lô sạch chỉ khoảng `+0,085 m`; ba box tôi mở ở góc nhìn bên (`pp_id` `500`, `558`, `487`) đều bay `~0,5 m`. Box ma (`E6`) ở `lo5` thì chỉ `8,1%` Car trên script (nhưng phân bố rải rác ở dải xa trên cả 6 lô khi QC), không phải lỗi cả lô.
2. **Bằng chứng nào cho giữ hay hoàn tác phép sửa?** Chỉ số trước/sau của `lo6`: Car `median_base −1,23 → −1,68 m`, E2 `71,1% → 27,3%`, tổng điểm LiDAR trong box đạt cực đại tại `dz −0,45` (`45.884` điểm; `−0,40` cho `45.713`, `−0,50` cho `45.430`), nên tôi giữ. Xác minh trên hai box khác: `s01f43:p10` (`pp_id=185`) và `s01f43:p23` (`pp_id=99`) đều chạm mặt đường. Nếu chỉ số xấu đi hoặc hai box này vẫn bay thì phải hoàn tác.
3. **Lô sau sửa chỉ còn 7 box đủ điều kiện QC thì quyết định gì?** Chọn `Hold`, xem hết `7` box, ghi `qc_shortfall` (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) trong `ket-qua/diagnosis.json` và ghi vào `decision.md`; giữ `Hold` đến lúc nộp. Nhóm tôi chưa gặp trường hợp này (lô ít nhất `lo2` có `8` box trong mẫu).
