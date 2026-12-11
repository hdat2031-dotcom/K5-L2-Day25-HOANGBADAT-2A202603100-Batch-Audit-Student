# Kế hoạch kiểm định · Nhóm <nhom3>

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` · Sai độ cao cả lô):** Ít nhất một lô bị lệch độ cao đồng loạt trên class `Car` (hoặc nhiều class) do sai độ dịch trục `z` khi tạo pre-label. **Bác bỏ nếu** ở cả 6 lô, mọi class có `n ≥ 5` trong bán kính 50 m đều có `|median(z − h/2) − REF_BASE| ≤ 0,25 m` và `|median(base − ground_z)| ≤ 0,25 m`, đồng thời mở xem góc nhìn bên (side view) trên CVAT không thấy box bay/chìm đồng loạt.
- **H2 (`L-SIZE` · Sai kích thước cả lô):** Ít nhất một lô bị co giãn kích thước đồng loạt trên một class chính (`Car`, `Truck`, `Cyclist`, hoặc `Pedestrian`) do sai hệ số tỉ lệ. **Bác bỏ nếu** ở cả 6 lô, mọi class có `n ≥ 5` đều có tỉ lệ box nằm trong Bảng 4.3 `≥ 70%`, trung vị `(l, w, h)` không lệch quá `15%` so với trung vị các lô còn lại và so với Bảng 4.3, đồng thời xem 2–3 box trên CVAT thấy khung ôm sát cụm điểm LiDAR.
- **H3 (`L-YAW` · Ngược hướng cả class):** Ít nhất một lô có lỗi quay ngược đầu (`~180°`) trên một class (đặc biệt `Cyclist` hoặc `Car`) do lệch quy ước góc `yaw`. **Bác bỏ nếu** ở cả 6 lô, tỉ lệ `Cyclist` lệch `yaw > 135°` so với `Car` gần nhất trong 8 m đều `< 50%` (khi có `n ≥ 5` cặp) và kiểm tra ≥ 2 box kèm 7 ảnh camera trên CVAT cho thấy mũi tên hướng trùng chiều xe/người thực tế.
- **H4 (`L-XY` · Lệch vị trí ngang trên mặt bằng):** Ít nhất một lô bị dịch ngang `(x, y)` hệ thống khiến tâm box lệch khỏi cụm điểm LiDAR của vật thể. **Bác bỏ nếu** ở cả 6 lô, trung vị độ lệch giữa tâm box và tâm cụm điểm LiDAR bên trong (`ctx.points_in`, xét box có `≥ 5` điểm, `n ≥ 5` box/class) đều `≤ 0,30 m` theo trục `x, y` và không xuất hiện vector dịch đồng hướng trên góc nhìn từ trên xuống (BEV) trong CVAT.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box (`z − h/2`) và trung vị `base − ground_z` (`ctx.ground_z`) | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | Đáy tham chiếu `REF_BASE` trong README và mặt đất quanh box `ground_z` | `|median(base) − REF_BASE| > 0,25 m` hoặc `|median(base − ground_z)| > 0,25 m` và lệch rõ hơn các lô khác (`L-Z`) |
| Trung vị dài × rộng × cao (`l, w, h`) và tỉ lệ box nằm trong Bảng 4.3 | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | Khoảng kích thước hợp lý Bảng 4.3 (`SIZES`) và trung vị 6 lô | Tỉ lệ trong Bảng 4.3 `< 70%` hoặc trung vị một cạnh lệch `> 15%` so với các lô khác (`L-SIZE`) |
| Trung vị độ lệch tâm ngang (`dx, dy` và khoảng cách ngang) giữa tâm box và tâm điểm `ctx.points_in` | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5` box có ≥ 5 điểm) | Tâm cụm điểm LiDAR thật bên trong box và trung vị các lô khác | `hypot(median_dx, median_dy) > 0,30 m` (có hướng dịch nhất quán trên cả class) (`L-XY`) |
| Tỉ lệ `Cyclist` quay ngược hướng (lệch `yaw > 135°`) so với `Car` gần nhất trong 8 m (`ctx.neighbors`) | Cyclist (`n ≥ 5` cặp có Car trong 8 m) | Hướng `yaw` của Car cùng tuyến đường lân cận (sàng lọc; cần ảnh camera xác nhận) | Tỉ lệ quay ngược `≥ 50%` (`L-YAW`, bắt buộc kiểm tra ≥ 2 box trên 7 ảnh camera) |
| Tỉ lệ box bị gắn cờ theo từng mã lỗi `E2`, `E3`, `E6` (`rule_base`, `rule_size`, `rule_points`) | Tất cả class (`n ≥ 5`, bán kính ≤ 50 m) | Ngưỡng từng box Day 24 và so sánh giữa 6 lô | Tỉ lệ `E2` hoặc `E3` `≥ 40%` (củng cố `L-Z`/`L-SIZE`), hoặc tỉ lệ `E6` vượt trội bất thường so với 5 lô còn lại (`L-OTHER`, mở kiểm chứng) |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

