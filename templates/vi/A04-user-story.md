---
id: US-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA
sources: CR-NNN, phỏng vấn <ngày>, SRS mục 2.2
links: REQ-NNN, CR-NNN, docs/03-design/screens/<man-hinh>.md
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: nêu một nhu cầu người dùng và điều kiện chấp nhận để Tester viết ca kiểm thử và Designer thiết kế màn hình.
Người viết (Owner): BA. Người duyệt (Approver): Stakeholder (product owner). Người góp ý (Reviewers, C): Designer, Tester, Engineer.
Lưu tại: docs/01-business-analysis/user-stories.md (nhiều story, mỗi story một tiêu đề) hoặc trong SRS; mỗi story một file chỉ khi lớn.
Tạo khi: một REQ có luồng người dùng nhìn thấy (bước 1). Cập nhật khi: REQ liên kết hoặc tiêu chí chấp nhận đổi.
Cổng: (1) BA -> TA/Engineer; story phải nhất quán với SRS đã duyệt và liên kết ít nhất một REQ.
Tiêu chuẩn: INVEST (độc lập, thương lượng được, có giá trị, ước lượng được, nhỏ, kiểm thử được); 29148 yêu cầu stakeholder.
Đầu vào: CR-, SRS mục 2.2 (nhóm người dùng), RULE- liên quan. Độ dài: 6-15 dòng mỗi story.
Lỗi thường gặp: story là công việc ("Là lập trình viên"); thiếu vế giá trị; tiêu chí không thể fail;
story không liên kết REQ; nhiều hành động trong một story.
Hình: không bắt buộc với story một bước. Tùy chọn: sơ đồ luồng hoặc phác màn hình khi story có từ 4 bước hoặc có nhánh.
-->
# US-NNN <tiêu đề ngắn>
<!-- [Bắt buộc] Dạng: Là <vai trò người dùng trong SRS 2.2>, tôi muốn <một hành động> để <giá trị>. Ví dụ: Là người dùng đã đăng ký, tôi muốn đặt lại mật khẩu qua email để lấy lại quyền truy cập mà không gọi hỗ trợ. -->
Là <vai trò người dùng>, tôi muốn <hành động> để <giá trị>.

- REQ liên quan: <REQ-NNN, ...>   <!-- [Bắt buộc] ít nhất một -->
- Ưu tiên: Must / Should / Could / Won't   <!-- [Bắt buộc] cùng thang với SRS -->
- Trạng thái: hypothesis / confirmed (do ai, ngày nào)   <!-- [Bắt buộc] -->

## Tiêu chí chấp nhận
<!-- [Bắt buộc] 2-6 mục đánh số; mỗi mục dạng Given/When/Then, quan sát được, trả lời đạt/không đạt. Có ít nhất một ca lỗi hoặc biên. -->
1. Given <bối cảnh>, when <hành động>, then <kết quả>.
   Ví dụ: Given email đã đăng ký, when người dùng yêu cầu đặt lại, then email chứa liên kết dùng một lần được gửi trong 60 giây.
2. Given email chưa đăng ký, when người dùng yêu cầu đặt lại, then hiện cùng thông báo xác nhận và không gửi email.

## Ngoài phạm vi
<!-- [Bắt buộc] Ít nhất một dòng, hoặc "không có". Ngăn phình phạm vi. -->

## Ghi chú thiết kế
<!-- [Tùy chọn] Liên kết màn hình trong docs/03-design/ và quy tắc RULE-; không thiết kế hình ảnh ở đây. -->

## Hình / sơ đồ
<!-- [Tùy chọn] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->
Tùy chọn: story một bước không cần sơ đồ.

![Hình 2.1. Luồng của US-NNN](img/us-NNN-flow.svg)
- File nguồn: docs/img/us-NNN-flow.mmd hoặc .svg
- Văn bản thay thế: Các bước và nhánh của story

## Điều kiện hoàn thành
- [ ] Theo dạng "Là / tôi muốn / để" với vai trò người dùng có tên trong SRS
- [ ] Liên kết ít nhất một REQ, và REQ đó ghi US- này ở mục Liên kết
- [ ] Ít nhất 2 tiêu chí Given/When/Then, một tiêu chí là ca lỗi hoặc biên
- [ ] Mỗi tiêu chí kiểm tra được đạt/không đạt, không cần ý kiến
- [ ] Đã nêu phần ngoài phạm vi
- [ ] Không còn "TBD"; mục mở là mã Q-
- [ ] Các hình đã dùng tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
