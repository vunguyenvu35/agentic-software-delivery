---
id: CD-NNN                # CD-07; số tăng dần, không dùng lại
status: draft             # draft / review / approved (approved = đã có quyết định)
date: AAAA-MM-DD
author-role: PM           # hoặc BA khi gặp điểm ngoài quyền
sources: <SRS mục, CR-, cuộc trao đổi, mẫu, quy định, số liệu>
links: <REQ-, E-, CR- bị chặn; ADR- nếu có liên quan kỹ thuật>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: để stakeholder trả lời một câu hỏi nghiệp vụ nhanh, có đủ phương án và khuyến nghị, thay vì agent tự đoán.
Người viết (R): PM (hoặc BA gặp điểm ngoài quyền). Người duyệt (A): người quyết định ghi ở đầu phiếu. Tham vấn (C): BA, chuyên gia miền, TA nếu có ảnh hưởng kỹ thuật.
Lưu tại: docs/06-governance/decisions/CD-NNN.md (một file một phiếu; tên file = ID).
Tạo khi: gặp câu hỏi nghiệp vụ mà agent không có quyền quyết (phạm vi, giá, giấy phép, mặc định hành vi, pháp lý). Quyết định kỹ thuật thì viết ADR, không lập CD. Cập nhật khi: người quyết định trả lời (mục 4) hoặc đổi hạn.
Cổng: cổng ① (SRS `approved` cần mọi CD chặn đã được trả lời); việc "Bị chặn" trong backlog trỏ tới CD.
Chuẩn: không có.
Đầu vào: SRS và CR liên quan, backlog (việc bị chặn), tài liệu/số liệu làm căn cứ.
Độ dài: 25-50 dòng; tối đa 5 câu hỏi.
Hình bắt buộc: sơ đồ luồng quyết định: câu hỏi, các phương án, và việc E-/REQ- được mở khóa bởi từng phương án. Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) hỏi mở "anh muốn gì?" không có phương án; (2) khuyến nghị không căn cứ nhưng nói như sự thật; (3) gộp nhiều câu hỏi không liên quan; (4) agent tự điền mục 4.
-->
# CD-NNN — <câu hỏi cần quyết>
<!-- [Bắt buộc] Tiêu đề là câu hỏi, trả lời được bằng chọn phương án. Ví dụ: CD-07 — Link đặt lại mật khẩu hết hạn sau bao lâu? -->
- Loại: nghiệp vụ (stakeholder quyết) — quyết định kỹ thuật thì ghi ADR, không lập phiếu CD
- Người quyết định: <vai/tên>   Hạn: AAAA-MM-DD   Việc bị chặn: <E-NN, REQ-NNN>
<!-- [Bắt buộc] Hạn là ngày thật; ghi hậu quả nếu quá hạn ở mục 1. -->

## 1. Bối cảnh (3 câu)
<!-- [Bắt buộc] Đúng 3 câu: tình huống, vì sao cần quyết, hậu quả nếu chưa quyết. Có nguồn. -->
Ví dụ: SRS mục 4.3 chưa nêu thời hạn link đặt lại mật khẩu (REQ-033). BA không được tự chọn vì ảnh hưởng an toàn và trải nghiệm. Chưa quyết thì E3-07 vẫn bị chặn.

## 2. Câu hỏi và phương án
<!-- [Bắt buộc] Tối đa 5 câu hỏi, đánh số 2.1, 2.2... Mỗi câu có ít nhất 2 phương án, mỗi phương án đủ 5 trường dưới đây. -->
### 2.1 <Câu hỏi>
| Phương án | Mô tả | Ưu | Nhược | Chi phí | Hợp khi |
|---|---|---|---|---|---|
| A | Hết hạn sau 30 phút | An toàn hơn | Email đến chậm có thể hết hạn | Không đổi | Dữ liệu nhạy cảm |
| B | Hết hạn sau 24 giờ | Tiện hơn | Cửa sổ tấn công dài hơn | Không đổi | Người dùng ít kỹ thuật |

## 3. Khuyến nghị và căn cứ
<!-- [Bắt buộc] Nêu phương án khuyến nghị và căn cứ (mẫu, quy định, số liệu có nguồn). Không có căn cứ thì ghi nguyên văn "ý kiến, chưa có căn cứ". -->
Ví dụ: Khuyến nghị A. Căn cứ: hướng dẫn OWASP về đặt lại mật khẩu (nguồn: <link>).

## 4. Quyết định (người quyết định điền)
<!-- [Bắt buộc, chỉ người quyết định điền] Agent không được điền hay suy diễn. Sau khi có quyết định, PM cập nhật SRS/backlog và đổi status. -->
- Phương án: <A/B/khác>   Ngày: AAAA-MM-DD   Ghi chú:

## Hình / sơ đồ
<!-- [Bắt buộc] Sơ đồ luồng quyết định: câu hỏi, các phương án, và việc E-/REQ- được mở khóa bởi từng phương án. Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản.  -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/decision-flow.svg)
- Nguồn: `docs/<nhóm>/img/decision-flow.svg` (hoặc `decision-flow.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Đây là câu hỏi nghiệp vụ; câu hỏi kỹ thuật đã chuyển sang ADR.
- [ ] Có người quyết định, hạn và việc bị chặn cụ thể.
- [ ] Mục 1 đúng 3 câu và có nguồn.
- [ ] Tối đa 5 câu hỏi; mỗi câu có từ 2 phương án, mỗi phương án đủ mô tả, ưu, nhược, chi phí, hợp khi.
- [ ] Mục 3 có căn cứ có nguồn, hoặc ghi "ý kiến, chưa có căn cứ".
- [ ] Mục 4 do người quyết định điền, không phải agent.
- [ ] Sau khi quyết: SRS/backlog đã cập nhật và việc bị chặn được mở.
- [ ] Không còn "TBD".
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
