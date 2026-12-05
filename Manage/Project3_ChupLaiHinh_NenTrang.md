# CO2103 – Dự án 3 · Chụp lại hình LTspice (nền trắng, không lưới) và nối đất chung Lab 3, Lab 4

> **Phụ trách:** TV1 (Cường) Lab 1–2 · TV2 (Đạt) Lab 3–4 · TV3 (Đức) Lab 5–6
> **Kiểm thử chéo:** Đạt soát Lab 1–2 · Đức soát Lab 3–4 · Cường soát Lab 5–6
> **Hạn hoàn thành:** 09/12/2026 (để còn 3 ngày build và soát trước hạn nộp 12/12/2026)
> **Cập nhật:** 05/12/2026. Danh sách ảnh lấy từ kết quả quét tự động `tools/check_bg.py` (73 ảnh lệch nền) và `tools/check_ground.py` (25 file `.asc` chưa nối đất chung).
> Đánh dấu `[x]` khi xong. Khi xong một nhóm việc lớn thì báo để commit (không commit từng ảnh).

---

## 0. Tóm tắt

| Lab | Ảnh nền xám `#C0C0C0` | Ảnh nền đen `#000000` | Sửa đất chung + chụp lại | Tổng ảnh chụp lại | Phụ trách |
|---|---|---|---|---|---|
| Lab 1 | 12 | 0 | – | 12 | Cường |
| Lab 2 | 18 | 2 | – | 20 | Cường |
| Lab 3 | 0 | 6 | 12 file `.asc`, 12 ảnh | 18 | Đạt |
| Lab 4 | 0 | 7 | 13 file `.asc`, 12 ảnh | 19 | Đạt |
| Lab 5 | 16 | 12 | – | 28 | Đức |
| Lab 6 | 0 | 0 | – (đã nối đất chung) | 0 + ảnh mô phỏng mới | Đức |
| **Tổng** | **46** | **27** | **25 file, 24 ảnh** | **97** | |

Ghi chú:
- Ảnh nền đen là cửa sổ dạng sóng (waveform) để màu mặc định của LTspice. Không thuộc nhóm "nền xám" nhưng cũng lệch quy ước nên chụp lại luôn cho đồng bộ.
- Ảnh hộp thoại Windows (nền `#F0F0F0`, ví dụ cửa sổ chỉnh giá trị linh kiện trong `guide/`) **không cần chụp lại**.
- Ảnh `circuit/adv03.png` của Lab 1–5 và toàn bộ `circuit/` của Lab 6 là hình vẽ circuitikz, đã nền trắng, không đụng tới.

---

## 1. Quy ước chụp hình (áp dụng cho mọi ảnh LTspice từ nay)

> **Nền trắng `#FFFFFF`, KHÔNG hiện lưới/chấm (grid tắt), PNG, cắt sát mạch (lề khoảng 16 px), giữ nguyên tên file cũ để ghi đè.**
> Chốt 05/12: nhóm thống nhất bỏ lưới. Riêng `circuit/adv03.png` của Lab 1–5 là hình circuitikz, không cần nối đất chung kiểu LTspice.

### 1.1. Cài đặt một lần trong LTspice

- [ ] **Nền schematic trắng:** `Tools` → `Color Preferences` → tab **Schematic** → chọn mục *Background* → kéo Red = 255, Green = 255, Blue = 255 → `OK`.
- [ ] **Nền waveform trắng:** cùng hộp thoại, tab **WaveForm** → *Background* = 255, 255, 255. Đổi luôn *Grid* sang xám nhạt (khoảng 200, 200, 200) và *Axis/Text* sang đen để đọc được trên nền trắng.
- [ ] **Màu nét đồ thị:** trong tab WaveForm, nét nào màu vàng hoặc xanh nhạt (khó thấy trên nền trắng) thì đổi sang màu đậm (đỏ, xanh dương, xanh lá đậm, tím).
- [ ] **Tắt lưới schematic:** `View` → bỏ chọn `Show Grid` (`Ctrl+G`).
- [ ] **Tắt lưới waveform:** chuột phải vào cửa sổ đồ thị → `Plot Settings` → bỏ chọn `Grid` (hoặc để lưới đồ thị nếu cần đọc giá trị; schematic thì không).
- [ ] Cả nhóm dùng cùng một bộ màu: người làm xong trước chụp màn hình hộp thoại Color Preferences gửi vào nhóm để hai người còn lại chỉnh giống hệt.

### 1.2. Khi chụp

- Mở file `.asc` trong `Report/ltspice/LabN/`, dùng `View` → `Zoom to Fit` (phím `Space`) để mạch nằm gọn khung rồi mới chụp.
- Cắt sát mạch, chừa lề khoảng 1 ô lưới. Chiều ngang ảnh nên từ 1600 px trở lên để chữ rõ khi in.
- Ảnh mô phỏng: hiện đủ nhãn trục, đơn vị, con trỏ đo (nếu đề có yêu cầu đọc giá trị), chú thích tên nét.
- Lưu PNG, **ghi đè đúng tên file cũ** trong `Report/labs/labN/images/{circuit,sim,guide}/`. Không đổi tên vì file `.tex` đang trỏ tới tên đó.
- Chụp xong cả lab thì chạy kiểm tra (từ thư mục `Report`):

