# Khai báo lịch sử sử dụng AI – CO2037 Dự án 3 (Nhóm 9)

> **Cách dùng (dành cho thành viên):**
> 1. Mở lại **từng cuộc trò chuyện** với AI (Claude, ChatGPT, Gemini…) mà bạn đã dùng cho Dự án 3.
> 2. Dán **toàn bộ file này** vào cuối cuộc trò chuyện đó rồi gửi.
> 3. AI sẽ trả về một bảng khai báo theo đúng mẫu ở mục 4. Đọc lại, sửa chỗ sai, điền phần *Cách kiểm chứng* nếu AI để trống.
> 4. Chép các dòng của bảng vào file chung `Manage/AI_Log.md` (mỗi người một phần, ghi tên mình). Nhóm sẽ gộp lại thành Bảng 15 – Nhật ký sử dụng AI của báo cáo.
>
> Mỗi cuộc trò chuyện dán một lần. Nếu cuộc trò chuyện quá dài, AI có thể không thấy phần đầu: hãy kiểm tra lại xem có lần dùng nào bị sót.

---

## 1. Yêu cầu gửi AI

Bạn là trợ lý đã làm việc với tôi trong cuộc trò chuyện này. Hãy **rà soát lại toàn bộ cuộc trò chuyện này** (chỉ cuộc trò chuyện này) và khai báo mọi lần tôi dùng bạn cho **Bài tập lớn CO2037 – Dự án 3: Xây dựng tài liệu thực hành mới với LTspice** (Lab Manual, Solutions, file `.asc`, hướng dẫn cài đặt offline, báo cáo dự án).

Đề bài (mục 9.4) yêu cầu: *ghi lại mọi lần sử dụng AI có ảnh hưởng tới kết quả, kèm cách kiểm chứng; mọi số liệu trong tài liệu phải lấy từ lần chạy LTspice của nhóm, không dùng số do AI tự sinh ra.*

## 2. Quy tắc khai báo

1. **Chỉ khai báo những gì thật sự có trong cuộc trò chuyện này.** Không suy đoán, không thêm việc chưa làm. Nếu không chắc, ghi `(không rõ)`.
2. **Mỗi việc là một dòng.** Gộp các lượt hỏi đáp liên tiếp cùng một mục đích thành một dòng (ví dụ: 5 lượt sửa cùng một lời giải = 1 dòng).
3. **Bỏ qua** các lượt không ảnh hưởng tới sản phẩm (chào hỏi, hỏi linh tinh, thử rồi bỏ hẳn). Nếu một kết quả đã bị nhóm **bỏ không dùng**, vẫn ghi nhưng đánh dấu `Không dùng` ở cột *Mức sử dụng*.
4. **Tóm tắt prompt** bằng 1–2 câu tiếng Việt, nêu rõ việc được yêu cầu; không chép nguyên văn prompt dài.
5. **Kết quả nhận được** nêu sản phẩm cụ thể: file nào, bài nào (ví dụ `Lab2/Ex09.asc`, Lab 3 Ex 3.4, mục 7 câu [5] của báo cáo).
6. **Số liệu:** nếu bạn (AI) đã đưa ra giá trị tính toán hoặc mô phỏng, ghi rõ ở cột *Ghi chú* là "AI đưa số – cần đối chiếu LTspice" trừ khi trong cuộc trò chuyện đã có bằng chứng nhóm chạy LTspice để kiểm chứng.
7. **Cách kiểm chứng:** chỉ ghi cách kiểm chứng **có xuất hiện trong cuộc trò chuyện** (ví dụ: tôi gửi ảnh kết quả LTspice, tôi báo lỗi và bạn sửa, chạy ngspice, so với giáo trình). Nếu không có, ghi `[Thành viên tự điền]`.
8. **Công cụ:** ghi đúng tên và phiên bản mô hình của bạn nếu biết (ví dụ Claude Opus 5.5, Claude Sonnet 5.5, ChatGPT 6.2 Sol, Gemini 4 Neon, Gemini 4 Hydrogen). Nếu không chắc phiên bản, ghi tên sản phẩm và để `(phiên bản: [Thành viên tự điền])`.
9. Viết tiếng Việt, ngắn gọn. Không thêm lời chào, lời giải thích dài.

