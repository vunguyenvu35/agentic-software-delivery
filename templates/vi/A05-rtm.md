---
id: DOC-RTM
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA
sources: SRS, CR-, ca kiểm thử, backlog
links: DOC-SRS, DOC-DOMAIN-RULES
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: chứng minh mỗi yêu cầu có phần thiết kế, ca kiểm thử và công việc tương ứng, lộ khoảng trống trước khi phát hành.
Người viết (Owner): BA (BA cập nhật cột REQ/CR/RULE; Tester cập nhật Ca kiểm thử và trạng thái; PM cập nhật Công việc).
Người duyệt (Approver): PM. Người góp ý (Reviewers, C): Tester, Engineer.
Lưu tại: docs/01-business-analysis/rtm.md (mỗi sản phẩm một file).
Tạo khi: SRS đạt `review`. Cập nhật khi: REQ, ca kiểm thử, công việc hoặc kết quả test đổi; ít nhất ở cổng 4 và 5.
Cổng: (1) BA -> TA/Engineer cần REQ đã liệt kê; (4) Tester -> PM cần cột trạng thái mới nhất; (5) PM -> main không còn dòng Must trống.
Tiêu chuẩn: ISO/IEC/IEEE 29148 (truy vết hai chiều).
Đầu vào: SRS, domain-rules.md, ca kiểm thử, backlog. Độ dài: một dòng cho mỗi REQ.
Lỗi thường gặp: điền từ trí nhớ thay vì từ file nguồn; PASS không ghi vòng và không liên kết báo cáo; ca kiểm thử hoặc
công việc mồ côi không có REQ; REQ Must có ô Ca kiểm thử trống.
Hình: không bắt buộc, ma trận đã là bảng; thêm sơ đồ chỉ lặp lại.
-->
# Ma trận truy vết

| REQ | CR | Quy tắc miền | Spec/màn hình | Ca kiểm thử | Công việc | Trạng thái kiểm chứng |
|-----|----|--------------|---------------|-------------|-----------|-----------------------|
| REQ-031 | CR-014 | – | screens/reset.md | TC-101..106 | E3-07 | PASS r2 |

## Định nghĩa cột

| Cột | Ý nghĩa | Giá trị cho phép |
|---|---|---|
| REQ | Mã yêu cầu trong SRS (mỗi mã một dòng, gồm cả NFR-) | `REQ-NNN`, `NFR-NNN` |
| CR | Yêu cầu thay đổi là nguồn gốc | `CR-NNN` hoặc `–` |
| Quy tắc miền | Quy tắc mà REQ phụ thuộc | danh sách `RULE-NNN` hoặc `–` |
| Spec/màn hình | Đặc tả màn hình, ICD hoặc file spec | đường dẫn tính từ docs/ hoặc `–` |
| Ca kiểm thử | Ca kiểm chứng REQ | `TC-NNN`, khoảng `TC-101..106`, không để trống với Must |
| Công việc | Task backlog thực hiện REQ | danh sách `E<n>-NN` |
| Trạng thái kiểm chứng | Kết quả và vòng mới nhất | `NOT RUN`, `PASS rN`, `FAIL rN`, `HYPOTHESIS`, `WAIVED (CD-NNN)` |

Script kiểm tra: mọi REQ `Must` có ít nhất một ca kiểm thử và một công việc; mọi TC- và công việc đều trỏ về một REQ.

## Hình / sơ đồ
<!-- [Tùy chọn] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->
Không bắt buộc: tài liệu là bảng.

## Điều kiện hoàn thành
- [ ] Mỗi REQ và NFR của SRS đã duyệt có đúng một dòng
- [ ] Mỗi REQ Must có ít nhất một TC- và một công việc
- [ ] Không có ca kiểm thử hay công việc nào không trỏ về REQ
- [ ] Trạng thái kiểm chứng khớp báo cáo kiểm thử mới nhất (ghi rõ vòng)
- [ ] Dòng `WAIVED` ghi mã CD- của quyết định
- [ ] Script kiểm tra chạy với 0 khoảng trống vào ngày ghi ở front-matter
- [ ] Các hình đã dùng tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
