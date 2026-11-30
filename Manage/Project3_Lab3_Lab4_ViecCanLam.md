# CO2037 – Dự án 3 · Lab 3, Lab 4: việc cần làm

> **Phụ trách:** TV2 (Đạt) · **Kiểm thử chéo:** TV3 (Đức) · **Hạn nộp project:** 12/12/2026
> **Cập nhật:** 30/11/2026, sau commit `4c0f814` *docs(lab3,lab4): import exercises and redraw LTspice schematics*
> Đánh dấu `[x]` khi xong. Khi xong một nhóm việc lớn thì báo để commit (không commit từng sửa nhỏ).

---

## 0. Tình trạng hiện tại

**Đã xong (đã có trên GitHub):**
- 24 file `.tex` (Lab 3 và Lab 4, mỗi lab 10 Ex + 2 Adv) đã chuyển sang đúng khung báo cáo: Circuit → Theoretical Calculation → Simulation → Theory vs. Simulation. Lời giải nằm trong `solution`; phần mô phỏng và bảng trống hiện trong manual.
- 24 file `.asc` trong `Report/ltspice/Lab3/` và `Report/ltspice/Lab4/`, tên đúng chuẩn `Ex01.asc` … `Adv02.asc`. Đã vẽ lại cho gọn, khối lệnh SPICE đầy đủ.
- Đã kiểm tra netlist: không dây hở, không chân thả nổi (trừ `out_b` của Ex3.9, cố ý). Đã chạy đối chiếu bằng ngspice: số liệu khớp các bảng hiện có (sai lệch < 0.5 %).
- `manual.pdf` và `solutions.pdf` build được, không lỗi, không tràn lề.
- Các sửa đã làm so với bài nộp gốc:
  - Ex3.10: nối chân dưới của nguồn quang `BPHOTO1` xuống đất (trước đây thả nổi, LTspice báo lỗi).
  - Ex3.7: bỏ nhãn `vcc`/`vee` gắn nhầm trên nút đất.
  - Adv3.1: thêm `.ac` và `.step param CM list 0 1` (một lần chạy cho cả vi sai và đồng pha).
  - Ex3.9: thêm `.meas` cho V_OH, V_OL, I_C và duty cycle.
  - Lab 4: sửa số mục gốc Ex4.7–4.10 theo `Docs/Ch5.pdf`.

**Còn thiếu:** ảnh chụp (57 ảnh), log chạy lại của vài bài, Introduction và LTspice Guide của 2 lab, một số sửa nội dung, các mục báo cáo Phần B của TV2. Chi tiết ở các mục dưới.

---

## 1. Chốt phân bài (cả nhóm xác nhận)

Đề xuất **giữ theo bài đã làm**, vì nó bám sát từng mục của tài liệu gốc và số liệu đã có từ lần chạy thật. Bảng phân bài cũ trong `Project3_PhanCong.md` mục 2.1, 2.2 không còn đúng.

- [ ] Cả nhóm xác nhận phân bài dưới đây.
- [ ] Cập nhật `Manage/Project3_PhanCong.md` mục 2.1, 2.2 theo bảng này.

### 1.1. Lab 3 – BJT (Ch.3, 13 mục gốc → 10 Ex)

| Ex | Tên bài | Mục gốc (theo `Docs/Ch3.pdf`) | Trạng thái | Lệnh mô phỏng |
|---|---|---|---|---|
| 01 | BJT in Saturation Mode | 3.1 | Keep | `.op` |
| 02 | BJT DC Sweep Simulation | 3.2 | Keep | `.dc`, `.meas` |
| 03 | BJT Switching and Load Driving | 3.3 + 3.4 | Adjust (gộp) | `.op`, `.step param`, `.meas` |
| 04 | BJT Bias Configurations | **3.5 + 3.8** | Adjust (gộp) | `.op` |
| 05 | PNP and Complementary BJT Circuits | **3.6 + 3.7** | Adjust (gộp) | `.op` |
| 06 | Darlington Circuit | 3.9 | Keep | `.op` |
| 07 | Common Base Configuration | 3.10 | Keep | `.op` |
| 08 | BJT Current Mirror | 3.11 | Keep | `.op` |
| 09 | BJT Logic Gate Application | 3.12 | Adjust | `.tran`, `.meas` |
| 10 | Optocoupler Circuit | 3.13 | Replace | `.op` (LED + công tắc + nguồn dòng hành vi) |
| Adv01 | Differential Amplifier with Current-Mirror Tail | mới | Advanced | `.ac`, `.step param`, `.meas` |
| Adv02 | Two-Stage Direct-Coupled CE–CC Amplifier | mới | Advanced | `.ac`, `.meas` |