```
python tools/check_bg.py
```

Lab của mình không còn dòng nào trong kết quả là đạt.

---

## 2. Lab 1 – Mạch điện trở (Cường) · 12 ảnh

Toàn bộ ảnh mạch đang nền xám `#C0C0C0`. Ảnh mô phỏng đã nền trắng.

- [ ] `circuit/ex01.png`
- [ ] `circuit/ex02.png`
- [ ] `circuit/ex03.png`
- [ ] `circuit/ex04.png`
- [ ] `circuit/ex05.png`
- [ ] `circuit/ex06.png`
- [ ] `circuit/ex07.png`
- [ ] `circuit/ex08.png`
- [ ] `circuit/ex09.png`
- [ ] `circuit/ex10.png`
- [ ] `circuit/adv01.png`
- [ ] `circuit/adv02.png`
- [ ] Chạy `check_bg.py`, Lab 1 sạch.

---

## 3. Lab 2 – Diode (Cường) · 20 ảnh

### 3.1. Ảnh mạch nền xám (18)

- [ ] `circuit/ex01.png` … `circuit/ex08.png` (8 ảnh)
- [ ] `circuit/ex09_1.png` … `circuit/ex09_5.png` (5 ảnh)
- [ ] `circuit/ex10_1.png` … `circuit/ex10_3.png` (3 ảnh)
- [ ] `circuit/adv01.png`
- [ ] `circuit/adv02.png`

### 3.2. Ảnh hướng dẫn nền đen (2)

- [ ] `guide/step03_dc_sweep.png`
- [ ] `guide/step06_transformer.png`

- [ ] Chạy `check_bg.py`, Lab 2 sạch.

---

## 4. Lab 3 – BJT (Đạt) · sửa 12 file `.asc`, chụp 18 ảnh

### 4.1. Sửa nối đất chung

Hiện mỗi linh kiện nối đất bằng một ký hiệu đất riêng (FLAG 0) đứng lẻ. Về điện thì đúng, nhưng quy ước của nhóm là **một đường đất chung (ground rail)** chạy ngang phía dưới mạch, chỉ đặt **một** ký hiệu đất trên đường đó.

Cách sửa từng file:
1. Kéo một đường dây ngang ở dưới cùng mạch, thấp hơn mọi linh kiện ít nhất 1 ô lưới.
2. Xóa từng ký hiệu đất lẻ, nối chân đó thẳng xuống đường đất chung bằng dây đứng.
3. Đặt **một** ký hiệu đất ở giữa đường đất chung.
4. Không cho dây đứng đi xuyên qua chân linh kiện khác hoặc đè lên dây khác (LTspice sẽ tự nối, sai mạch).
5. Chạy lại mô phỏng, so số liệu với bảng hiện có trong `.tex` (phải giữ nguyên, vì chỉ đổi cách vẽ).
6. Kiểm tra: `python tools/check_ground.py ltspice/Lab3/*.asc` → mọi file phải ra `islands=1  OK`.

| File | Số ký hiệu đất hiện tại | Xong |
|---|---|---|
| `Ex01.asc` | 3 | [ ] |
| `Ex02.asc` | 3 | [ ] |
| `Ex03.asc` | 6 | [ ] |
| `Ex04.asc` | 9 | [ ] |
| `Ex05.asc` | 6 | [ ] |
| `Ex06.asc` | 3 | [ ] |
| `Ex07.asc` | 3 | [ ] |
| `Ex08.asc` | 6 | [ ] |
| `Ex09.asc` | 13 (nặng nhất, nên làm cuối) | [ ] |
| `Ex10.asc` | 4 | [ ] |
| `Adv01.asc` | 4 | [ ] |
| `Adv02.asc` | 7 | [ ] |
| `Adv03.asc` | 1 – đã đạt | [x] |

`Draft3.asc` là file nháp, không nằm trong báo cáo: bỏ qua (hoặc xóa khỏi repo nếu không dùng).

### 4.2. Chụp lại ảnh mạch sau khi sửa đất (12)

Ảnh hiện đã nền trắng nhưng vẽ theo kiểu đất lẻ, phải chụp lại cho khớp `.asc` mới.

- [ ] `circuit/ex01.png` … `circuit/ex10.png` (10 ảnh)
- [ ] `circuit/adv01.png`
- [ ] `circuit/adv02.png`

### 4.3. Ảnh nền đen (6)

- [ ] `sim/ex02_sim.png`
- [ ] `sim/ex09_sim.png`
- [ ] `sim/adv01_sim.png`
- [ ] `sim/adv02_sim.png`
- [ ] `guide/step03_nested_dc.png`
- [ ] `guide/step05_tran.png`

- [ ] Chạy `check_bg.py` và `check_ground.py`, Lab 3 sạch.

---

## 5. Lab 4 – Op-amp (Đạt) · sửa 13 file `.asc`, chụp 19 ảnh

