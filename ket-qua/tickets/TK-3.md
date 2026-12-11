# TK-3 · Lô lo6 bị nâng độ cao đồng loạt ~+0,45 m trên cả 3 class (L-Z)

- **Mã:** TK-3
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ 192 box 3D của `lo6` (128 Car, 59 Cyclist, 5 Pedestrian trong bán kính 50 m) bị nâng cao đồng loạt khoảng `+0,45 m` so với mặt đường (`Car median_base = -1,23 m`, `dz_ground = +0,518 m`, `E2 = 77,8%` trên box có mặt đất; `Cyclist median_base = -0,89 m`, `dz_ground = +0,555 m`, `E2 = 71,4%`; `Pedestrian median_base = -0,852 m`, `dz_ground = +0,873 m`, `E2 = 80,0%`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo6:L-Z`, `batch_rule_base`); `ket-qua/audit_log.csv` dòng 4–6 (`P1`, Vòng 2, `opened=Y`, xem góc nhìn bên Side view trên CVAT thấy đáy hộp bay lơ lửng ~0,45–0,50 m trên mặt đường ở cả Car và Cyclist); đối chiếu 4 lô `lo2, lo3, lo4, lo5` có trung vị `base - ground_z` là `+0,085 m` (Car) và `+0,090 m` (Cyclist).
- **Ví dụ:** `s05f41:p7` (`pp_id=500`, Car, `dz_ground=+0,57 m`), `s04f47:p8` (`pp_id=558`, Car, `dz_ground=+0,60 m`), `s01f43:p5` (`pp_id=487`, Cyclist, `dz_ground=+0,36 m`).
- **Tác động:** 192 box (100% lô, cả 3 class Car/Cyclist/Pedestrian); nếu Release bản gốc sẽ làm sai hoàn toàn cao độ 3D, vượt ngưỡng `E2 (> 0,3 m)` trên >70% box và làm hỏng bước huấn luyện/đánh giá tọa độ `z`.
- **Đề nghị:** Đội model/pipeline kiểm tra lại tham số bù chiều cao cảm biến LiDAR (`z` offset / quy đổi tâm box vs đáy box) ở bước xuất pre-label cho lô `lo6` trước khi đẩy lên CVAT.
- **Đã làm:** Nhóm đã chạy `python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45` (ghi `ket-qua/fix_log.csv`); sau sửa `ket-qua/batch_report_sau_sua.json` hết cờ (`lo6: L-NONE`), `Car median_base` về `-1,68 m` (`dz_ground=+0,068 m`), `E2` trên Car giảm từ `71,1%` (`77,8%` có mặt đất) xuống `27,3%` (`29,9%` có mặt đất), tổng điểm LiDAR trong box đạt cực đại (`45.884`). Còn lại lỗi lẻ tự nhiên của model (`E6 = 5,5%` trên Car) và đã xác minh mắt Vòng 3 trên 2 box khác tại `D25-NHOM3-lo6-fixed` (`s01f43:p10` `pp_id=185` Car, `s01f43:p23` `pp_id=99` Cyclist): cả 2 đều chạm sát mặt đường (OK).