Thống kê cho Bảng tổng quan (sec04): **Keep 5 · Adjust 4 · Replace 1 · Adv 2.**

### 1.2. Lab 4 – Op-Amp (Ch.5, mục 2.1–3.7 → 10 Ex)

| Ex | Tên bài | Mục gốc (theo `Docs/Ch5.pdf`) | Trạng thái | Lệnh mô phỏng |
|---|---|---|---|---|
| 01 | Closed-Loop Op-Amp Configurations | 2.1 + 2.2 | Adjust (gộp) | `.op` |
| 02 | Voltage Follower | 3.1 | Keep | `.op` |
| 03 | High-Current Voltage Follower | 3.2 | Keep | `.op` |
| 04 | Voltage Follower with Gain | 3.3 | Keep | `.op` |
| 05 | Non-Inverting Summing Amplifier | 3.4 (phần A) | Keep | `.op` |
| 06 | Inverting Summing Amplifier | 3.4 (phần B) | Keep | `.op` |
| 07 | Inverting Low-Pass Filter | 3.5 (phần A) | Keep | `.ac`, `.meas` |
| 08 | Non-Inverting Low-Pass Filter | 3.5 (phần B) | Keep | `.ac`, `.meas` |
| 09 | Non-Inverting High-Pass Filter | 3.6 | Keep | `.ac`, `.meas` |
| 10 | Comparator with Hysteresis (Schmitt Trigger) | 3.7 | Adjust | `.tran`, `.meas` |
| Adv01 | 2nd-Order Butterworth Sallen–Key LPF | mới | Advanced | `.ac`, `.meas` |
| Adv02 | Square/Triangle Relaxation Oscillator | mới | Advanced | `.tran`, `.ic`, `.meas` |

Thống kê cho Bảng tổng quan (sec04): **Keep 8 · Adjust 2 · Replace 0 · Adv 2.**

- [ ] Ghi rõ trong báo cáo: mục 4.1 *LED Driver* và 4.2 *Relay Controller* của Ch.5 là phần ứng dụng, không đưa vào 10 Ex (hoặc đề xuất làm Adv03 nếu còn thời gian).

---

## 2. Quy định chung khi làm tiếp

- **Mở file `.asc` từ repo**, không dùng lại file cũ trong máy. Các file đã được vẽ lại; nếu sửa thì lưu đè đúng tên `Report/ltspice/LabN/ExNN.asc`.
- **Số liệu chỉ lấy từ lần chạy LTspice thật** (Ruleset mục 11). Đọc giá trị `.meas` ở *View → SPICE Error Log* (Ctrl+L). Nếu số mới khác số trong bảng thì cập nhật bảng và phần nhận xét.
- **Ảnh chụp** (Ruleset mục 7):
  - Đổi nền trắng trước khi chụp: *Tools → Color Preferences → Background* chọn trắng, cho cả cửa sổ schematic và cửa sổ đồ thị.
  - Ảnh mạch chụp cả khối lệnh SPICE bên dưới.
  - Ảnh mô phỏng chụp cửa sổ đồ thị hoặc cửa sổ `.op`/SPICE Error Log có đủ các giá trị trong bảng.
  - Lưu PNG, đặt đúng tên và đúng thư mục (mục 3.4, 4.4). Khi file tồn tại, khung "IMAGE SLOT" trong PDF tự biến mất.
- **Nhật ký AI** (Ruleset mục 15): mọi lần AI ảnh hưởng tới kết quả phải ghi vào `report/sec10_ailog.tex` (xem mục 5.6).

---

## 3. Lab 3 – BJT

### 3.1. Introduction (`Report/labs/lab3/intro.tex`)
- [ ] Viết 1–2 đoạn giới thiệu (tiếng Anh), thay `\todo` ở đầu file.
- [ ] Sửa danh sách *Objectives* và *Analysis types* cho khớp bài thực tế:
  - Bỏ "nested DC sweep" (không bài nào dùng `.dc` lồng). Thay bằng: `.dc` một nguồn và `.meas DC`.
  - Thêm: `.step param` (Ex03), `.tran` với nguồn PULSE (Ex09), `.ac` (Adv01, Adv02).
  - Optocoupler: ghi rõ mô hình tương đương (LED + công tắc + nguồn dòng hành vi + BJT).

