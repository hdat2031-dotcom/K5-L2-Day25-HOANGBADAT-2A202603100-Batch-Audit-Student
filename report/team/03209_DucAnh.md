# Báo cáo cá nhân · Nguyễn Đức Anh · P2 · MSSV `03209` (5 số cuối của `2A202603209`)

Phần việc của tôi gồm script và số liệu cho cả sáu lô. Ở các vòng T4, phần tôi được giao là đọc báo cáo `lo3–lo4` (vòng 1), kiểm tra/sửa `lo1–lo2` (vòng 2), và xác minh `lo5–lo6` (vòng 3). Tôi đã kiểm/sửa task CVAT `lo1–lo2`; bản xuất lần lượt có 69 và 116 cuboid. Các lượt P2 và lý do thay đổi box chưa được ghi vào `audit_log.csv`, nên phần báo cáo không gán thêm chi tiết box chưa có trong nhật ký.

## T1 · Mốc đối chiếu

Tôi chạy PointPillars cho frame `s04f01` bằng cấu hình Day14 của nhóm, được 25 box (24 Car, 1 Cyclist). `checks.py` Day24 gắn 16 cờ: 9 E2, 5 E7, 1 E3 và 1 E6. So với snapshot Day24 v1 `r2_L1_K2.csv`, chi phí sửa ước tính là 11,0 box-equivalent trên 20 box tham chiếu, tương đương tiết kiệm 45% so với vẽ từ đầu. Đây là độ lệch với bản tham chiếu, chưa phải chi phí chỉnh sửa thực tế trên CVAT.

Tôi đã tạo task CVAT `D25-NHOM3-T1-s04f01` (task 45, job 48), đẩy 25 cuboid pre-label và xuất snapshot sau lượt kiểm/sửa. Snapshot cuối có 23 cuboid, 22 trong bán kính 50 m. Ba phép so sánh cho kết quả:

- Pre-label → CVAT cuối: giữ 15, sửa 2, xóa 8, thêm 5; chi phí 8,4 trên 22 box cuối, tiết kiệm 61,8% so với vẽ từ đầu.
- Pre-label → Day24 v1 (`r2_L1_K2.csv`): giữ 9, sửa 6, xóa 10, thêm 5; chi phí 11,0 trên 20 box tham chiếu, tiết kiệm 45,0%.
- CVAT cuối → Day24 v1: giữ 9, sửa 10, xóa 3, thêm 1; chi phí còn lại 6,9 trên 20 box tham chiếu, tiết kiệm 65,5% so với vẽ từ đầu.

## Exit ticket

1. **Lỗi cả lô so với lỗi một box:** `lo1` có cảnh báo cả lô `L-XY`: trên 141 Car, phép dịch thử làm số điểm trong box tăng từ 25.086 lên 36.281 (+44,6%); 69 Cyclist tăng 5.164 lên 8.895 (+72,3%). Riêng box `s04f15:p1` (`pp_id=64`) tăng 894 → 2.788 điểm. Số của một box cho thấy ví dụ cụ thể; mức tăng lặp trên cả class mới là bằng chứng cho giả thuyết lỗi cả lô. Cần xác nhận box trên CVAT trước khi kết luận cuối.
2. **Giữ hay hoàn tác sau sửa:** Với `lo6`, nhật ký sửa ghi Car E2 giảm từ 77,8% xuống 27,3%; `batch_report_sau_sua.json` không còn cờ lô. Nhật ký cũng ghi hai box khác sau sửa (`s01f43:p10` và `s01f43:p23`) được P1 đánh dấu OK. Đây là bằng chứng nhóm đang giữ phép sửa `dz=-0,45`; tôi chưa trực tiếp xem CVAT, nên kết luận cá nhân cuối cần dựa trên kiểm tra box của người phụ trách. Cách xác minh là chọn box khác ngoài mẫu đã dùng để ước lượng phép sửa và đối chiếu đáy box với mặt đường.
3. **Nếu lô sau sửa chỉ có 7 box đủ điều kiện QC:** Chọn **Hold** vì không đạt mức tối thiểu 8 box của lô. Ghi nguyên nhân thiếu mẫu trong `diagnosis.json`, trường `qc_shortfall` (ví dụ: `Còn 7 box trong bán kính 50 m sau sửa`) và giải thích trong `decision.md`.

## Một điều tôi điều chỉnh

Tôi không xem một box bất thường là đủ để gắn lỗi cả lô. Ở `lo1`, bằng chứng mạnh hơn là cùng phép dịch thử giúp cả Car và Cyclist tăng điểm LiDAR đáng kể; đồng thời vẫn phải chờ xác minh trực quan theo phân công T4. Phần box và CVAT đang chờ người phụ trách cập nhật nhật ký.
