---
id: DOC-DOMAIN-RULES
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Chuyên gia miền
sources: luật/quy định <tên, điều khoản>, tiêu chuẩn ngành <tên>, phỏng vấn chuyên gia <ngày>, quan sát <E-ID>
links: REQ-NNN, DOC-SRS, TC-NNN
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: ghi mỗi quy tắc nghiệp vụ một lần, có nguồn và ví dụ, để SRS, code và test cùng trỏ về một mã.
Người viết (Owner): Chuyên gia miền (BA soạn nếu chưa có). Người duyệt (Approver): Stakeholder. Người góp ý (Reviewers, C): BA, Tester.
Lưu tại: spec/domain-rules.md (code đọc trực tiếp); liên kết từ docs/01-business-analysis/srs.md. Không chép quy tắc vào SRS.
Tạo khi: phân tích gặp quy tắc không phải hành vi nhìn thấy được (tính toán, giới hạn, pháp lý, định dạng). Cập nhật khi: quy tắc hoặc nguồn đổi.
Cổng: (1) BA -> TA/Engineer; quy tắc mà REQ Must tham chiếu phải `confirmed`, nếu không REQ đó là giả thuyết.
Tiêu chuẩn: ISO/IEC/IEEE 29148 (thuộc tính yêu cầu: nguồn, lý do, trạng thái). Clean-room: mô tả nguồn bằng lời, không chép code.
Đầu vào: CR-, bản SRS nháp, thuật ngữ. Độ dài: 5-8 dòng mỗi quy tắc.
Lỗi thường gặp: quy tắc không nguồn; thiếu ví dụ; nhiều quy tắc trong một khối; "confirmed" không ghi người và ngày;
chép văn bản hoặc code từ nguồn có giấy phép.
Hình: không bắt buộc. Tùy chọn: bảng quyết định hoặc sơ đồ trạng thái khi một quy tắc có hơn 3 nhánh hoặc trạng thái.
-->
# Quy tắc miền

<!-- [Bắt buộc] Mỗi quy tắc một khối. Sao chép cho từng RULE-. -->
### RULE-NNN <tên quy tắc>
- Phát biểu: <quy tắc trong một câu; Ví dụ: Token đặt lại có hiệu lực 15 phút và chỉ dùng một lần.>
- Áp dụng cho: <thực thể, tính năng, phạm vi REQ->
- Nguồn: <luật, tiêu chuẩn, chuyên gia (tên/vai trò), quan sát (E-ID)>
- Ví dụ hợp lệ: <đầu vào và kết quả mong đợi>
- Ví dụ không hợp lệ: <đầu vào và kết quả mong đợi>
- Ngoại lệ: <danh sách hoặc "không có">
- Trạng thái: hypothesis / confirmed (do ai, ngày nào)   <!-- giả thuyết cần mã Q- -->
- REQ liên quan: <REQ-NNN>
- Ca kiểm thử: <TC-NNN, hoặc "sẽ viết">

## Mục lục

| ID | Tên | Trạng thái | Nguồn | REQ liên quan | Ca kiểm thử |
|---|---|---|---|---|---|
| RULE-001 | Thời hạn token đặt lại | confirmed | Chính sách bảo mật v2, A. Nguyễn 2026-01-10 | REQ-031 | TC-101 |

## Hình / sơ đồ
<!-- [Tùy chọn] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->
Tùy chọn: quy tắc đơn giản đã rõ bằng lời.

![Hình 3.1. Bảng quyết định/trạng thái của RULE-NNN](img/rule-NNN.svg)
- File nguồn: docs/img/rule-NNN.mmd hoặc .svg
- Văn bản thay thế: Các nhánh hoặc trạng thái của quy tắc

## Điều kiện hoàn thành
- [ ] Mỗi quy tắc có một phát biểu (một quy tắc, một câu), nguồn và trạng thái
- [ ] Mỗi quy tắc có ít nhất một ví dụ hợp lệ và một không hợp lệ
- [ ] Mỗi quy tắc `confirmed` ghi người xác nhận và ngày
- [ ] Mỗi quy tắc `hypothesis` có mã Q-
- [ ] Mỗi quy tắc được ít nhất một REQ tham chiếu, và REQ trỏ ngược lại
- [ ] Mỗi quy tắc có ca kiểm thử hoặc ghi "sẽ viết" kèm người phụ trách
- [ ] Không chép văn bản hay code từ nguồn có giấy phép (clean-room, mục 3.6)
- [ ] Các hình đã dùng tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