### 3.2. LTspice Guide (`Report/labs/lab3/guide.tex`)
Khung hiện tại có 5 bước nhưng nội dung chưa khớp bài (đang nhắc 2N3904/2N2222 và `.dc` lồng). Viết lại cho đúng cách các bài đang làm:
- [ ] **Step 1 – BJT model:** đặt `npn`/`pnp`, khai `.model QLAB NPN(IS=1e-16 BF=100 BR=1)` và `.model QPLAB PNP(...)`, đổi Value của transistor thành `QLAB`. Ảnh `step01_bjt_model.png`.
- [ ] **Step 2 – Bias point:** chạy `.op`, đọc I_B, I_C, V_CE bằng cách rê chuột hoặc cửa sổ kết quả `.op`. Ảnh `step02_op.png`.
- [ ] **Step 3 – DC sweep:** `.dc VBB 0 5 0.1`, vẽ `Ic(Q1)` theo V_BB, đọc điểm bão hoà bằng `.meas DC … WHEN`. Đổi tên ảnh/tiêu đề cho khớp (hiện là `step03_nested_dc`). Ảnh `step03_*.png`.
- [ ] **Step 4 – Parametric sweep:** `.step param RB_val list …` như Ex03, xem kết quả nhiều bước, đọc `.meas` trong log. Ảnh `step04_step.png`.
- [ ] **Step 5 – Switching waveforms:** nguồn PULSE, `.tran`, vẽ ngõ vào và ngõ ra. Ảnh `step05_tran.png`.
- [ ] **Tip box:** một mẹo thực tế, ví dụ "nhãn nút phải đặt đúng tên dùng trong `.meas`, nếu không LTspice báo *Unknown voltage requested*".
- [ ] Đặt 5 ảnh vào `Report/labs/lab3/images/guide/`.

### 3.3. Việc riêng từng bài

| Bài | Việc cần làm |
|---|---|
| **Ex01** | Chạy lại, lưu log (bài nộp chưa có log). Ô sai số V_CE(sat) đang là −85.92 % do lý thuyết lấy 0.65 V: đổi thành "—" và giải thích trong nhận xét. |
| **Ex02** | Bỏ 2 hàng "I_C at 5 V" và "V_CE at 5 V" trong bảng (trùng Ex01), hoặc ghi rõ là để đối chiếu với Ex01. |
| **Ex03** | Ô sai số V_CE(sat) phần (a) đang +306 % (lý thuyết 0.03 V): đổi thành "—" kèm giải thích. Kiểm tra log có đủ 13 giá trị `.meas` (đã viết lại cú pháp `.meas OP … AT=`). |
| **Ex04** | **Sửa mục gốc thành `Ch.3 Ex.3.5 + Ex.3.8 (merged)`** ở dòng chú thích, `\exercise` và `\statusreason` (hiện ghi sai là 3.5 + 3.6). |
| **Ex05** | **Sửa mục gốc thành `Ch.3 Ex.3.6 + Ex.3.7 (merged)`** ở 3 chỗ như trên (hiện ghi sai là 3.7 + 3.8). |
| **Ex06–Ex08** | Chỉ cần chụp ảnh và chạy lại xác nhận số. |
| **Ex09** | Chạy lại, kiểm tra log có `VOH_A`, `VOL_A`, `IC_A`, `VOH_C`, `VOL_C`, `IC_C`, `VOH_D`, `VOL_D`, `duty_D`. Nếu `duty_D` (dùng hàm `u()`) báo lỗi thì báo lại để sửa. Cập nhật bảng theo log (hàng duty cycle đổi từ đọc cursor sang `.meas`). |
| **Ex10** | **Bắt buộc chạy lại** vì mạch đã sửa (chân `BPHOTO1`). Kết quả mong đợi: I(D1) ≈ 0.73 mA, Ib(Q1) ≈ 14.6 µA, V(out) ≈ 0.143 V. Viết lại `\statusreason` theo hướng **Replace**: PC817 không có sẵn trong LTspice nên dùng mô hình tương đương, mục tiêu học tập (CTR, cách ly) vẫn giữ. Viết mục tương ứng trong `report/sec06_replaced.tex` (mục 5.4). |
| **Adv01** | **Bắt buộc chạy lại** (bài nộp chỉ có `.op`, không có log AC). Log có 2 bước: CM = 0 cho `Av_c2` = A_d,single và `Av_c2c1` = A_d,diff; CM = 1 cho `Av_c2` = A_cm,single. Tính CMRR = A_d,single / A_cm,single. Các giá trị DC (I_C, V_C) lấy bằng cách thay `.ac` bằng `.op` và bỏ `.step` (đã ghi chú trên schematic). Cập nhật phần Task, nhận xét và tên `.meas` trong lời giải cho khớp (`Av_c2`, `Av_c2c1`). |
| **Adv02** | Chạy lại xác nhận A_v, f_L, f_H. |

