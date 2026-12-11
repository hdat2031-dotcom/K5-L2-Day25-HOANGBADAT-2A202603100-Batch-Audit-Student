# TK-4 · Lô lo3: Cyclist ngược hướng Car song song (L-YAW)

- **Mã:** TK-4
- **Batch:** lo3
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Trong bán kính 8 m, 7/10 (70,0%) cặp Cyclist–Car song song (lệch yaw < 45° hoặc > 135°) bị ngược > 135° ở `lo3`; các lô khác tối đa 47,6%. Ở làn y < −1: Car 27 box hướng 0° và 6 box hướng 180°, nhưng Cyclist chỉ 1 box hướng 0° và 9 box hướng 180°.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo3: L-YAW`, `batch_rule_yaw`: `parallel_pairs_8m = 10`, `flipped_cyclist = 7`, `flipped_rate_parallel = 0.7`). Lưu ý: đường hai chiều khiến Cyclist ngược Car là bình thường ở một số cặp, và hướng đầu–đuôi 180° không suy ra được từ đám điểm LiDAR (PCA chỉ cho trục mod 180°). Bằng chứng hiện chỉ từ script; chưa xem 7 ảnh camera, chưa có dòng nào trong `audit_log.csv` cho `lo3`, nên đây mới là dấu hiệu, chưa phải kết luận.
- **Ví dụ:** `s01f33:p23` (`pp_id=802`, lệch 154° so với Car `p7`), `s03f45:p3` (`pp_id=957`, lệch 176° so với Car `p39`), `s03f45:p29` (`pp_id=418`, lệch 172° so với Car `p39`).
- **Tác động:** 38 box Cyclist của `lo3`; nếu đúng là ngược 180° thì hướng đi của Cyclist sai hoàn toàn (E1).
- **Đề nghị:** Đội model kiểm tra quy ước yaw (đầu/đuôi) cho Cyclist ở lô `lo3`; cần xác nhận bằng ảnh camera trước khi kết luận.
- **Đã làm:** Chạy `fix_lot.py --class Cyclist --dyaw 3.1416` (38 box) → `lo3_fixed.json`. Sau sửa: tỉ lệ ngược còn 3/10 (30,0%), `batch_report_sau_sua.json` báo `lo3: L-NONE`. Còn lại: phép xoay 180° áp cho cả 38 Cyclist, nhưng 3/10 cặp song song vốn đã cùng chiều Car nay bị đảo; nếu ảnh camera cho thấy gốc đúng thì phải hoàn tác. Chưa xác nhận bằng mắt (Task 69 gốc, Task 75 sau sửa).
