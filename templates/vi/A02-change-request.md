---
id: CR-NNN                # CR-014; số tăng dần, không dùng lại
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Stakeholder
sources: <cuộc trao đổi, email, số liệu, quan sát người dùng; ghi ngày và người nói>
links: <REQ-, E-, CD- liên quan; điền sau khi PM phân loại>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: để stakeholder nêu một vấn đề hoặc cơ hội đủ rõ cho BA phân tích và cho người quyết định duyệt/từ chối/hoãn.
Người viết (R): Stakeholder (mục 1-4); BA và PM điền mục 5; người quyết định điền mục 6. Người duyệt (A): người quyết định ghi ở mục đầu. Tham vấn (C): BA, PM, chuyên gia miền.
Lưu tại: docs/01-business-analysis/requests/CR-NNN.md (một file một CR; tên file = ID).
Tạo khi: có yêu cầu mới, thay đổi phạm vi, lỗi cần xếp ưu tiên hoặc nợ kỹ thuật cần làm. Cập nhật khi: mục 5 và 6 có kết quả; phạm vi CR đổi (tạo CR mới nếu đổi lớn).
Cổng: bước 0 của chương 4 ("CR đủ rõ để BA phân tích"); trạng thái cần `review` trước khi BA nhận, `approved` khi mục 6 ghi "Duyệt".
Chuẩn: kiểm soát thay đổi (PMBOK).
Đầu vào: AGENTS.md, docs/00-overview/context.md, docs/04-planning/backlog.md (tránh trùng).
Độ dài: 30-60 dòng.
Hình (tùy chọn): Sơ đồ ngữ cảnh hoặc so sánh trước/sau (before/after) của tình huống người dùng. Tùy chọn: vấn đề thường mô tả đủ bằng lời; chỉ vẽ khi có luồng nhiều bước hoặc nhiều bên. Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) viết giải pháp thay vì vấn đề ("thêm nút X"); (2) tiêu chí thành công mơ hồ ("nhanh hơn", "dễ dùng"); (3) agent tự bịa người dùng hoặc số liệu không có nguồn; (4) agent tự điền mục 6 (chỉ người quyết định được điền).
-->
# CR-NNN — <tên yêu cầu>
<!-- [Bắt buộc] Tên ngắn, nêu kết quả mong muốn, không nêu giải pháp. Ví dụ: CR-014 — Người dùng tự đặt lại mật khẩu -->
- Người yêu cầu (vai): <vai>   Người quyết định: <vai/tên>   Ngày: AAAA-MM-DD   Ưu tiên đề nghị: Cao / Trung / Thấp
<!-- [Bắt buộc] Người quyết định là người có quyền duyệt phạm vi (xem mô hình vận hành ở AGENTS.md). Ưu tiên chỉ là đề nghị; PM xếp ưu tiên thật. -->

## 1. Mô tả vấn đề hoặc cơ hội (không nói giải pháp)
<!-- [Bắt buộc] 3-8 câu: chuyện gì đang xảy ra, ai chịu ảnh hưởng, hậu quả nếu không làm. Mỗi sự kiện có nguồn. -->
Ví dụ: Mỗi tuần khoảng 40 người dùng quên mật khẩu và phải nhờ hỗ trợ (nguồn: báo cáo hỗ trợ tuần 48). Mỗi ca mất 15 phút nhân viên.

## 2. Người dùng và tình huống
<!-- [Bắt buộc] Bảng; mỗi dòng một loại người dùng và một tình huống cụ thể. -->
| Người dùng (vai) | Tình huống | Tần suất | Nguồn |
|---|---|---|---|
| Khách hàng đã đăng ký | Quên mật khẩu, không đăng nhập được | ~40 lần/tuần | Báo cáo hỗ trợ tuần 48 |

## 3. Tiêu chí thành công (đo được nếu có thể)
<!-- [Bắt buộc] Mỗi tiêu chí có số đo, mốc và cách đo. Không có số thì ghi "chưa đo được" và nêu lý do. -->
Ví dụ: Số ca hỗ trợ "quên mật khẩu" giảm từ 40 xuống dưới 10 mỗi tuần, đo qua báo cáo hỗ trợ, sau 4 tuần phát hành.

## 4. Ràng buộc (hạn, ngân sách, pháp lý, giấy phép)
<!-- [Bắt buộc] Ghi "không có" nếu không có; không bỏ trống. Mỗi ràng buộc có nguồn. Điều chưa chắc ghi "giả thuyết" và tạo Q-NN. -->
Ví dụ: Hạn 2027-01-31 (hợp đồng, điều 4.2). Giả thuyết: không cần SSO; xác nhận ở Q-03.

## 5. Phân tích tác động (BA, PM điền)
<!-- [Bắt buộc, do BA/PM điền, Stakeholder không điền] Mỗi dòng có giá trị cụ thể; ước lượng ghi là ước lượng. -->
- Loại: tính năng / thay đổi / lỗi / nợ kỹ thuật
- REQ bị ảnh hưởng: <REQ-NNN, hoặc "mới">   Cần TA / Designer / Security / Data?: <có/không từng vai, lý do một dòng>
- Tác động phạm vi, lịch, chi phí, rủi ro: <số ngày/cỡ S-M-L, R-NN liên quan, việc bị đẩy lùi>

## 6. Quyết định (người quyết định điền)
<!-- [Bắt buộc, chỉ người quyết định điền] Chọn một. Từ chối hoặc hoãn phải có lý do. Agent không được điền. -->
- Duyệt / Từ chối / Hoãn đến <ngày>   Lý do:   Ngày:   Mục backlog: <E-NN>

## Hình / sơ đồ
<!-- [Tùy chọn] Sơ đồ ngữ cảnh hoặc so sánh trước/sau (before/after) của tình huống người dùng. Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản. Tùy chọn: vấn đề thường mô tả đủ bằng lời; chỉ vẽ khi có luồng nhiều bước hoặc nhiều bên. -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/context-before-after.svg)
- Nguồn: `docs/<nhóm>/img/context-before-after.svg` (hoặc `context-before-after.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Mục 1 mô tả vấn đề, không chứa giải pháp hay tên công nghệ.
- [ ] Mục 3 có ít nhất một tiêu chí đo được (số, mốc, cách đo) hoặc ghi rõ "chưa đo được" kèm lý do.
- [ ] Mọi dữ kiện có nguồn trong `sources`; điều chưa xác nhận ghi "giả thuyết" kèm Q-NN.
- [ ] Mục 4 không để trống.
- [ ] Mục 5 do BA/PM điền, có REQ bị ảnh hưởng và cỡ tác động.
- [ ] Mục 6 do người quyết định điền; nếu Duyệt thì có mã backlog E-NN và đã thêm vào `links`.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-.
- [ ] Đã xóa khối TEMPLATE GUIDE.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
