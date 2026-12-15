---
id: DOC-CONTEXT
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <bản tóm tắt của stakeholder, CR-, hợp đồng, ngày họp, tài liệu hiện có>
links: <CR-, DOC-PROCESS, DOC-MASTER-PLAN, file thuật ngữ>
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: cho mọi agent một bản tóm tắt dự án một trang (điều lệ) để bắt đầu với gói ngữ cảnh tối thiểu, không phải đọc cả docs/.
Người viết: PM. Người duyệt: stakeholder có quyền quyết định. Người góp ý (C): BA, TA.
Lưu tại: docs/00-overview/context.md (một file cho mỗi dự án, tên cố định).
Tạo khi: trước khi nhận yêu cầu đầu tiên (chương 3). Cập nhật khi: mục tiêu, phạm vi, stakeholder, ràng buộc hoặc tiêu chí thành công đổi; rà ở mỗi mốc.
Cổng: cần có trước bước 1 (BA phân tích); kế hoạch tổng và SRS trích dẫn file này. Cần status approved.
Hình (bắt buộc): sơ đồ ngữ cảnh (dự án/sản phẩm ở giữa, stakeholder và hệ thống ngoài xung quanh, mũi tên ghi thứ được trao đổi). Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: PMBOK (project charter).
Đầu vào: bản tóm tắt của stakeholder, AGENTS.md, hợp đồng hoặc tài liệu hiện có. Độ dài: 1 trang, 40-70 dòng; dùng liên kết thay vì chép.
Lỗi hay gặp: (1) Bịa mục tiêu hoặc stakeholder không có trong bản tóm tắt. (2) Phạm vi không có danh sách "ngoài". (3) Tiêu chí thành công không có con số hay cách kiểm ("người dùng hài lòng"). (4) Dài quá một trang vì dán SRS hoặc thuật ngữ vào.
-->

# Bối cảnh dự án — <tên dự án>

## 1. Tóm tắt và mục tiêu
<!-- [Bắt buộc] Dự án là gì, cho ai, giải quyết vấn đề nào, 3-5 câu, không nêu chi tiết giải pháp. Ghi nguồn. -->
Ví dụ: Ứng dụng web cho khách hàng tự đặt lại mật khẩu, để bộ phận hỗ trợ nhận ít phiếu đặt lại hơn. Nguồn: CR-014.

## 2. Phạm vi
<!-- [Bắt buộc] Hai danh sách. Mỗi mục "ngoài" có lý do; mục chưa rõ thành ID Q-, không đoán. -->
| Trong phạm vi | Ngoài phạm vi | Lý do loại |
|---|---|---|
| Đặt lại mật khẩu qua email | Đặt lại qua SMS | Chưa được yêu cầu; Q-03 hỏi có cần sau này không |

## 3. Stakeholder
<!-- [Bắt buộc] Chỉ người hoặc vai có thật. Ghi ai có quyền quyết định. -->
| Tên hoặc vai | Mối quan tâm | Quyền quyết định | Liên hệ hoặc kênh |
|---|---|---|---|
| Chủ sản phẩm | Đặt ưu tiên, trả lời mục CD- | Phạm vi, giá, mặc định | <kênh> |

## 4. Ràng buộc
<!-- [Bắt buộc] Hạn chót, ngân sách, pháp lý, giấy phép, công nghệ, quy mô đội, ngôn ngữ. Mỗi dòng một ràng buộc; ghi rõ "chưa biết ràng buộc nào" nếu không có. -->
| Loại | Ràng buộc | Nguồn |
|---|---|---|
| Hạn chót | Phát hành trước 2027-03-01 | CR-014 |
| Pháp lý | Dữ liệu cá nhân ở lại EU | Hợp đồng, điều 4 |

## 5. Tiêu chí thành công
<!-- [Bắt buộc] Đo được, mỗi tiêu chí có cách kiểm. Ví dụ: phiếu đặt lại giảm từ 200/tháng xuống 50/tháng, đo bằng công cụ hỗ trợ sau 30 ngày. -->
| ID | Tiêu chí | Mục tiêu | Cách đo |
|---|---|---|---|
| SC-1 | <chỉ số> | <con số> | <nguồn dữ liệu> |

## 6. Mô hình vận hành và quy ước
<!-- [Bắt buộc] Mỗi mục một dòng, chi tiết xem docs/00-overview/process.md. -->
- Mô hình vận hành (mục 3.2): <theo pha / Scrum / Kanban / theo milestone / chu kỳ cố định / SLA>
- Ngôn ngữ tài liệu: <ngôn ngữ>; định danh, tên file, commit: <ngôn ngữ>
- File chỉ dẫn gốc: <AGENTS.md hoặc tương đương>

## 7. Thuật ngữ
<!-- [Bắt buộc] Chỉ trỏ tới file; không chép thuật ngữ vào đây. -->
Xem <docs/00-overview/glossary.md>. Thuật ngữ còn thiếu thì nêu thành ID Q-.

## 8. Tài liệu chính
<!-- [Tùy chọn] Liên kết tới process.md, master-plan.md, srs.md, sad.md, backlog.md. Tối đa 8 dòng. -->

## 9. Câu hỏi mở
<!-- [Tùy chọn] Việc chờ stakeholder, mỗi mục có ID Q- hoặc CD- và hạn. -->

## Hình / sơ đồ
<!-- [Bắt buộc] File nguồn trong repo (SVG hoặc Mermaid), ảnh đã render, chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. ngữ cảnh hệ thống: người dùng, stakeholder và hệ thống ngoài](img/context-diagram.svg)
- File nguồn: img/context-diagram.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Mục tiêu, phạm vi (trong và ngoài), stakeholder, ràng buộc và tiêu chí thành công đều đã điền.
- [ ] Mỗi sự kiện có nguồn trong `sources` hoặc trong dòng của nó.
- [ ] Mỗi tiêu chí thành công có con số và cách đo.
- [ ] Ít nhất một stakeholder được ghi rõ quyền quyết định.
- [ ] Giả thuyết được đánh dấu và mỗi cái có ID Q-.
- [ ] Thuật ngữ được liên kết, không chép.
- [ ] File dài tối đa một trang (khoảng 70 dòng) sau khi xóa khối hướng dẫn.
- [ ] Stakeholder có quyền quyết định đã duyệt (status approved).
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4.