## 3. Phân loại mục đích (dùng cho cột *Mục đích*)

Chọn một hoặc hai nhãn phù hợp nhất:

| Nhãn | Ý nghĩa |
|---|---|
| Tra cứu | Tra cú pháp LTspice/SPICE, phím tắt, kiến thức lý thuyết |
| Sinh netlist / .asc | Viết hoặc sửa netlist, lệnh `.model`, `.subckt`, `.meas`, `.step`, file `.asc` |
| Lời giải | Viết/kiểm tra lời giải lý thuyết, bảng so sánh |
| Viết tài liệu | Viết Introduction, LTspice Guide, đề bài, Advanced exercise |
| Cài đặt | Hướng dẫn cài đặt offline, Wine, đóng gói |
| Ánh xạ | Bảng ánh xạ PSpice for TI → LTspice |
| Báo cáo | Viết các mục của báo cáo Phần B, trả lời câu hỏi [1]–[9] |
| LaTeX / định dạng | Sửa mã LaTeX, bố cục, ảnh, chuyển đổi Word |
| Rà soát | Tìm lỗi, đánh giá tài liệu so với đề |
| Khác | Ghi rõ |

## 4. Mẫu kết quả AI cần trả về

Trả về **đúng** khối dưới đây, điền thông tin, không thêm phần khác:

```markdown
### Khai báo AI – [Tên thành viên: Thành viên tự điền] – [Công cụ, phiên bản]

- Ngày của cuộc trò chuyện: [ngày đầu – ngày cuối, nếu xác định được; nếu không: (không rõ)]
- Phần việc liên quan: [Lab / mục báo cáo / cài đặt …]
- Số lần sử dụng khai báo: [n]

| # | Ngày | Công cụ | Mục đích | Phần việc | Tóm tắt prompt | Kết quả nhận được | Mức sử dụng | Cách kiểm chứng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | Dùng nguyên / Dùng có sửa / Chỉ tham khảo / Không dùng | | |
| 2 | | | | | | | | | |

**Điểm cần thành viên tự xác nhận:**
- [liệt kê các dòng còn ghi "(không rõ)" hoặc "[Thành viên tự điền]", hoặc số liệu AI đưa ra chưa được kiểm chứng bằng LTspice]
```

### Ví dụ một dòng đã điền

| # | Ngày | Công cụ | Mục đích | Phần việc | Tóm tắt prompt | Kết quả nhận được | Mức sử dụng | Cách kiểm chứng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 21/11/2026 | Claude Opus 5.5 | Sinh netlist / .asc | Lab 2 Ex 2.10 | Đề xuất IC buck của ADI thay LM2596 và viết lệnh `.tran`, `.meas` đo độ gợn | Sơ đồ dùng LT1076-5, khối lệnh `.meas TRAN Vr PP V(out)` | Dùng có sửa | Chạy `Lab2/Ex10.asc` trên LTspice 26.1.1, đọc SPICE Output Log | Nhóm đổi giá trị tụ ra |

---

## 5. Cách nhóm gộp vào báo cáo

Bảng 15 của báo cáo chỉ có 6 cột: **# – Công cụ – Mục đích – Tóm tắt prompt – Kết quả nhận được – Cách kiểm chứng**. Khi gộp:

- Bỏ các dòng `Không dùng` (giữ lại trong `AI_Log.md` làm minh chứng).
- Ghép cột *Phần việc* vào đầu cột *Kết quả nhận được* (ví dụ: "Lab 2 Ex 2.10: sơ đồ dùng LT1076-5…").
- Gộp các dòng giống nhau giữa các thành viên; đánh số lại từ 1.
- Kiểm tra mọi dòng đều có *Cách kiểm chứng* trước khi đưa vào báo cáo.
