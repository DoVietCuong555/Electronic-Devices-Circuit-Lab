# CO2037 – Dự án 3 · Danh sách điểm cần sửa (rà soát ngày 02/12/2026)

> Rà soát 3 bản build `Report/build/manual.pdf` (187 trang), `solutions.pdf` (216 trang), `install_guide.pdf` (18 trang), đối chiếu với đề bài `Docs/CO2037_Project3_LTspice_Labs_VI.docx` và `Manage/Project3_Ruleset.md`.
> Hạn nộp: **12/12/2026**. Mức ưu tiên: 🔴 phải sửa trước khi nộp · 🟠 nên sửa · 🟢 làm nếu còn thời gian.
> Việc đã có trong `Project3_Lab3_Lab4_ViecCanLam.md` chỉ nhắc lại ngắn, không chép lại.

## 0. Tổng quan

| Sản phẩm | Đánh giá chung | Rủi ro chính |
|---|---|---|
| Manual | Bố cục thống nhất, 5 lab đủ Introduction – Guide – 10 Ex – 2 Adv, phần lý thuyết để trống đúng yêu cầu | Thiếu Lab 6 so với đề (tiêu chí 35 %) |
| Solutions | Lời giải chi tiết, có bảng sai lệch và lý do trạng thái | Nhãn trạng thái chưa cùng tiêu chí; Lab 5 còn số "≈" |
| Install guide | Dễ làm theo, đủ Windows/macOS/Linux | Thiếu nguồn tải, giấy phép, kiểm tra toàn vẹn (câu [2]) |

---

## 1. Phạm vi so với đề bài

- [x] **Lab 6 (Ch.7 – 24-Hour Project):** nhóm không có đề bài Ch.7 (thư mục `Docs` chỉ có Ch.1–Ch.6) nên không viết Lab 6. Lý do đã ghi vào báo cáo mục 1 và 12; khung `labs/lab6` giữ lại để bổ sung sau. Nên báo trước với thầy.
- [ ] 🟠 Nhãn Keep/Adjust/Replace đã bỏ khỏi manual (theo quyết định nhóm) – báo cáo phải nói rõ nhãn nằm ở Solutions và Bảng 7–11 (đã viết trong mục 4 của báo cáo).

## 2. Manual (`manual.tex`)

- [ ] 🟠 **Ảnh Guide khó đọc khi in** (đề 9.2: "đủ rõ khi in"): chụp lại nền sáng, crop gọn, phóng to.
  - Lab 1 Guide Hình 1.1 (menu File, nền tối).
  - Lab 2 Guide Step 5 (đồ thị bán kỳ, panel tối).
  - Sơ đồ Lab 2 Ex 2.10 (LT1076-5) – chữ gần như không đọc được ở A4.
  - Phụ trách: Cường (Lab 1, 2).
- [ ] 🟠 `report/sec03_mapping.tex` ghi "Appendix~B của Lab Manual" nhưng manual hiện chỉ còn **Appendix A** (Quick Reference) vì phần cài đặt đã comment. → đã sửa thành Appendix A trong lần viết báo cáo này; kiểm tra lại khi build.
- [ ] 🟢 Thêm một câu định nghĩa cột *Error (%)* trong Introduction của Lab 1 (công thức `(MP − LT)/LT × 100`, có dấu) để sinh viên ghi thống nhất.

## 3. Solutions (`solutions.tex`)

- [ ] 🔴 **Lab 5 còn số liệu "≈"** trong bảng so sánh: Ex05, Ex06, Ex09, Ex10 (và một số dòng Ex01). Đề 9.4 và Ruleset 11–12 yêu cầu số từ lần chạy thật, sai lệch bằng %. → chạy lại, thêm `.meas`, ghi số đầy đủ và sai số %. Phụ trách: Đức.
- [ ] 🔴 **Lab 3 Ex01, Ex02, Ex03:** ô sai số V_CE(sat) đang −85.92 % (Ex01 và cả Ex02) và +306 % (Ex03) (đã ghi trong `Project3_Lab3_Lab4_ViecCanLam.md`). Đổi thành "—" và giải thích. Phụ trách: Đạt.
- [ ] 🟠 **Thống nhất tiêu chí nhãn trạng thái.** Hiện 34 Keep / 13 Adjust / 3 Replace nhưng:
  - Lab 2 Ex01 đổi Dbreak → 1N4148 ghi *Adjust*; Ex02, Ex03 cũng đổi Dbreak → 1N4148 lại ghi *Keep*.
  - Lab 3 đổi sang `QLAB`, Lab 4 đổi OPAMP lý tưởng → `opamp.sub` vẫn ghi *Keep*.
  - Đề xuất quy tắc (cả nhóm chốt): *Keep* = giữ mạch, giá trị, mục tiêu; chỉ thay linh kiện PSpice bằng mô hình LTspice tương đương. *Adjust* = đổi giá trị/cấu trúc/gộp bài. *Replace* = bài mới. Ghi quy tắc vào báo cáo mục 4 (đã viết sẵn theo quy tắc này) rồi sửa Lab 2 Ex01 cho nhất quán (hoặc ngược lại).
