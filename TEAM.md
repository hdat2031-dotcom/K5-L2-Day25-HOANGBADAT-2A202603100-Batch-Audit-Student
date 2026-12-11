# TEAM · Day 25

- Mã nhóm: nhom3
- Lớp: L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03100 | Hoàng Bá Đạt | P1 | Nhóm trưởng, hướng dẫn & kế hoạch (`audit_plan.md`), `prelabel_report.md`, `script_note.md`, phiếu `TK-3.md`, điều phối QC & quyết định (`decision.md`, `diagnosis.json`), giữ mốc Git (`15:00`, `lock-d25`, `submit-d25`), trình bày phản biện |
| 03209 | Nguyễn Đức Anh | P2 | Phụ trách script (`src/batch_checks.py`, `batch_report.json`, `flags.csv`), chạy tool T1 (`pp_prelabel`, `cost`), chạy sửa lô (`fix_lot.py`, `fix_log.csv`), thống kê T5 & phiếu `TK-2.md`, chạy `qc_sample summary`, viết `group_report.md` & số liệu phản biện |
| 03098 | Nguyễn Hồng Sơn | P3 | Vận hành Docker/CVAT chủ lực, xử lý 10 box T1, phụ trách nhật ký mở box (`audit_log.csv`, giữ trần 40 lượt soi), viết `model_defect_report.md` & phiếu `TK-1.md`, hỗ trợ gom `qc.csv`, dựng 5 slide `present.pdf` |

> **Quy ước MSSV theo Coach:** Đã chuẩn hóa cột `MSSV` ở bảng trên sang **5 số cuối** (`03100`, `03209`, `03098`) chỉ gồm chữ số (`[0-9]+`) để khớp kiểm tra của `labkit/git_gate.py` và tên tệp báo cáo cá nhân `report/team/03100_HoangBaDat.md`, `03209_NguyenDucAnh.md`, `03098_NguyenHongSon.md`.

## Chia vòng

**Nhóm 3 người** *(Nhóm đang áp dụng bảng này)*

| Vòng | P1 (Đạt) | P2 (Đức Anh) | P3 (Sơn) |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Hoàng Bá Đạt |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Đức Anh |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Sơn (giữ `audit_log.csv`, T5) · P2 · Đức Anh (giữ `fix_log.csv`) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P1 · Hoàng Bá Đạt (điều phối, `decision.md`, `diagnosis.json`) · chia đều 20 box/người |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P1 · Đạt (nhắc giờ, soát `labkit`, tên tệp) · P3 · Sơn (dựng 5 slide `present.pdf`) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

## Phân công chi tiết theo từng chặng (14:00–18:00)

