---
id: DOC-SRS
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA
sources: CR-NNN, buổi họp stakeholder <ngày>, quan sát <E-ID>, tiêu chuẩn <tên>
links: CR-NNN, RULE-NNN, ADR-NNN
version: 0.1
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: chốt hệ thống phải làm gì bằng các câu kiểm chứng được, để TA, Engineer, Tester làm việc mà không phải hỏi lại BA.
Người viết (Owner): BA. Người duyệt (Approver): Stakeholder (product owner). Người góp ý (Reviewers, C): Chuyên gia miền, TA, Designer, Tester.
Lưu tại: docs/01-business-analysis/srs.md (mỗi sản phẩm hoặc phân hệ một SRS; phân hệ: srs-<phan-he>.md).
Tạo khi: CR được duyệt và cần phân tích (bước 1). Cập nhật khi: CR đổi phạm vi; tăng version, không sửa âm thầm.
Cổng: (1) BA -> TA/Engineer; cần status approved, mỗi REQ có tiêu chí chấp nhận kiểm chứng được và có ID.
Tiêu chuẩn: ISO/IEC/IEEE 29148 (nội dung SRS; chất lượng yêu cầu: cần thiết, không mơ hồ, kiểm chứng được, đơn nhất, nhất quán, khả thi, đầy đủ).
Đầu vào: CR-, domain-rules.md, thuật ngữ, bản SRS trước, nhật ký quan sát. Độ dài: 1 trang cho 5-8 REQ; cả SRS dưới 25 trang.
Lỗi thường gặp: yêu cầu ghép ("và/hoặc"); từ mơ hồ (nhanh, dễ, phù hợp...) không kèm số; sự kiện bịa không nguồn;
thiết kế hoặc code lẫn trong yêu cầu; agent tự quyết câu hỏi nghiệp vụ thay vì lập CD-.
Hình (bắt buộc): (1) sơ đồ ngữ cảnh (sản phẩm, người dùng, hệ thống ngoài); (2) sơ đồ use-case hoặc sơ đồ luồng chính; (3) sơ đồ trạng thái cho mỗi thực thể có vòng đời. File Mermaid/SVG.
-->
# SRS: <sản phẩm/phân hệ>   version: 0.1

## 1. Giới thiệu
<!-- [Bắt buộc] Mục "Introduction" của 29148. Các mục 1.1-1.4, mỗi mục một đoạn ngắn, không văn quảng cáo. -->
- 1.1 Mục đích: <vì sao có SRS này, ai đọc>
- 1.2 Phạm vi: trong phạm vi / ngoài phạm vi (hai danh sách gạch đầu dòng)
- 1.3 Định nghĩa: bảng `Thuật ngữ | Định nghĩa | Nguồn` (hoặc liên kết docs/00-overview/glossary.md)
- 1.4 Tài liệu tham chiếu: CR-, tiêu chuẩn, tài liệu khác, kèm phiên bản/ngày

## 2. Mô tả tổng quan
<!-- [Bắt buộc] Bối cảnh, không phải yêu cầu. Không dùng "shall/phải" trong mục này. -->
- 2.1 Bối cảnh sản phẩm, hệ thống liên quan: <1 sơ đồ hoặc danh sách; Ví dụ: "Dịch vụ đăng nhập gọi dịch vụ Email để gửi liên kết đặt lại">
- 2.2 Stakeholder và nhóm người dùng:

| Stakeholder / nhóm người dùng | Đặc điểm | Nhu cầu (yêu cầu của stakeholder) | Nguồn |
|---|---|---|---|
| Người dùng đã đăng ký | Không chuyên kỹ thuật, dùng di động | Lấy lại quyền truy cập không cần hỗ trợ | CR-014 |

- 2.3 Ràng buộc, giả định, phụ thuộc: bảng `ID | Loại (ràng buộc/giả định/phụ thuộc) | Nội dung | Nguồn | Trạng thái`. Giả định chưa xác nhận là giả thuyết kèm mã Q-.

## 3. Yêu cầu chức năng
<!-- [Bắt buộc] Mỗi yêu cầu một khối (yêu cầu hệ thống/phần mềm theo 29148). Nhóm theo tính năng. Sao chép khối cho từng REQ.
Câu phát biểu bắt đầu bằng "Hệ thống phải", một chủ thể, một động từ, điều kiện đo được. Tối đa 3 dòng. -->
### REQ-NNN <tên ngắn>
- Phát biểu: Hệ thống phải <hành vi> khi <điều kiện>. (Ví dụ: Hệ thống phải gửi liên kết đặt lại trong 60 giây sau yêu cầu hợp lệ.)
- Lý do / nguồn: <vì sao cần; CR-, RULE-, họp, quan sát>
- Ưu tiên (MoSCoW): Must / Should / Could / Won't
- Tiêu chí chấp nhận: Given <bối cảnh>, when <hành động>, then <kết quả>. (ít nhất một; Tester viết được test)
- Phương pháp kiểm chứng: test / demonstration / analysis / inspection
- Trạng thái: hypothesis / confirmed (do ai, ngày nào)     - mã Q- nếu là giả thuyết
- Liên kết: CR-, RULE-, US-, NFR-

