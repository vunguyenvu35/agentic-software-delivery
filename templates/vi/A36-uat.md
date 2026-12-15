---
id: DOC-UAT
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA
sources: SRS (đã duyệt), báo cáo kiểm thử <DOC-ID>, CR-NNN
links: DOC-SRS, DOC-RTM, TC-NNN, CR-NNN
version: 0.1
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: xác định cách stakeholder nghiệm thu sản phẩm theo yêu cầu, và ghi ai đã ký gì.
Người viết (Owner): BA (kế hoạch); PM (biên bản ký). Người duyệt (Approver): Stakeholder (product owner), theo từng dòng của mục 6.
Người góp ý (Reviewers, C): Tester, Chuyên gia miền, PM.
Lưu tại: docs/01-business-analysis/uat.md (mỗi bản phát hành hoặc tính năng một file; nhiều file: uat-<ban-phat-hanh>.md).
Tạo khi: SRS đã duyệt và kế hoạch kiểm thử hệ thống đã có. Cập nhật khi: kịch bản đổi, và sau mỗi lần chạy UAT (kết quả, ký duyệt).
Cổng: (6) PM -> Stakeholder; nghiệm thu cần Tester PASS (cổng 4) trước, rồi đạt tiêu chí thoát UAT và có biên bản ký.
Tiêu chuẩn: ISO/IEC/IEEE 29148 (kiểm chứng sự phù hợp); IEEE 829 / 29119-3 cho tài liệu kiểm thử.
Đầu vào: SRS đã duyệt, rtm.md, báo cáo kiểm thử, ghi chú môi trường. Độ dài: 2-4 trang.
Lỗi thường gặp: kịch bản không truy vết tới REQ; chữ ký không có kết quả; UAT do chính Engineer đã làm tính năng chạy; nghiệm thu
khi còn lỗi blocker; agent ký thay stakeholder.
Hình (bắt buộc): sơ đồ luồng kịch bản (thứ tự kịch bản UAT, vào, thoát, ký duyệt). File Mermaid/SVG.
-->
# UAT: <bản phát hành/tính năng>   version: 0.1

## 1. Phạm vi và mục tiêu
<!-- [Bắt buộc] Lượt này nghiệm thu REQ nào, ngoài phạm vi là gì. -->
- Bản phát hành / build: <tag hoặc commit>     - Môi trường: <tên, dữ liệu>
- REQ trong phạm vi: <danh sách REQ-NNN>     - Ngoài phạm vi: <danh sách>

## 2. Vai trò và trách nhiệm
<!-- [Bắt buộc] Con người chạy UAT; agent chuẩn bị. -->
| Vai trò | Tên | Nhiệm vụ |
|---|---|---|
| Stakeholder / product owner | <tên> | Chạy kịch bản, chấp nhận hoặc từ chối |
| BA | | Chuẩn bị kịch bản, giải thích REQ |
| Tester (agent) | | Chuẩn bị môi trường và dữ liệu, ghi lỗi (DEF-) |
| PM | | Lên lịch, ghi biên bản ký |

## 3. Tiêu chí vào
<!-- [Bắt buộc] Kiểm tra được. -->
- [ ] SRS `approved`; báo cáo kiểm thử hệ thống PASS (cổng 4), 0 DEF- blocker/major còn mở
- [ ] Môi trường và dữ liệu kiểm thử sẵn sàng; đã ghi tag build

## 4. Kịch bản
<!-- [Bắt buộc] Mỗi kịch bản một dòng, bằng ngôn ngữ nghiệp vụ, truy vết tới ít nhất một REQ. Dùng mã TC- (loại UAT). -->
| ID | Kịch bản (Given/When/Then) | REQ | Người chạy | Kết quả mong đợi | Kết quả (PASS / FAIL / BLOCKED) | DEF- |
|---|---|---|---|---|---|---|
| TC-301 | Given người dùng đã đăng ký, when họ yêu cầu đặt lại mật khẩu, then họ nhận được liên kết và đặt được mật khẩu mới | REQ-031 | Stakeholder | Đăng nhập được bằng mật khẩu mới | | |

## 5. Tiêu chí thoát
<!-- [Bắt buộc] Quy tắc nghiệm thu. -->
- Mọi kịch bản Must PASS; 0 DEF- blocker/major còn mở; mỗi kịch bản Should lỗi có quyết định CD-
- Lỗi minor ghi vào backlog kèm mã

## 6. Biên bản ký duyệt
<!-- [Bắt buộc] Chỉ con người điền. Agent không bao giờ ký thay stakeholder. -->
| Stakeholder | Vai trò | Phạm vi chấp nhận (REQ-) | Quyết định (Chấp nhận / Chấp nhận có điều kiện / Từ chối) | Điều kiện (CD-/DEF-) | Ngày | Chữ ký / bằng chứng |
|---|---|---|---|---|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->

![Hình 5.1. Luồng kịch bản UAT](img/uat-flow.svg)
- File nguồn: docs/img/uat-flow.mmd hoặc .svg
- Văn bản thay thế: Kiểm tra vào, các kịch bản theo thứ tự, kiểm tra thoát, ký duyệt

## Điều kiện hoàn thành
- [ ] Mỗi REQ trong phạm vi có ít nhất một kịch bản, và mỗi kịch bản ghi một REQ
- [ ] Tiêu chí vào và thoát kiểm tra được, không phải ý kiến
- [ ] Mỗi kịch bản có người chạy không phải Engineer của tính năng
- [ ] Đã ghi kết quả mọi kịch bản; lỗi có mã DEF-
- [ ] Bảng ký do stakeholder có tên điền, kèm ngày và quyết định
- [ ] rtm.md đã cập nhật kết quả UAT
- [ ] Không còn "TBD"; mục mở là mã Q- hoặc CD-
- [ ] Các hình bắt buộc tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
