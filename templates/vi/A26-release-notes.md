---
id: release-notes-<phiên bản>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <backlog (việc Xong), báo cáo kiểm thử PASS, migration.md, diff API>
links: <E- đã xong, REQ-, CR-, ADR-, MIG-, RB->
version: <phiên bản phát hành, ví dụ 1.4.0>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: cho người dùng và vận hành biết bản này đổi gì, có gì phá vỡ, và phải làm gì khi nâng cấp.
Người viết (R/A): PM. Tham vấn (C): Engineer (thay đổi phá vỡ, cấu hình), SRE (lưu ý vận hành), Data/DBA (migration). Người duyệt: stakeholder cho bản phát hành.
Lưu tại: docs/06-governance/release-notes.md (mục mới ở đầu file, mới nhất trên cùng) hoặc docs/06-governance/release-notes/<phiên bản>.md nếu mỗi bản một file; ghi lựa chọn vào process.md.
Tạo khi: chuẩn bị phát hành sau khi các việc của bản đã Xong. Cập nhật khi: phát hành bản vá; không sửa lại bản đã phát hành.
Cổng: cổng ⑤ (E.1) cần ghi chú phát hành cập nhật trước khi merge; cổng Production (E.1) cần người duyệt và rollback.
Chuẩn: không có (có thể theo Keep a Changelog).
Đầu vào: backlog (việc Xong của bản), báo cáo kiểm thử, migration.md, diff hợp đồng giao diện.
Độ dài: 20-80 dòng; mỗi mục một dòng.
Hình (tùy chọn): sơ đồ thứ tự nâng cấp (migration, flag, triển khai). Tùy chọn: chỉ cần khi có migration hoặc thay đổi phá vỡ với nhiều bước; còn lại ghi "không có hình". Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) liệt kê commit thay vì thay đổi người dùng thấy; (2) bỏ thay đổi phá vỡ hoặc không có cách chuyển đổi; (3) nhắc tính năng chưa qua cổng PASS; (4) thiếu ID để truy vết.
-->
# <Sản phẩm> <phiên bản> — AAAA-MM-DD
<!-- [Bắt buộc] Phiên bản theo quy ước dự án (ví dụ SemVer). Đổi API có phá vỡ thì tăng phiên bản chính. -->

## Mới
<!-- [Bắt buộc, ghi "không có" nếu trống] Mỗi dòng: điều người dùng làm được, kèm ID. Không nêu tên hàm, file. -->
- Người dùng tự đặt lại mật khẩu qua email (E3-07, REQ-031…034).

## Thay đổi
<!-- [Bắt buộc, ghi "không có" nếu trống] Hành vi cũ → hành vi mới. -->
- Link xác nhận email hết hạn sau 30 phút (trước đây 24 giờ) (CD-07).

## Sửa lỗi
<!-- [Bắt buộc, ghi "không có" nếu trống] Mỗi dòng: triệu chứng người dùng thấy, kèm DEF-NNN. -->
- Sửa lỗi đăng nhập thất bại với mật khẩu chứa ký tự Unicode (DEF-012).

## Thay đổi phá vỡ và cách chuyển đổi
<!-- [Bắt buộc] Mỗi thay đổi phá vỡ có: ai bị ảnh hưởng, phải làm gì, từ phiên bản nào. Ghi "không có" nếu thật sự không có. -->
| Thay đổi | Ai bị ảnh hưởng | Cách chuyển đổi | ID |
|---|---|---|---|
| Trường `token` của API đổi thành `reset_token` | Ứng dụng gọi API v1 | Đổi tên trường trước khi nâng cấp | ICD-… / ADR-013 |

## Lưu ý vận hành (migration, flag, cấu hình)
<!-- [Bắt buộc] Migration (MIG-), feature flag (tên, chủ, hạn gỡ), biến cấu hình mới, thứ tự triển khai, cách rollback (RB-). -->
- Migration MIG-004 thêm bảng `password_reset`; rollback bằng RB-004. Flag `reset_password`, chủ: PM, gỡ sau 2 tuần ổn định.

## Hình / sơ đồ
<!-- [Tùy chọn] Sơ đồ thứ tự nâng cấp (migration, flag, triển khai). Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản. Tùy chọn: chỉ cần khi có migration hoặc thay đổi phá vỡ với nhiều bước; còn lại ghi "không có hình". -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/upgrade-order.svg)
- Nguồn: `docs/<nhóm>/img/upgrade-order.svg` (hoặc `upgrade-order.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Mọi mục "Mới", "Thay đổi", "Sửa lỗi" đều tham chiếu ID backlog, REQ-, hoặc DEF-.
- [ ] Chỉ nêu việc đã qua cổng PASS của Tester.
- [ ] Mỗi thay đổi phá vỡ có đối tượng bị ảnh hưởng và cách chuyển đổi cụ thể.
- [ ] Mục vận hành nêu migration, flag, cấu hình, rollback, hoặc ghi "không có".
- [ ] Viết bằng ngôn ngữ người dùng, không dán commit hoặc tên nội bộ.
- [ ] Các mục trống ghi "không có", không để trống.
- [ ] Có người duyệt phát hành (stakeholder) trước khi chuyển `approved`.
- [ ] Không còn "TBD"; đã xóa khối TEMPLATE GUIDE.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
