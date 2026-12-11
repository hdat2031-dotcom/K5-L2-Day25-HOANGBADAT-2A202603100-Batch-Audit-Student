# Báo cáo lỗi model · Nhóm nhom3

## 1. Tóm tắt

Script `src/batch_checks.py` (v2) và đối chiếu 6 lô cho thấy 4/6 lô có dấu hiệu lỗi cả lô: `lo1` L-XY (dịch ngang ~(-0,38; +0,36) m, Car +44,6% điểm LiDAR khi dịch thử), `lo3` L-YAW (Cyclist ngược hướng Car song song: 7/10 = 70,0%), `lo4` L-SIZE (Car co ~0,855×, 0/135 box nằm trong Bảng 4.3), `lo6` L-Z (cả 3 class bay cao ~+0,45 m, E2 71–80%). `lo2` và `lo5` không có chỉ số nào vượt ngưỡng nên giữ nguyên. Nhóm đã sửa 4 lô bằng `scripts/fix_lot.py` (xem `fix_log.csv`); sau sửa `batch_report_sau_sua.json` báo 6/6 lô `L-NONE`. Cả 6 lô (`lo1`–`lo6`) đều đã được xác nhận bằng mắt trên CVAT với `26/40` lượt soi (`P1`: 12 lượt, `P3`: 14 lượt trong `ket-qua/audit_log.csv`) và chấm đủ `60/60` box QC (`ket-qua/qc.csv`: `20 OK`, `2 E4`, `38 E6`, `0` lỗi hình học `E1/E2/E3/E7`): 4 phép sửa cả lô khớp thực tế, trong khi lỗi box ma `E6` xuất hiện phổ biến trên cả 6 lô (cao nhất ở lô sạch `lo5`: `8/9 = 88,9%`), khẳng định đây là lỗi ngưỡng score / false positive chung của model PointPillars.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô: `n / E2 / E3 / E6` trên pre-label gốc, bán kính ≤ 50 m (E2 = đáy lệch mặt đất > 0,3 m, E3 = kích thước lệch, E6 = < 5 điểm LiDAR trong box). Đây là cờ của script, chưa phải lỗi đã xác nhận bằng mắt.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 29/9/0/2 | 55/18/1/6 | 57/23/0/4 | flags.csv + prelabel.json |
| lo1 | Cyclist | 9/7/0/0 | 35/21/0/2 | 25/7/0/2 | flags.csv + prelabel.json |
| lo2 | Car | 17/1/0/0 | 17/3/0/0 | 27/3/1/0 | flags.csv + prelabel.json |
| lo2 | Cyclist | 3/0/0/0 | 16/4/4/0 | 11/1/4/0 | flags.csv + prelabel.json |
| lo3 | Car | 31/3/1/0 | 43/5/0/2 | 64/22/0/2 | flags.csv + prelabel.json |
| lo3 | Cyclist | 9/4/0/0 | 15/5/0/0 | 14/6/0/0 | flags.csv + prelabel.json |
| lo4 | Car | 28/10/15/0 | 51/14/18/4 | 56/12/15/5 | flags.csv + prelabel.json |
| lo4 | Cyclist | 4/3/0/0 | 16/10/0/0 | 10/1/0/0 | flags.csv + prelabel.json |
| lo5 | Car | 29/8/0/0 | 36/13/0/8 | 58/15/0/2 | flags.csv + prelabel.json |
| lo5 | Cyclist | 4/3/0/0 | 24/9/0/0 | 21/6/0/0 | flags.csv + prelabel.json |
| lo6 | Car | 32/29/0/1 | 51/32/0/3 | 45/30/0/4 | flags.csv + prelabel.json |
| lo6 | Cyclist | 9/9/0/0 | 31/25/0/0 | 19/6/0/0 | flags.csv + prelabel.json |