### 3.4. Ảnh cần chụp – Lab 3 (29 ảnh)
- [ ] `images/circuit/`: `ex01.png` … `ex10.png`, `adv01.png`, `adv02.png` (12 ảnh)
- [ ] `images/sim/`: `ex01_sim.png` … `ex10_sim.png`, `adv01_sim.png`, `adv02_sim.png` (12 ảnh)
- [ ] `images/guide/`: 5 ảnh của LTspice Guide

---

## 4. Lab 4 – Op-Amp

### 4.1. Introduction (`Report/labs/lab4/intro.tex`)
- [ ] Viết 1–2 đoạn giới thiệu (tiếng Anh).
- [ ] Sửa *Objectives* cho khớp bài thực tế:
  - Ex01–Ex09 và Adv01 dùng op-amp lý tưởng `opamp` (`.lib opamp.sub`, A_ol = 100k, GBW = 10 MHz, **không có chân nguồn**). Bỏ ý "dual supply" hoặc ghi rõ là không cần.
  - Ex10 và Adv02 dùng op-amp hành vi ±5 V tự định nghĩa bằng `.subckt` trên schematic.
  - Analysis types: `.op`, `.ac`, `.tran`, `.meas`, `.ic`.

### 4.2. LTspice Guide (`Report/labs/lab4/guide.tex`)
- [ ] **Step 1 – Placing an op-amp:** chọn `Opamps\opamp`, thêm `.lib opamp.sub`, giải thích thứ tự chân (In−, In+, Out). Viết lại `\todo` hiện tại (đang nhắc LT1001/UniversalOpAmp và ±V_CC). Ảnh `step01_opamp.png`.
- [ ] **Step 2 – AC analysis and Bode plots:** nguồn `AC 2`, `.ac lin 200 1 50k` hoặc `.ac dec`, đổi trục log, đọc dB/pha. Ảnh `step02_ac.png`.
- [ ] **Step 3 – Transient analysis:** nguồn `SINE(0 5 50)`, `.tran`, vẽ ngõ vào và ngõ ra chung một khung. Ảnh `step03_tran.png`.
- [ ] **Step 4 – Measuring gain and cut-off frequency:** `.meas AC … FIND … AT=`, `.meas AC … WHEN mag(V(out))=…`, đọc trong SPICE Error Log. Ảnh `step04_meas.png`.
- [ ] **Tip box:** ví dụ "op-amp lý tưởng không bão hoà, nên ngõ ra có thể vượt ±15 V (xem Ex05, Ex06)".
- [ ] Đặt 4 ảnh vào `Report/labs/lab4/images/guide/`.

### 4.3. Việc riêng từng bài

| Bài | Việc cần làm |
|---|---|
| **Ex01–Ex04** | Chụp ảnh, chạy lại xác nhận số. |
| **Ex05, Ex06** | Thêm vào nhận xét: V_out = +15.29 V và −35 V chỉ có được vì op-amp lý tưởng không giới hạn nguồn; op-amp thật nuôi ±15 V sẽ bão hoà ở khoảng ±13–14 V. (Giá trị −35 V là của đề gốc mục 3.4.) |
| **Ex07–Ex10** | Trong `\statusreason` đang ghi "Figures 1.14–1.25", không khớp số hình của `Docs/Ch5.pdf` (Figure 5.x). Xác nhận dùng bản đề nào, sửa số hình hoặc bỏ số hình. |
| **Ex10** | Chạy lại xác nhận V_TH+ ≈ +3.92 V, V_TH− ≈ −3.93 V. |
| **Adv01** | **Bắt buộc chạy lại** (bài nộp chưa có log). Lệnh đo f_c đã đổi thành `WHEN mag(V(out))=Av_DC/sqrt(2)`: cập nhật dòng `.meas` trong lời giải nếu còn nhắc 1.1215. |
| **Adv02** | Chạy lại xác nhận V_tri,pp ≈ 4.95 V, f ≈ 5 kHz. |

