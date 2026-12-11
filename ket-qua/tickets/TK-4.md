# TK-4 · Lô lo3: Cyclist ngược hướng Car song song (L-YAW)

- **Mã:** TK-4
- **Batch:** lo3
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Trong bán kính 8 m, 7/10 (70,0%) cặp Cyclist–Car song song (lệch yaw < 45° hoặc > 135°) bị ngược > 135° ở `lo3`; các lô khác tối đa 47,6%. Ở làn y < −1: Car 27 box hướng 0° và 6 box hướng 180°, nhưng Cyclist chỉ 1 box hướng 0° và 9 box hướng 180°.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo3: L-YAW`, `batch_rule_yaw`: `parallel_pairs_8m = 10`, `flipped_cyclist = 7`, `flipped_rate_parallel = 0.7`). `ket-qua/audit_log.csv` (`P3`, Vòng 2–3, `opened=Y`, `7` lượt): `P3` mở 3 box ban đầu (`pp_id=802, 957, 418`, điểm thấp `0,27–0,37`) phát hiện cả 3 đều là **box ma `E6`** nên chuyển sang mở 2 Cyclist thật có đủ điểm & ảnh camera (`s03f45:p2 pp_id=277` `510 pts sc=0.706`; `s03f45:p34 pp_id=565` `224 pts sc=0.663`), xác nhận trên 7 ảnh camera bị ngược đầu 180° (`L-YAW`); sau sửa soi 2 box trên Task 75 (`s05f24:p9 pp_id=483`, `s04f59:p14 pp_id=817`) thấy đầu xe đạp/máy đã đúng chiều.
- **Ví dụ:** Box thật ngược 180°: `s03f45:p2` (`pp_id=277`), `s03f45:p34` (`pp_id=565`); box ma điểm thấp: `s01f33:p23` (`pp_id=802`), `s03f45:p3` (`pp_id=957`), `s03f45:p29` (`pp_id=418`); xác minh sau sửa `s05f24:p9` (`pp_id=483`) & `s04f59:p14` (`pp_id=817`).
- **Tác động:** 38 box Cyclist của `lo3`; nếu không xoay lại thì hướng đi của Cyclist sai hoàn toàn (E1).
- **Đề nghị:** Đội model kiểm tra quy ước yaw (đầu/đuôi) riêng cho class Cyclist ở lô `lo3`, và lọc giảm box ma điểm thấp (`pp_score < 0,4`).
- **Đã làm:** Chạy `fix_lot.py --class Cyclist --dyaw 3.1416` (38 box) → `lo3_fixed.json`. Sau sửa: tỉ lệ ngược còn 3/10 (30,0%), `batch_report_sau_sua.json` báo `lo3: L-NONE`. `P3` đã xác minh bằng 7 ảnh camera trên CVAT Task 75 (`s05f24:p9 pp_id=483`, `s04f59:p14 pp_id=817`): đầu xe đạp đã đúng chiều, chỉ còn lỗi thừa box / box ma lẻ của model.
