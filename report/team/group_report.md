# Báo cáo nhóm · Day 25 · nhom3 · L2

## Phân công

Nhóm có ba thành viên; đối chiếu phân công tại [TEAM.md](../../TEAM.md). Đức Anh (P2) phụ trách script và số liệu cho cả sáu lô. Ở T4, P2 được giao đọc `lo3–lo4` ở vòng 1, kiểm tra/sửa `lo1–lo2` ở vòng 2, rồi xác minh `lo5–lo6` ở vòng 3. Nhật ký hiện có ghi các lượt mở của P1; phần kiểm tra box trên CVAT và QC vẫn chờ người phụ trách hoàn tất.

## Kết quả script trên sáu lô

`batch_report.json` và `flags.csv` ghi nhận bốn cảnh báo cả lô. Đây là kết quả sàng lọc tự động, cần được đối chiếu box trước khi chốt kết luận.

| Lô | Cảnh báo ban đầu | Bằng chứng chính | Tệp sửa có sẵn | Trạng thái kiểm tra box / QC |
|---|---|---|---|---|
| lo1 | L-XY | Dịch thử tăng điểm Car 25.086 → 36.281 (+44,6%), Cyclist 5.164 → 8.895 (+72,3%) | `lo1_fixed.json` (sửa tự động) | Người dùng đã kiểm/sửa task 43; CSV mới có 69 cuboid. Nhật ký chưa có lượt P2 vòng 2 hoặc lý do box bị xóa/sửa |
| lo2 | L-NONE | Không có quy tắc lô vượt ngưỡng | — | Người dùng đã kiểm/sửa task 44; CSV mới có 116 cuboid. Nhật ký chưa có lượt P2 vòng 2 hoặc lý do box bị xóa/sửa |
| lo3 | L-YAW | 7/10 cặp Cyclist–Car song song lệch yaw trên 135° (70%) | `lo3_fixed.json` | Cần xác nhận bằng camera; P2 được giao đọc báo cáo ở vòng 1 |
| lo4 | L-SIZE | Car: trung vị 3,540 × 1,486 × 1,274 m; 0/135 trong Bảng 4.3; E3 35,6% | `lo4_fixed.json` | Cần đối chiếu box; P2 được giao đọc báo cáo ở vòng 1 |
| lo5 | L-NONE | Không có quy tắc lô vượt ngưỡng | — | Chưa có lượt xác minh vòng 3 trong nhật ký hiện tại |
| lo6 | L-Z | Car: median(base−ground) +0,518 m, E2 77,8%; Cyclist +0,555 m, E2 71,4% | `lo6_fixed.json` | Nhật ký ghi P1 xác minh hai box sau sửa là OK |

Trong `batch_report_sau_sua.json`, cả sáu lô hiện là `L-NONE`. Chỉ số sau sửa là bằng chứng của script; chưa đủ để thay cho xác minh trực quan hay kết quả QC.

## T1 · Mốc Day24

P2 chạy PointPillars cho `s04f01`: 25 box (24 Car, 1 Cyclist). `checks.py` của Day24 gắn 16 cờ: 9 E2, 5 E7, 1 E3, 1 E6. Task CVAT `D25-NHOM3-T1-s04f01` (task 45, job 48) được tạo, nạp 25 pre-label và đã kiểm/sửa; snapshot cuối có 23 cuboid, trong đó 22 nằm trong bán kính 50 m.

| So sánh | Chi tiết | Chi phí sửa | Vẽ từ đầu | Tiết kiệm |
|---|---|---:|---:|---:|
| Pre-label → CVAT cuối | 25 → 22 trong 50 m; giữ 15, sửa 2, xóa 8, thêm 5 | 8,4 | 22 | 61,8% |
| Pre-label → Day24 v1 (`r2_L1_K2.csv`) | 25 → 20; giữ 9, sửa 6, xóa 10, thêm 5 | 11,0 | 20 | 45,0% |
| CVAT cuối → Day24 v1 | 22 → 20; giữ 9, sửa 10, xóa 3, thêm 1 | 6,9 | 20 | 65,5% |

Các snapshot CVAT của hai task P2 đã lưu ở `local/lo1_cvat_final.csv` (69 cuboid) và `local/lo2_cvat_final.csv` (116 cuboid). Export task 44 có một box nghiêng được ghi riêng trong `local/lo2_tilts_final.csv`; file CSV chuẩn không chứa roll/pitch.

## Nhật ký, QC và quyết định

`audit_log.csv` hiện có 21 lượt `opened=Y`: `lo1` 2, `lo3` 7, `lo4` 5, `lo5` 2, `lo6` 5; chưa có lượt nào ghi mã vai P2, dù P2 đã báo hoàn tất kiểm/sửa `lo1–lo2`. Chưa thấy `qc.csv`, `decision.md`, hoặc `diagnosis.json` trong `ket-qua/`, nên báo cáo chưa thể ghi kết quả QC hoặc quyết định Release/Hold/Rework. Cần bổ sung nhật ký chi tiết theo những box đã mở và hoàn tất QC/decision trước khi khóa hồ sơ, rồi rà ngân sách 40 lượt.

## Dẫn chứng và việc cần hoàn tất

- Chẩn đoán, ngưỡng và cảnh báo nhầm: [`ket-qua/script_note.md`](../../ket-qua/script_note.md).
- Từng box bị gắn cờ: [`ket-qua/flags.csv`](../../ket-qua/flags.csv).
- Tham số sửa và bằng chứng trước/sau: [`ket-qua/fix_log.csv`](../../ket-qua/fix_log.csv).
- Phân bố lỗi theo class và khoảng cách: [`ket-qua/model_defect_report.md`](../../ket-qua/model_defect_report.md).
- Kết luận box, QC, quyết định, và điều nhóm bỏ sót sau phản biện: bổ sung sau khi có kết quả CVAT, `qc.csv`, `decision.md` và nội dung T7–T8.