### 5.1. Sửa nối đất chung

Cách làm như mục 4.1. Kiểm tra: `python tools/check_ground.py ltspice/Lab4/*.asc`.

| File | Số ký hiệu đất hiện tại | Xong |
|---|---|---|
| `Ex01.asc` | 4 | [ ] |
| `Ex02.asc` | 2 | [ ] |
| `Ex03.asc` | 3 | [ ] |
| `Ex04.asc` | 4 | [ ] |
| `Ex05.asc` | 4 | [ ] |
| `Ex06.asc` | 3 | [ ] |
| `Ex07.asc` | 2 | [ ] |
| `Ex08.asc` | 3 | [ ] |
| `Ex09.asc` | 3 | [ ] |
| `Ex10.asc` | 2 | [ ] |
| `Adv01.asc` | 3 | [ ] |
| `Adv02.asc` | 2 | [ ] |
| `Adv03.asc` | 4 (khối nguồn bên trái đang nối đất riêng, chỉ cần kéo xuống đường đất chung có sẵn) | [ ] |

Lưu ý với mạch op-amp: nguồn đôi ±V cấp qua nhãn `vp`/`vn` thì giữ nhãn, chỉ gom chân "–" của nguồn +V và chân "+" của nguồn –V về đường đất chung.

### 5.2. Chụp lại ảnh mạch sau khi sửa đất (12)

- [ ] `circuit/ex01.png` … `circuit/ex10.png` (10 ảnh)
- [ ] `circuit/adv01.png`
- [ ] `circuit/adv02.png`

(`circuit/adv03.png` là hình circuitikz, không chụp.)

### 5.3. Ảnh nền đen (7)

- [ ] `sim/ex07_sim.png`
- [ ] `sim/ex08_sim.png`
- [ ] `sim/ex09_sim.png`
- [ ] `sim/ex10_sim.png`
- [ ] `sim/adv01_sim.png`
- [ ] `sim/adv02_sim.png`
- [ ] `guide/step02_ac.png`

- [ ] Chạy `check_bg.py` và `check_ground.py`, Lab 4 sạch.

---

## 6. Lab 5 – FET (Đức) · 28 ảnh

### 6.1. Ảnh mạch nền xám (12)

> 05/12: **XONG**. Đã chụp lại cả 12 ảnh nền trắng, không lưới, đã cắt sát lề, đổi tên và thay vào `circuit/`.

- [x] `circuit/ex01.png` … `circuit/ex10.png` (10 ảnh)
- [x] `circuit/adv01.png`
- [x] `circuit/adv02.png`

### 6.2. Ảnh mô phỏng nền xám (3) – kết quả `.op` hiện trên schematic

- [ ] `sim/ex03_sim.png`
- [ ] `sim/ex04_sim.png`
- [ ] `sim/ex07_sim.png`

### 6.3. Ảnh mô phỏng nền đen (9)

- [ ] `sim/ex01_sim.png`
- [ ] `sim/ex02_sim.png`
- [ ] `sim/ex05_sim.png`
- [ ] `sim/ex06_sim.png`
- [ ] `sim/ex08_sim.png`
- [ ] `sim/ex09_sim.png`
- [ ] `sim/ex10_sim.png`
- [ ] `sim/adv01_sim.png`
- [ ] `sim/adv02_sim.png`

### 6.4. Ảnh hướng dẫn (4)

- [ ] `guide/step03_op.png` (nền xám)
- [ ] `guide/step04_dc_sweep.png` (nền đen)
- [ ] `guide/step05_tran.png` (nền đen)
- [ ] `guide/step06_step_meas.png` (nền đen)

(`step02_model.png`, `step02b_value.png`, `step02c_mosfet.png` là hộp thoại Windows, giữ nguyên.)

- [ ] Chạy `check_bg.py`, Lab 5 sạch.

---

## 7. Lab 6 – Mini project (Đức)

- Ảnh mạch đã nền trắng và đã nối đất chung, không cần làm gì.
- Ảnh mô phỏng Lab 6 **chưa có** (các ô đang ghi `TODO LTspice`). Khi chạy và chụp thì làm đúng quy ước mục 1 ngay từ đầu.
- Ảnh mô phỏng Adv03 của Lab 1–5 (đang `TODO LTspice`) cũng chụp theo quy ước này.

---

## 8. Hoàn tất

- [ ] Ba người xong phần mình, chạy `python tools/check_bg.py` toàn bộ → dòng cuối ra `0 anh chua dat nen trang`.
- [ ] `python tools/check_ground.py ltspice/Lab3/*.asc ltspice/Lab4/*.asc` → tất cả `OK` (trừ `Draft3.asc` nếu còn giữ).
- [ ] Build lại `manual.pdf` và `solutions.pdf`, lật nhanh từng lab xem ảnh có bị vỡ, mờ hay lệch khung không.
- [ ] Người kiểm thử chéo đánh dấu xong cho lab mình soát.
- [ ] Báo để commit: `docs(images): recapture LTspice figures on white background with grid; common ground for lab3, lab4`.