| Chặng | P1 · Hoàng Bá Đạt (Nhóm trưởng / Máy chung) | P2 · Đức Anh (Script & Dữ liệu) | P3 · Sơn (Docker/CVAT & Nhật ký) |
| --- | --- | --- | --- |
| **14:00–14:10 · Nhận lô** | Giải nén đủ 6 lô `data/lo1…lo6`, chốt `TEAM.md`, đồng bộ Git | Giải nén đủ 6 lô `data/lo1…lo6` chuẩn bị code T3, chạy `check_setup.py` | Bật Docker + CVAT (`localhost:8080`), tạo task CVAT 3D cho các lô được giao |
| **14:10–14:40 · T1 (Mốc đối chiếu)** | Tổng hợp kết quả 3 lệnh `cost` và viết `ket-qua/prelabel_report.md` | Chạy `pp_prelabel.py` (Day 14), đẩy lên CVAT, chạy `to-csv`, `fetch-job`, 3 lệnh `cost`, `checks.py` Day 24 | Mở task T1 trên CVAT, xử lý 10 box đầu theo `pp_id` (giữ/sửa/xóa, ghi vật bị sót), lưu job |
| **14:40–15:00 · T2 (Kế hoạch — Push < 15:00)** | Chạy `check_setup.py --data data --counts`, viết `ket-qua/audit_plan.md`, chạy `labkit --checkpoint plan` & **push trước 15:00** | Chốt chỉ số & ngưỡng quy tắc script với P1 để ghi vào `audit_plan.md` | Rà soát phân bổ 40 lượt soi, chuẩn bị sẵn `audit_log.csv`, `fix_log.csv` và các task CVAT `lo1…lo6` |
| **15:00–15:50 · T3 (Script đo cả lô)** | Đối chiếu quy tắc với `audit_plan.md`, viết `ket-qua/script_note.md`, chạy `labkit --checkpoint script` | Code các `batch_rule_*` trong `src/batch_checks.py` (size, độ cao đáy, tâm điểm, Cyclist ngược chiều, tỉ lệ cờ E), xuất `batch_report.json` & `flags.csv` | Dựng sẵn khung `model_defect_report.md` & `TK-1..TK-3`, đọc trước `batch_report.json` nháp để chọn box đáng ngờ nhất |
| **15:50–16:45 · T4 (Mở box, sửa, xác minh)** | Xoay 3 vòng (2 lô/vòng), soát `audit_report.py` và chạy `labkit --checkpoint audit` | Xoay 3 vòng (2 lô/vòng), chạy `scripts/fix_lot.py` xuất thử `local/` → chốt `lo<n>_fixed.json`, ghi `fix_log.csv`, chạy `batch_checks.py --fixed ket-qua` | Xoay 3 vòng (2 lô/vòng), vận hành CVAT soi box & đẩy bản sửa kiểm tra, giữ chặt `audit_log.csv` (tổng `opened=Y` ≤ 40) |
| **16:45–17:10 · T5 (Báo cáo lỗi model)** | Viết phiếu `ket-qua/tickets/TK-3.md`, rà soát nguyên nhân gốc và đủ bằng chứng frame/box | Xuất số liệu bảng `class × khoảng cách × lô`, viết phiếu `ket-qua/tickets/TK-2.md` | Viết chính `ket-qua/model_defect_report.md` và phiếu `ket-qua/tickets/TK-1.md` |
| **17:10–17:25 · T6 (QC & Khóa `lock-d25`)** | Chạy `qc_sample.py draw` (chia **20 box/người**), chấm 20 box, chốt `decision.md` & `diagnosis.json`, chạy `labkit --checkpoint lock` & push tag **`lock-d25`** đúng **17:25** | Chấm 20 box QC, chạy `qc_sample.py summary`, rà soát định dạng `diagnosis.json` (`final_file`, `root_cause`, `qc_shortfall`) | Chấm 20 box QC, điều phối CVAT & gom kết quả vào `qc.csv` (không sửa `lot_sha256`) |
| **17:25–18:00 · T7–T8 (Phản biện & `submit-d25`)** | Trình bày 3 phút, điền `verdict_revised.json` (nếu đổi phán quyết), chạy `labkit --checkpoint submit` & push **`submit-d25`** | Viết `report/team/group_report.md`, chuẩn bị số liệu chất vấn/phản biện từ `audit_log`, `batch_report`, `qc.csv` | Dựng 5 slide `ket-qua/present.pdf` (chỉ bảng/biểu đồ/sơ đồ, không ảnh raw) |
| **Việc cá nhân bắt buộc (cả 3 người)** | Viết `report/team/03100_HoangBaDat.md` + 3 câu exit ticket + 1 quyết định đã đổi (Slide 4) + nộp link LMS | Viết `report/team/03209_NguyenDucAnh.md` + 3 câu exit ticket + 1 quyết định đã đổi (Slide 4) + nộp link LMS | Viết `report/team/03098_NguyenHongSon.md` + 3 câu exit ticket + 1 quyết định đã đổi (Slide 4) + nộp link LMS |

### Nguyên tắc chống xung đột Git
- Mỗi tệp trong `ket-qua/` chỉ có **1 người sửa trực tiếp** theo bảng trên; các thành viên khác gửi số liệu hoặc nhập tại máy chung rồi `git pull` trước khi sửa.
- Không commit `data/`, `local/`, `*.enc`, ảnh camera, LiDAR, ZIP hay mật khẩu CVAT.