### 4.4. Ảnh cần chụp – Lab 4 (28 ảnh)
- [ ] `images/circuit/`: `ex01.png` … `ex10.png`, `adv01.png`, `adv02.png` (12 ảnh)
- [ ] `images/sim/`: `ex01_sim.png` … `ex10_sim.png`, `adv01_sim.png`, `adv02_sim.png` (12 ảnh)
- [ ] `images/guide/`: 4 ảnh của LTspice Guide

---

## 5. Báo cáo Phần B – phần của TV2

### 5.1. Bảng tổng quan (`report/sec04_overview.tex`)
- [ ] Điền hàng Lab 3: Keep 5, Adjust 4, Replace 1, Nâng cao 2.
- [ ] Điền hàng Lab 4: Keep 8, Adjust 2, Replace 0, Nâng cao 2.

### 5.2. Bảng Lab 3 (`report/sec05_labs.tex`, mục *Lab 3*)
- [ ] Điền 10 hàng theo bảng 1.1: bài gốc, bài mới, trạng thái, lệnh mô phỏng, sai lệch LT–MP.
- [ ] Cột sai lệch lấy từ bảng so sánh **sau khi chạy lại**. Bản nháp theo số hiện có: Ex01 ≤ 6 % (trừ V_CE(sat)), Ex02 ≤ 10 %, Ex03 ≤ 5 %, Ex04 ≤ 3 %, Ex05 ≤ 9 %, Ex06 ≤ 22 % (do giả thiết V_BE = 0.7 V), Ex07 ≤ 14 %, Ex08 ≤ 17 %, Ex09 lớn ở V_OL (giá trị rất nhỏ), Ex10 ≤ 11 %.
- [ ] Viết dòng *Bài tập nâng cao*: tên, mục tiêu, mô tả ngắn của Adv01, Adv02.
- [ ] Chọn một bài tiêu biểu, chụp ảnh `report_example.png` cho mục này.

### 5.3. Bảng Lab 4 (`report/sec05_labs.tex`, mục *Lab 4*)
- [ ] Điền 10 hàng theo bảng 1.2. Bản nháp sai lệch: Ex01–Ex06 ≤ 0.02 %, Ex07 1.6 % (f_H, do GBW hữu hạn), Ex08–Ex09 < 0.1 %, Ex10 ≤ 2.8 %.
- [ ] Viết dòng *Bài tập nâng cao* và ảnh minh hoạ.

### 5.4. Bài thay thế (`report/sec06_replaced.tex`, mục *Lab 3 – Ex.10: Optocoupler*)
- [ ] Mô tả bài gốc (Fig 3.18, PC817, CTR = 2, V_F = 1.7 V).
- [ ] Lý do không làm nguyên bản: LTspice không có model PC817.
- [ ] Bài tương đương: LED (`Vfwd=1.7`) + công tắc điều khiển bằng áp + nguồn dòng hành vi `I = 0.02·I_LED` bơm vào cực B của BJT (BF = 100, nên CTR = 2), bên vào và bên ra cách ly (RISO = 1 TΩ chỉ để có điểm tham chiếu DC).
- [ ] Lập luận mục tiêu học tập được giữ: tính I_F, I_C = CTR·I_F, V_OUT; ý nghĩa cách ly điện.

### 5.5. Bảng ánh xạ PSpice → LTspice (`report/sec03_mapping.tex`, mảng chung của TV2)
- [ ] Làm theo `Manage/Project3_BangAnhXa_CongViec.md` (còn đang trống phiên bản LTspice và HĐH kiểm thử).
- [ ] Điền bảng trong `sec03_mapping.tex` (hiện mới có 3 hàng trống).
- [ ] Bổ sung các thao tác đã dùng trong Lab 3, 4: `.model` tự khai, `.lib opamp.sub`, `.subckt` trên schematic, `.step param`, `.meas … WHEN/FIND/AT`, nguồn `AC`, `PULSE`, `SINE`, `.ic`, nguồn dòng hành vi `bi`, công tắc `sw`.

