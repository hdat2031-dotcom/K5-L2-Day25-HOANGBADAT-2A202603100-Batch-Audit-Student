# Báo cáo cá nhân · Day 25 · P3

- **Họ và tên:** Nguyễn Hồng Sơn
- **MSSV:** 03098
- **Mã vai:** P3
- **Nhóm / Lớp:** nhom3 / L2
- **Phần việc:** Vận hành Docker/CVAT chủ lực, xử lý 10 box T1, phụ trách nhật ký mở box (`audit_log.csv`, giữ trần 40 lượt soi), viết `model_defect_report.md` & phiếu `TK-1.md`, hỗ trợ gom `qc.csv`, dựng 5 slide `present.pdf`

## Phiếu cá nhân (điền trước T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Frame `s03f53`: sửa pre-label tiết kiệm 47,8% (4,7 / 9 công; giữ 5, sửa 1, xóa 4, thêm 3) và 34,5% so với `day24_v1` (7,2 / 11 công) | Tin `Car` gần (< 20 m, `pp_id=0,2,3,6`); không tin `Cyclist` (`pp_id=5,7,8` box ma, `p6/p8` dính `E2`), `Car` xa > 30 m (`pp_id=1` ngược 180°, `pp_id=9` box ma), bỏ sót 2 Bus + 2 Car + 1 Cyclist | Lưu ý nâng cao độ `Car` trên lề cao (`pp_id=4`, bị `checks.py` báo `E2`) và kiểm lại `yaw` của `Cyclist` vẽ mới (`t1_final → day24_v1` còn `chi_phi_sua = 3,5`) |
| Lô của tôi ở vòng 1 (lo5, lo6 · Đọc báo cáo script) | `lo5` sạch (`L-NONE`, chỉ `Pedestrian` lệch nhẹ từ mẫu nhỏ); `lo6` lỗi cả lô `L-Z` bay cao ~+0,45–0,55 m | `lo6`: E2 trên `Car` 77,8% (`dz_ground=+0,518 m`), `Cyclist` 71,4% (`+0,555 m`); `lo5`: không chỉ số nào vượt ngưỡng | Bàn giao P1 kiểm tra side view `lo6` và 2 box kiểm chứng `lo5` ở Vòng 2 |
| Lô của tôi ở vòng 2 (lo3, lo4 · Mở box và sửa) | `lo3` xác nhận `L-YAW` (`Cyclist` ngược 180°); `lo4` xác nhận `L-SIZE` (`Car` co nhỏ ~0,85×, đáy chạm đất) | `lo3`: `Cyclist` thật sát đường `pp_id=277, 565` ngược đầu 180° trên 7 ảnh camera (`E1`); `lo4`: `Car` thật `pp_id=792, 691` co nhỏ `3,72–3,80×1,39–1,44×1,21–1,24 m` (`E3`), phát hiện 4 box ma `E6` (`lo3`: `802,957,418`; `lo4`: `255`) | Đẩy `lo3_fixed.json` (`dyaw=π`), `lo4_fixed.json` (`scale=1,17`, `keep_base`) lên CVAT soi lại Vòng 3 |
| Lô của tôi ở vòng 3 (lo1, lo2 · Xác minh sau sửa) | `lo1-fixed` sạch (`OK` sau dịch `(-0,38; +0,36)`); `lo2` giữ nguyên gốc (`L-NONE`). Hỗ trợ xác minh thêm `lo3-fixed` và `lo4-fixed` đều `OK` | `lo1-fixed`: góc BEV trên `pp_id=978` (1760 pts) và `pp_id=49` (1022 pts) ôm gọn cụm điểm; `lo3-fixed`: `pp_id=483, 817` mũi tên camera đúng chiều; `lo4-fixed`: `pp_id=405, 638` khung ôm xe, đáy chạm đất | Chốt `fix_log.csv`; T6 đã chấm 20/20 box QC `#41`–`#60` vào `qc.csv` (`lo5`: 1 OK / 7 E6; `lo6-fixed`: 5 OK / 7 E6) |
| Một cảnh báo của script mà tôi cho là nhầm | Cách rút box nghi vấn ở `lo3` (`802, 957, 418`) và `lo4` (`255`) chỉ lọc theo `dyaw`/`lwh` mà bỏ qua cao độ `base` & `score`, nên rút nhầm 4 box ma `E6` ngoài vỉa hè thay vì vật thật | `957` (`base=-0,82`), `418` (`base=-0,69`, 34 điểm), `802` (`base=-1,31`, `score=0,367`) đều lơ lửng ngoài lề đường; `255` (`score=0,321`) không có xe trên camera | Bổ sung lọc `base` sát mặt đường, `score ≥ 0,5` và nhiều điểm LiDAR trước khi rút mẫu soi mắt |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Ở T1 frame `s03f53`, `Car` `pp_id=1` (`p2`) có `pp_score = 0,922` rất cao nên định giữ nguyên, nhưng xem kỹ camera và chiều xe phải sửa (`E1` + kích thước) | `pp_id=1` (`p2`) ngược đầu 180° (`yaw 1,58 → 4,74 rad`) và hụt kích thước (`3,95×1,76` → `4,27×1,92 m`) so với cụm điểm và chiều xe | Luôn đối chiếu thêm hướng mũi tên trên camera kể cả với box `pp_score > 0,90` ở khoảng cách xa (> 30 m) |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Một quyết định đã đổi (Slide 4)