- [ ] 🟠 **Định dạng trường "Original"** khác nhau: `Ch.3 Ex.3.1`, `Ch.5 Sec. 3.1`, `Ch.6 2.1 – …`. Thống nhất một kiểu, ví dụ `Ch.6 Sec. 2.1`.
- [ ] 🟠 **Văn phong "Reason for status"**: Lab 1–2 một câu ngắn, Lab 3–4 dài và lặp lại thông số mạch. Rút gọn còn 1–2 câu: thay đổi gì + vì sao + mục tiêu giữ lại.
- [ ] 🟠 **Bổ sung `.meas`** (Ruleset 10). Các bài chỉ dùng `.op`, đọc tay: toàn bộ Lab 1 Ex01–Ex10; Lab 2 Ex02, Ex05; Lab 3 Ex01, Ex04–Ex08, Ex10; Lab 4 Ex01–Ex06; Lab 5 Ex01–Ex10. Ưu tiên Lab 1 và Lab 5.
- [ ] 🟢 Dấu cột Error (%): Lab 3–4 có dấu, Lab 1–2 phần lớn trị tuyệt đối. Thống nhất theo công thức ở mục 2.

## 4. Install guide (`install_guide.tex`, `install/body.tex`)

- [ ] 🔴 Bổ sung **nguồn tải chính thức** (https://www.analog.com/ltspice) và ngày tải bộ cài.
- [ ] 🔴 Bổ sung **giấy phép / phân phối lại**: trích điều khoản EULA hiện trong Setup Wizard; nêu rõ mô hình SPICE của bên thứ ba trong thư viện ADI không được phân phối lại riêng lẻ (theo License agreement for SPICE Models của ADI). Phụ trách: Đức.
- [ ] 🔴 Bổ sung **kiểm tra toàn vẹn**: bảng SHA-256 của `LTspice64.msi`, `LTspice_26.pkg`, `LTspice_Offline_Package.zip` và lệnh kiểm tra (`certutil -hashfile <file> SHA256`, `shasum -a 256`, `sha256sum`).
- [ ] 🟠 **Triển khai hàng loạt cho phòng máy**: cài im lặng `msiexec /i LTspice64.msi /qn`; chép `lib` cho mọi tài khoản (data folder nằm theo user).
- [ ] 🟠 **Triển khai thư mục `.asc` của lab**: chép vào đâu, cách kiểm tra (mở `Lab1/Ex01.asc`, chạy không lỗi).
- [ ] 🟢 Trang 11 gần như trống do ngắt trang – chỉnh float/`\clearpage`.
- [ ] 🟢 Hình chọn thư mục cài hiện `P:\ADI\LTspice\` – ghi chú "đường dẫn mặc định thường là …" hoặc chụp lại.

## 5. Thư mục `ltspice/` và đóng gói

- [ ] 🔴 Xoá file sinh ra khi chạy trước khi nén: `*.raw`, `*.log`, `*.db`, `*.op.raw` (Lab1, Lab2, Lab3, Lab5); file nháp `Lab3/Draft3.asc`, `Lab2/Guide_B.asc`, `Lab2/Guide_T.asc` (hoặc chuyển sang thư mục `guide/`). Cập nhật `tools/pack.ps1` để loại các đuôi này.
- [ ] 🟠 Chạy lại **toàn bộ 60 file `.asc` trên máy cài offline sạch** (Ruleset 9) và ghi kết quả vào báo cáo mục 8.
- [ ] 🟢 `ltspice/lib/` hiện trống (chỉ `.gitkeep`) – ổn vì chỉ dùng `opamp.sub` có sẵn; ghi rõ trong báo cáo mục 9 (đã viết).

## 6. Báo cáo (`report.tex`) – phần còn chờ số liệu / thông tin của nhóm

Khung báo cáo đã được viết đủ 12 mục; các chỗ **chỉ nhóm điền được** để ở `\todo{…}` (chữ đỏ):

- [ ] 🔴 Câu [3]: chạy Lab2/Ex02 với `.model DDEF D` (mô hình mặc định) và ghi V_D, I_D – Cường.
- [ ] 🔴 Câu [4]: thử nhập mô hình op-amp hoặc IC nguồn của TI, ghi kết quả/thông báo lỗi, chụp ảnh – Đạt.
- [ ] 🔴 Câu [7]: hai lần chạy Lab2/Ex09 (Step 3) với bước tối đa 1 ms và 10 µs, ghi V_r(p-p) và đỉnh dòng diode, chụp ảnh – Cường.
- [ ] 🔴 Mục 8 + Câu [9]: lỗi phát hiện khi kiểm thử chéo từng lab – cả nhóm.
- [ ] 🔴 Mục 10: Nhật ký AI (Ruleset 15) – mỗi người tự ghi phần mình.
- [ ] 🔴 Mục 11: tỉ lệ đóng góp. (Thông tin nhóm đã điền: L01, Nhóm 9, TeXstudio + XeLaTeX, danh sách công cụ AI.)
- [ ] 🔴 **Báo cáo phải nộp dạng .docx và .pdf theo mẫu Phần B** (Bảng 3 của đề). Quyền chọn LaTeX hoặc Word trong mục 9.2 chỉ áp dụng cho tài liệu thực hành. Cần chuyển nội dung báo cáo sang Word theo đúng mẫu Phần B, rồi xuất PDF từ file Word đó.
- [ ] 🔴 Trước khi nộp: `\showtodotrue` → `\showtodofalse` trong `shared/preamble.tex`, build lại cả 4 tài liệu, kiểm tra không còn chữ "TODO".