## 4. Yêu cầu phi chức năng
<!-- [Bắt buộc] Mỗi NFR có số hiệu, ngưỡng, cách đo. Không có ngưỡng thì chưa phải yêu cầu. -->

| ID | Nhóm (hiệu năng, bảo mật, khả dụng, tin cậy...) | Phát biểu (phải) | Ngưỡng | Cách đo | Ưu tiên | Nguồn |
|---|---|---|---|---|---|---|
| NFR-001 | Hiệu năng | Hệ thống phải phản hồi yêu cầu đặt lại | p95 < 500 ms ở 100 req/s | Kiểm thử tải | Must | CR-014 |

## 5. Giao diện bên ngoài
<!-- [Bắt buộc] Mỗi giao diện một dòng; chi tiết nằm ở ICD (A.9) hoặc đặc tả màn hình (A.10). -->
- Giao diện người dùng: <trỏ tới docs/03-design/>
- Giao diện hệ thống: <tên, chiều, giao thức, liên kết ICD>
- Giao diện phần cứng: <hoặc "không có">

## 6. Dữ liệu
<!-- [Bắt buộc] Chỉ thực thể ở mức nghiệp vụ; lược đồ vật lý thuộc A.35. -->
| Thực thể | Thuộc tính chính | Dữ liệu cá nhân? (Có/Không) | Thời hạn lưu | Nguồn |
|---|---|---|---|---|

## 7. Ma trận truy vết
<!-- [Bắt buộc] Liên kết docs/01-business-analysis/rtm.md (A.5), hoặc nhúng bảng. Mọi REQ Must đều có mặt. -->

## 8. Câu hỏi mở và quyết định cần có
<!-- [Bắt buộc] Mọi điều chưa xác nhận. Agent lập CD-, không tự quyết câu hỏi nghiệp vụ. -->
| ID | Câu hỏi / quyết định | Người nêu | Người trả lời | Cần trước ngày | Ảnh hưởng (REQ-) |
|---|---|---|---|---|---|
| Q-001 | Liên kết đặt lại hết hạn sau 15 hay 60 phút? | BA | Stakeholder | <ngày> | REQ-031 |

## Hình / sơ đồ
<!-- [Bắt buộc] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->

![Hình 1.1. Sơ đồ ngữ cảnh của <sản phẩm>](img/srs-context.svg)
- File nguồn: docs/img/srs-context.mmd hoặc .svg
- Văn bản thay thế: Sản phẩm ở giữa, người dùng và hệ thống ngoài xung quanh

![Hình 1.2. Use-case / luồng chính](img/srs-usecases.svg)
- File nguồn: docs/img/srs-usecases.mmd hoặc .svg
- Văn bản thay thế: Tác nhân và use-case, hoặc các bước luồng chính

![Hình 1.3. Trạng thái của <thực thể>](img/srs-state-<entity>.svg)
- File nguồn: docs/img/srs-state-<entity>.mmd hoặc .svg
- Văn bản thay thế: Các trạng thái và chuyển trạng thái (bỏ qua nếu không có thực thể có vòng đời, nêu lý do)

## Điều kiện hoàn thành
- [ ] Front-matter đầy đủ, đã đặt version, status `review` hoặc `approved` do đúng vai trò đặt
- [ ] Mỗi REQ có một phát biểu ("phải"), ưu tiên, tiêu chí chấp nhận và phương pháp kiểm chứng
- [ ] Mỗi REQ và NFR đạt: cần thiết, không mơ hồ, kiểm chứng được, đơn nhất, nhất quán
- [ ] Không còn từ mơ hồ thiếu số; không có yêu cầu ghép "và/hoặc"
- [ ] Mỗi sự kiện có nguồn; mục chưa xác nhận đánh dấu giả thuyết kèm mã Q-
- [ ] Mọi REQ Must có trong ma trận truy vết
- [ ] Không còn "TBD"; mục mở là mã Q- hoặc CD-
- [ ] Không có thiết kế, code hay lựa chọn công nghệ trong yêu cầu (đưa vào ADR)
- [ ] Các hình bắt buộc tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