*(Ghi chú trước 15:00: T1 thực hiện trên 1 frame Day 24 nên `T1 đã mở` = 0 cho `lo1`…`lo6`. Lúc 14:40 sau khi chạy `check_setup.py --data data --counts`, nhóm có thể cân chỉnh lại cột `Dự phòng` giữa các lô nhưng luôn giữ tổng cộng bằng đúng **40**. Lô sạch không phải sửa sẽ chuyển lượt Vòng 3 dư sang quỹ Dự phòng chung, tổng `opened=Y` cả nhóm luôn ≤ 40).*

Cách rút box: Với lô **có cảnh báo từ script**, mở tối đa 3 box ở Vòng 2 gồm 2 box lệch nặng nhất theo `flags.csv` (trong bán kính ≤ 35 m có đủ điểm LiDAR để nhìn rõ) + 1 box đại diện ở giữa phân phối; sau khi sửa, mở ít nhất 2 box khác ở Vòng 3 (chọn bằng seed nhóm, khác hoàn toàn các box đã mở ở Vòng 2) để xác minh. Với lô **không bị cảnh báo**, mở 2 box ngẫu nhiên (chọn theo seed cố định của nhóm, ưu tiên class nhiều box nhất trong 50 m) để kiểm tra chéo tránh bỏ sót.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa **3 box**, xem đồng thời góc nhìn bên (side view), góc nhìn từ trên xuống (BEV) và 7 ảnh camera để xác nhận trước khi sửa cả batch. Nếu ≥ 2/3 box đều đúng thực tế (cảnh báo do vật bị che/ít điểm/xe đặc thù) → dừng mở thêm, ghi cảnh báo nhầm vào `script_note.md`.
- **Coi batch không có lỗi hàng loạt (`L-NONE`):** khi không có quy tắc `batch_rule_*` nào vượt ngưỡng, phân phối kích thước/độ cao/tâm tương đồng các lô khác, và vẫn mở ngẫu nhiên **2 box** để tránh bỏ sót. Nếu cả 2 box không có cùng một sai lệch hệ thống → dừng (lỗi lẻ nếu gặp chỉ ghi vào phiếu lỗi).
- **Kết luận là lỗi hàng loạt (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`, `L-OTHER`):** khi hội đủ 3 điều kiện: (1) chỉ số script vượt ngưỡng trên một class có `n ≥ 5` và lệch rõ hơn hẳn các lô còn lại, (2) ít nhất 2/3 box mở xem trên CVAT (kèm view bên/camera) cùng lặp một hướng và biên độ sai lệch khớp số đo script, và (3) sau khi chạy `fix_lot.py`, báo cáo `batch_report_sau_sua.json` hết cờ và kiểm chứng đạt trên ít nhất **2 box khác** ở Vòng 3. Nếu phép sửa làm chỉ số tệ hơn → hoàn tác ngay và bỏ bản thử khỏi `ket-qua/`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

thay đổi 19:25: thống nhất mã nhóm là `nhom3` (tiêu đề dòng 1 ghi `<nhom3>` do gõ nhầm dấu ngoặc), không đổi nội dung kế hoạch vì chỉ sửa cách ghi mã nhóm.
