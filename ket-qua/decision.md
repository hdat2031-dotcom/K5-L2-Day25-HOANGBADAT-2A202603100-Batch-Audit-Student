# Quyết định cho 6 batch · Nhóm nhom3

**TRẠNG THÁI: CHỜ CHẤM 60 BOX QC (`qc.csv`).** Toàn bộ 6 lô (`lo1`–`lo6`) đã được xác nhận bằng mắt trên CVAT với **`26/40` lượt soi** (`P1`: 12 lượt, `P3`: 14 lượt trong `audit_log.csv`, còn dư `14` lượt): mọi phép sửa cả lô đều khớp thực tế; phần còn lại là lỗi thừa box / box ma lẻ lặp chung giữa các lô của model. Các quyết định dự kiến dưới đây cần đối chiếu lại sau khi chấm xong 60 box trong `ket-qua/qc.csv`.

Seed QC: `random.seed("nhom3")` · lệnh: `python scripts/qc_sample.py draw data --group nhom3 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 10, lo2 8, lo3 11, lo4 10, lo5 9, lo6 12), đã rút nhưng chưa chấm.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release (tạm) | L-XY, đã sửa dx −0,38 dy +0,36 | chưa chấm | chưa chấm | không ghi (Release) | Car +44,6% điểm; sau sửa shift 0,0, 6/6 L-NONE; soi 5 box (V2 P1 64/72/823; V3 P3 978/49: 1760/1022 pts OK) |
| lo2 | Release (tạm) | L-NONE, không sửa | chưa chấm | chưa chấm | không ghi (Release) | Car 4,39×1,83×1,56, E2 11,5%, E6 0%; P1 soi 2 box gốc: ôm chuẩn |
| lo3 | Release (tạm) | L-YAW, đã xoay Cyclist 3,1416 rad | chưa chấm | chưa chấm | không ghi (Release) | ngược 7/10 → 3/10; P3 soi 7 box: 3 box ma E6 (802/957/418), 2 E1 thật (277/565) trên 7 cam; V3 (483/817) OK |
| lo4 | Release (tạm) | L-SIZE, đã nhân 1,17 giữ đáy | chưa chấm | chưa chấm | không ghi (Release) | Car 3,54×1,49×1,27 → 4,14×1,74×1,49 (60,7% B4.3); P3 soi 5 box: 1 E6 (255), 2 E3 thật (792/691); V3 (405/638) OK |
| lo5 | Release (tạm) | L-NONE, không sửa | chưa chấm | chưa chấm | không ghi (Release) | P1 soi 2 box: 0 lỗi; E6 Car 8,1% ở dải xa là lỗi lẻ của model |
| lo6 | Release (tạm) | L-Z, đã sửa dz −0,45 | chưa chấm | chưa chấm | không ghi (Release) | dz_ground Car +0,518 → +0,068; P1 soi 5 box: đáy chạm đường |

Luật quyết định nhóm dùng: giữ nguyên luật trong README (xét trên bản sau sửa; còn lỗi cả lô → Rework; bằng chứng mơ hồ → Hold; lỗi thừa box / box ma lẻ giống nhau giữa các lô cùng model → ghi phiếu lỗi / báo cáo lỗi model, lô vẫn Release). Nếu kết quả chấm 60 box `qc.csv` phát hiện thêm lỗi hệ thống mới thì cập nhật trước khi gắn `lock-d25`.
