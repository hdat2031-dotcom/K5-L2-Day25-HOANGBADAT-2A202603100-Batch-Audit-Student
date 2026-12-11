# Pre-label có tiết kiệm công không · Nhóm nhom3

Frame Day 24 đã đo: `s01f12` · bản CSV sau khi sửa: `local/t1_final.csv` *(xuất từ CVAT Task 77 / Job 78, đối chiếu với `local/day24_v1.csv` = `r2_L2_K2.csv`)* · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f12`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 8 | 2 | 14 | 1 | 6,2 |
| pre-label → Day 24 v1 | 7 | 2 | 15 | 1 | 6,5 |
| bản bạn sửa → Day 24 v1 | 7 | 2 | 2 | 1 | 2,6 |

Vẽ mới toàn bộ tốn 1 × số box (`11` công cho `t1_final.csv`; `10` công cho `day24_v1.csv` trong bán kính `50 m`). Sửa pre-label tiết kiệm được: **`0,436` (43,6%)** theo `pre-label → bản bạn sửa` (`6,2` so với `11` công) và **`0,350` (35,0%)** theo `pre-label → Day 24 v1` (`6,5` so với `10` công). Sau khi sửa trên CVAT (`bản bạn sửa → Day 24 v1`), công lệch còn **`2,6`** (giảm từ `6,5`, tương ứng `tiet_kiem = 0,740`; phần chênh còn lại gồm `p6` giữ/xoay ở `(11,08, 26,27)` và hộp `Bus` tự vẽ ở `(-0,48, -33,11)` lệch kích thước/tâm so với `Bus` `r2_L2_K2` nên BEV IoU `< 0,5`).

Một lỗi `checks.py` bắt được: `R_EGO (E6)` + `R_DAY (E2)` trên `p16` (`pp_id=15`, Car tại `(-0,43, -0,08, -0,63)`, `r=0,43 m` quanh gốc LiDAR) và `R_DAY (E2)` + `R_CENTER_SHIFT (E7)` trên `p9` (`pp_id=8`, Car, `pp_score=0,60`), cả hai đều đã bị xóa trên CVAT · Một lỗi nó bỏ sót: vật thật bị model bỏ sót (**`Bus` `E5` tại `(-0,48, -33,11)` phải vẽ thêm tay**), **ngược hướng yaw ở `p8`** (`pp_id=7`, Car `pp_score=0,62`, phải xoay `~171,8°`), và **7/14 box giả bị xóa không bị gắn cờ nào** (vd. `p12` `pp_id=11`, Car `0,54`; `p14` `pp_id=13`, Cyclist `0,44`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---:|---|
| `s01f12` | `p1` (`pp_id=0`) | Car | 0,94 | Gần ego (`6,1 m`), `2.123` điểm LiDAR; giữ nguyên không sửa, khớp `Day 24 v1` (`IoU=1,000`) |
| `s01f12` | `p2` (`pp_id=1`) | Car | 0,94 | Cách `22,2 m`, `269` điểm LiDAR; giữ nguyên không sửa, khớp `Day 24 v1` (`IoU=1,000`) |
| `s01f12` | `p4` (`pp_id=3`) | Car | 0,89 | Cách `21,5 m`, `262` điểm LiDAR; giữ nguyên không sửa, khớp `Day 24 v1` (`IoU=1,000`) |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---:|---|
| `s01f12` | `p16` (`pp_id=15`) | Car | 0,43 | Box ma quanh chính xe ego (`r=0,4 m` tại `(-0,43, -0,08)`); dính cờ `R_EGO (E6)` + `R_DAY (E2)`, đã xóa |
| `s01f12` | `p9` (`pp_id=8`) | Car | 0,60 | Cách `19,6 m`, dính cờ `R_DAY (E2)` + `R_CENTER_SHIFT (E7)`; kiểm trên CVAT là box sai nên đã xóa |
| `s01f12` | `p8` (`pp_id=7`) | Car | 0,62 | Ở tầm xa `45,6 m`, model dự đoán ngược hướng `~171,8°` (`4,57 → 1,57 rad`, phải xoay tay trên CVAT) |

Tôi tin model ở **`Car` cự ly gần–trung bình (`6–33 m`) có `pp_score ≥ 0,85`** vì trong `s01f12` cả `5/5` box `Car` ở nhóm này (`p1`–`p5`) đều giữ nguyên không sửa và khớp hoàn toàn `Day 24 v1`; ngược lại cần kiểm chặt các box **`pp_score < 0,60`** (bị xóa hàng loạt, kể cả `5/5` `Cyclist` ở `20–42 m` và `1` box ma quanh xe ego) và rà vật lớn dễ bị bỏ sót (**`Bus`** phải tự vẽ thêm ở `(-0,48, -33,11)`).