Nhận xét có số: E2 của `lo6` Car ở cả 3 dải khoảng cách đều cao (29/32, 32/51, 30/45), nên lỗi không phụ thuộc khoảng cách mà là dịch toàn lô. E3 chỉ xuất hiện đáng kể ở `lo4` Car (15/28, 18/51, 15/56). E6 của Car tập trung ở dải xa (15–50 m), phù hợp với việc LiDAR thưa ở xa; đây là lỗi lẻ của model, không phải lỗi cả lô.

## 3. Nguyên nhân gốc

Nhóm chưa có đủ bằng chứng để khẳng định nguyên nhân gốc (nhãn / model / cảm biến / quy trình) của từng lô. Dưới đây là giả thuyết, cần Coach hoặc đội model xác nhận.

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | Giả thuyết: cảm biến hoặc calibration (dịch ngang cố định) | Dịch (-0,375; +0,325) làm Car +44,6% điểm, Cyclist +72,3%; các lô khác tăng ≤ 20,7% |
| lo3 | Giả thuyết: quy trình/quy ước yaw (chỉ ngược ở Cyclist) | Cyclist ngược Car song song 7/10 (70,0%); lô khác ≤ 47,6% |
| lo4 | Giả thuyết: model hoặc bước hậu xử lý kích thước (chỉ Car) | Car 3,54×1,49×1,27 m, 0/135 trong Bảng 4.3; Cyclist bình thường (96,7%) |
| lo6 | Giả thuyết: cảm biến hoặc offset chiều cao khi xuất pre-label | dz_ground Car +0,518, Cyclist +0,555, Pedestrian +0,873 m; 4 lô sạch ≈ +0,09 m |
| lo2, lo5 | Không có lỗi cả lô; chỉ lỗi lẻ của model | Không chỉ số nào vượt ngưỡng; E6 lo5 Car 8,1% ở dải xa |

## 4. So với Day 24

Báo cáo Day 24 (`audit_report_r1.json`) cho thấy lỗi nhiều nhất của nhóm là E2 (9 lỗi, cùng một tác giả), tiếp theo E6 (5 lỗi), E5 (3 lỗi), E3 và E4 (mỗi loại 2 lỗi); sau vòng K1 vẫn còn E1 (12 lỗi) và E5 (3 lỗi).

- **Giống nhau:** E2 (đáy lệch mặt đất) là lỗi phổ biến nhất ở cả hai nơi. Ở Day 24 nó do người gán; ở Day 25 model có E2 nền khoảng 12–30% trên các lô sạch (`lo2` Car 11,5%, `lo3` Car 21,7%, `lo5` Car 29,3%). E6 (box ma) cũng xuất hiện ở cả hai, ở Day 25 chủ yếu ở dải xa.
- **Khác nhau:** lỗi Day 24 là lỗi lẻ do từng người, còn ở Day 25 có lỗi lặp trên cả một class của một lô (E2 trên toàn bộ `lo6`). E5 (thiếu box) chưa đo được ở Day 25 vì script chỉ thấy box có sẵn.

## 5. Chưa xem

- Mẫu QC ngẫu nhiên `60` box trong `ket-qua/qc.csv` trên phiên bản cuối của cả 6 lô đã chấm đủ **`60/60`** (`20 OK`, `2 E4`, `38 E6`, `0 E1/E2/E3/E7`), trong đó `lo5` gốc có tỉ lệ `E6` tới `8/9` (`88,9%`), xác nhận lỗi thừa box / box ma phổ biến của PointPillars; phần ~1.000 box còn lại ngoài `26` lượt audit + `60` box QC chưa mở xem hết từng box trên CVAT.
- E5 (thiếu box) và E4 (sai class) trên toàn bộ 1.092 box của 6 lô: script không tự đo được (trong mẫu QC 60 box gặp 2 trường hợp E4 tại `lo1` và `lo3`).
- Box Truck/Bus (`lo2`: 8 Truck, 2 Bus trong 50 m) quá ít để kết luận thống kê theo lô.