### 5.6. Câu hỏi báo cáo (`report/sec07_questions.tex`)
- [ ] **[1]** So sánh PSpice for TI và LTspice: giấy phép, HĐH, thư viện, kiểu phân tích, cách khai báo, xuất dữ liệu, nhập model ngoài; ưu và nhược điểm khi chuyển đổi.
- [ ] **[4]** Nhập `.lib`/`.subckt` và tạo symbol. Thử với op-amp TI (vd. LM358 của TI): chạy được không, vì sao. Có thể lấy ví dụ `.subckt opamp` trên schematic của Ex4.10/Adv4.2.
- [ ] **[8]** Dùng `.step` + `.meas` để tự động so sánh lý thuyết với mô phỏng. Ví dụ có sẵn: Lab 3 Ex03 (`.step param RB_val` + 13 lệnh `.meas OP`) hoặc Lab 3 Adv01 (`.step param CM`).

### 5.7. Nhật ký AI (`report/sec10_ailog.tex`)
- [ ] Ghi các lần dùng AI cho Lab 3, 4, kèm cách kiểm chứng. Tối thiểu các lần sau:
  - Chuyển 24 file `.tex` sang khung báo cáo. *Kiểm chứng:* build manual và solutions không lỗi, đối chiếu nội dung với bài gốc.
  - Vẽ lại 24 file `.asc`. *Kiểm chứng:* so netlist mới với netlist gốc bằng script, chạy ngspice đối chiếu với bảng, chạy lại trên LTspice.
  - Phát hiện và sửa lỗi Ex3.10 (chân `BPHOTO1` thả nổi). *Kiểm chứng:* log LTspice hết lỗi, I(D1) = 0.73 mA.
  - Các lần AI hỗ trợ viết lời giải, nếu có (TV2 tự bổ sung).

### 5.8. Kiểm thử chéo Lab 1, 2 (`report/sec08_crosstest.tex`, TV2 thử)
- [ ] Chạy lại toàn bộ Lab 1, Lab 2 trên máy cài offline sạch theo đúng tài liệu.
- [ ] Ghi lỗi và điểm khó hiểu vào hàng Lab 1, Lab 2; đánh dấu khi tác giả đã sửa.

---

## 6. Kiểm thử chéo Lab 3, 4 (TV3 thực hiện, sau khi TV2 xong mục 3–4)

- [ ] Mở và chạy cả 24 file `.asc` trên máy cài offline sạch, không có lỗi trong SPICE Error Log.
- [ ] Làm thử theo manual (bản không có lời giải): mỗi bài đủ thông tin để dựng mạch và điền bảng không.
- [ ] So số tự chạy với cột Simulation trong solutions.
- [ ] Ghi kết quả vào hàng Lab 3, Lab 4 của `report/sec08_crosstest.tex`.

---

## 7. Thứ tự ưu tiên đề xuất

| Mốc | Việc | Người |
|---|---|---|
| 01/12 | Cả nhóm chốt phân bài (mục 1); cập nhật `Project3_PhanCong.md` | Cả nhóm |
| 01–03/12 | Chạy lại bắt buộc: Ex3.1, Ex3.9, Ex3.10, Adv3.1, Adv4.1; sửa mục gốc Ex3.4, Ex3.5; cập nhật bảng | TV2 |
| 03–05/12 | Chụp 48 ảnh mạch và mô phỏng | TV2 |
| 04–06/12 | Introduction, LTspice Guide (9 ảnh guide) cho 2 lab | TV2 |
| 06–07/12 | Các sửa nhỏ còn lại (mục 3.3, 4.3) → báo để commit | TV2 |
| 06–08/12 | Báo cáo Phần B: mục 5.1–5.7 | TV2 |
| 08–09/12 | Kiểm thử chéo Lab 3, 4 (TV3) và Lab 1, 2 (TV2) | TV2, TV3 |
| 10–11/12 | Sửa theo kiểm thử chéo, ghép tài liệu, đóng gói | Cả nhóm |
| **12/12** | **Nộp** | |