- Trong `lo3` (Task 75), ban đầu khi kiểm 3 box đầu do script gợi ý (`pp_id=802, 957, 418`) cả 3 đều là box ma ngoài lề đường nên tưởng mình xem nhầm hoặc `lo3` không bị `L-YAW`; sau khi chuyển sang kiểm 2 `Cyclist` thật bám sát mặt đường (`pp_id=277` 510 điểm, `pp_id=565` 224 điểm) đối chiếu 7 ảnh camera, đã xác nhận đúng lỗi hàng loạt `L-YAW` (ngược 180°) trên `Cyclist` để giữ phép sửa `dyaw=π` cho `lo3_fixed.json`.

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

   > Lỗi một box là sai sót đơn lẻ/ngẫu nhiên trên từng đối tượng riêng biệt (ví dụ `E6` box ma ở `lo4` `s02f06:p26` `pp_id=255`), trong khi **lỗi cả lô** là sai lệch có hệ thống lặp lại cùng hướng và cùng biên độ trên gần như toàn bộ một class hoặc cả lô, sửa được bằng một phép biến đổi chung. Ví dụ tại `lo4`, lỗi cả lô **`L-SIZE`** trên class `Car` (`n = 135`) có kích thước trung vị **`3,540 × 1,486 × 1,274 m`**, **`0/135 (0,0%)`** box nằm trong Bảng 4.3 và **`35,6%`** dính cờ `E3` (so với `lo3`/`lo5` có `60,9%–69,1%` nằm trong Bảng 4.3), được xác nhận trên CVAT ở `s03f52:p14` (`pp_id=792`) và `s04f27:p1` (`pp_id=691`). Người khác có thể chạy lại `src/batch_checks.py data` để kiểm chứng đúng các chỉ số này.

2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

   > Để quyết định giữ hay hoàn tác phép sửa, cần kết hợp cả **chỉ số thống kê cả lô sau sửa** (`batch_checks.py --fixed ket-qua`) và **kiểm tra trực quan trên CVAT ở ít nhất 2 box khác hoàn toàn các box đã mở ở Vòng 2**. Ví dụ với `lo4` sau phép sửa `scale=1,17` kèm `--keep-base` trên class `Car`: tỉ lệ trong Bảng 4.3 tăng từ **`0,0% → 60,7%`**, cờ `E3` giảm từ **`35,6% → 0,7%`**, kích thước trung vị từ **`3,540×1,486×1,274 m` → `4,142×1,739×1,491 m`** trong khi đáy giữ nguyên **`base = -1,70 m`** (và `batch_report_sau_sua.json` hết cảnh báo về `L-NONE`); mở xác minh Vòng 3 trên 2 box khác là `s04f27:p7` (`pp_id=405`, điểm LiDAR tăng `1086 → 2489`) và `s03f52:p31` (`pp_id=638`, điểm LiDAR tăng `832 → 1273`) đều ôm khít xe và đáy chạm đất nên giữ phép sửa. Nếu chỉ số tệ đi hoặc mở mắt thấy lệch hơn thì hoàn tác ngay.

3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

   > Chọn quyết định **`Hold`** (giữ `Hold` cho đến lúc nộp bài vì không đủ tối thiểu 8 box để kết luận QC), đồng thời xem hết cả 7 box còn lại, ghi rõ nguyên nhân gốc (`root_cause`) và giải thích tình trạng thiếu mẫu vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`).
