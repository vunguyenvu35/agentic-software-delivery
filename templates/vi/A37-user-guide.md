---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA            # hoặc Designer
sources: SRS, đặc tả màn hình (docs/03-design/screens/), bản dựng đã PASS, báo cáo kiểm thử
links: REQ-, US-, TC-, DOC-NNN (đặc tả màn hình)
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: giúp người dùng cuối hoàn thành từng việc của họ mà không cần hỏi.
Người viết (R): BA hoặc Designer. Người duyệt (A): PM. Tham vấn (C): Tester (chạy lại từng bước), Engineer, Designer.
Lưu tại: docs/09-user-guide/user-guide.md (sản phẩm lớn: một file mỗi nhóm việc, user-guide-<nhóm>.md).
Tạo khi: tính năng có thể phát hành (đã PASS ở bước 4). Cập nhật khi: đổi giao diện hoặc hành vi; mỗi phát hành. Cổng: ⑤ PM → nhánh chính (tài liệu cập nhật); mỗi bước được Tester chạy lại trên bản dựng.
Chuẩn: không có; viết theo nhiệm vụ của người dùng (task-oriented), nhãn đúng chữ trên giao diện.
Đầu vào: SRS, đặc tả màn hình, bảng thuật ngữ, báo cáo kiểm thử. Độ dài: 15-40 dòng mỗi việc.
Phản mẫu: (1) mô tả tính năng thay vì việc người dùng làm; (2) bước chép từ SRS không chạy thử, nhãn lệch giao diện; (3) bỏ phần lỗi thường gặp; (4) dùng từ nội bộ không có trong thuật ngữ.
Hình (bắt buộc): một ảnh chụp có chú thích cho mỗi bước của việc nếu có giao diện; việc không có giao diện thì không bắt buộc (ghi lý do). Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# Hướng dẫn sử dụng — <sản phẩm>

## 1. Giới thiệu
<!-- [Bắt buộc] Dành cho ai, cần gì để bắt đầu (tài khoản, phiên bản), cách đọc tài liệu. 3-6 dòng. -->

## 2. Các việc thường làm
<!-- [Bắt buộc] Mỗi việc một mục con 2.x theo đúng khuôn dưới; tên việc bắt đầu bằng động từ. -->

### 2.1 <Động từ + đối tượng> (ví dụ: Đặt lại mật khẩu)
- **Mục tiêu:** một câu, kết quả người dùng muốn có.
- **Điều kiện trước:** tài khoản, quyền, dữ liệu cần có.
- **Các bước:** (một hành động mỗi bước, nhãn đúng chữ giao diện in đậm)
  1. Mở màn **Đăng nhập**, chọn **Quên mật khẩu**.
  2. Nhập **Địa chỉ email**, chọn **Gửi**.
- **Kết quả:** điều người dùng thấy khi thành công.
- **Lỗi thường gặp:**

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| "Email không hợp lệ" | Sai định dạng | Nhập lại đúng định dạng |

## 3. Thuật ngữ
<!-- [Bắt buộc] Khớp bảng Dùng / Không dùng. -->
| Thuật ngữ | Nghĩa |
|---|---|

## 4. Nhận trợ giúp
<!-- [Bắt buộc] Kênh hỗ trợ, thông tin cần cung cấp khi báo lỗi. Không đưa dữ liệu nhạy cảm vào ảnh chụp. -->

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Ảnh chụp có chú thích của bước](img/task-<n>-step-<m>.svg)
- Nguồn: `docs/09-user-guide/img/task-<n>-step-<m>.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Mỗi việc có đủ: mục tiêu, điều kiện trước, các bước, kết quả, lỗi thường gặp.
- [ ] Mỗi việc ứng với ít nhất một REQ/US.
- [ ] Mỗi bước đã được Tester chạy trên bản dựng; nhãn khớp giao diện.
- [ ] Thuật ngữ khớp bảng Dùng / Không dùng.
- [ ] Không có "TBD"; chưa kiểm được thì ghi rõ và tạo task.
- [ ] Ảnh chụp không chứa dữ liệu cá nhân thật.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
