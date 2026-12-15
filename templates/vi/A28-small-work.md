---
id: E1-05                 # ID hạng mục backlog mà phiếu này thuộc về
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM           # PM mở phiếu; Engineer và Tester điền phần của mình
sources: <hạng mục backlog, CR-, báo lỗi, góp ý review>
links: <REQ-, DEF-, CR-, các hạng mục E- liên quan>
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: ghi yêu cầu, tiêu chí, thay đổi và xác nhận độc lập của việc mức 0 hoặc mức 1 trong một file, để việc nhỏ có dấu vết mà không cần SRS.
Người viết: PM (mục 1-3), Engineer (mục 4), Tester (mục 5). Người duyệt: Tester xác nhận PASS; PM merge. Người góp ý (C): không có.
Lưu tại: mô tả PR; nếu không dùng PR thì docs/08-implementation/reports/AAAA-MM-DD-small-<ID>.md (ví dụ 2026-12-11-small-E1-05.md).
Tạo khi: PM gán mức 0 hoặc 1 lúc tiếp nhận (mục 4.8). Cập nhật khi: Engineer làm xong, Tester xác nhận, hoặc xuất hiện điều kiện nâng mức.
Cổng: "Mức 0-1 (việc nhỏ)" trong E.1: không có điều kiện nâng mức, test hiện có xanh, một agent khác xác nhận, phiếu đã điền. Cần status approved trước khi merge.
Hình (tùy chọn): Không bắt buộc: phiếu dài 15-30 dòng, sơ đồ không thêm giá trị. Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: không có.
Đầu vào: hạng mục backlog, docs/00-overview/process.md (bảng mức, danh sách nâng mức), docs/00-overview/context.md. Độ dài: 15-30 dòng.
Lỗi hay gặp: (1) Engineer tự ghi "PASS" ở mục 5. (2) Tiêu chí không kiểm được ("chạy tốt"). (3) Bỏ qua kiểm tra nâng mức vì thay đổi "trông nhỏ". (4) Dán nguyên spec hoặc diff thay vì lệnh và kết quả.
-->

# E1-05 — <tiêu đề>   Mức: 0 Sửa nhanh / 1 Việc nhỏ   Đường: nhanh / thường
<!-- [Bắt buộc] Mỗi trường một dòng; xóa lựa chọn không dùng. Ví dụ: "E1-05 — Sửa lỗi chính tả trang đặt lại mật khẩu   Mức: 0   Đường: nhanh" -->

| Trường | Giá trị |
|---|---|
| Người yêu cầu | <vai hoặc người> |
| Loại | lỗi minor / chỉnh nhỏ / bảo trì |
| Nhánh | <tên nhánh> |
| Token | <lấy từ báo cáo chi phí của công cụ; để trống đến khi xong> |
| Điểm (nếu dùng, mục 4.12) | <0-12 và bậc Fibonacci, hoặc "không dùng"> |
| Stakeholder chọn một agent | có / không; nếu có: ai, ngày, rủi ro chấp nhận |

## 1. Vấn đề (1-3 câu) — PM
<!-- [Bắt buộc] Cái gì sai hoặc cần, không nêu giải pháp. Tối đa 3 câu. Ví dụ: Email đặt lại mật khẩu ghi "Dat lai mat khau"; cần có dấu "Đặt lại mật khẩu". -->

## 2. Tiêu chí chấp nhận (1-3 dòng, kiểm được) — PM (mức 1)
<!-- [Bắt buộc với mức 1; tùy chọn với mức 0] Mỗi dòng kiểm được bằng lệnh hoặc quan sát. Ví dụ: Khi render email đặt lại mật khẩu thì tiêu đề là "Đặt lại mật khẩu". -->

## 3. Kiểm tra nâng mức: bảo mật / dữ liệu / API / mặc định / cần stakeholder quyết?
<!-- [Bắt buộc] Đánh dấu từng dòng; bất kỳ "có" nào thì dừng, báo PM, lên mức 2. -->
- [ ] Đụng xác thực, phân quyền, thanh toán, dữ liệu cá nhân hoặc bí mật: Không
- [ ] Đổi schema, migration, API, ABI hoặc định dạng dữ liệu lưu: Không
- [ ] Đổi hành vi mặc định người dùng thấy hoặc cần stakeholder quyết: Không
- [ ] Tiêu chí viết được trong 1-3 câu và ước lượng nằm trong mức: Có

## 4. Đã làm: thay đổi, test thêm, lệnh chạy, kết quả — Engineer
<!-- [Bắt buộc] Tối đa 15 dòng. Chỉ ghi lệnh và kết quả; không chép spec. Không ghi PASS. Ví dụ: Sửa `mail/reset.txt`. Thêm test `test_reset_subject`. `make test` -> 212 passed. -->

## 5. Xác nhận: PASS / FAIL, ghi chú — Tester
<!-- [Bắt buộc] Agent khác với Engineer. Đường nhanh: CI xanh + tuần rà mẫu; Tester điền khi rà lô. Ví dụ: PASS. Chạy lại `make test` (212 passed), đọc diff (1 file, 2 dòng). -->

## Hình / sơ đồ
<!-- [Tùy chọn] Lý do: Không bắt buộc: phiếu dài 15-30 dòng, sơ đồ không thêm giá trị. File nguồn trong repo (SVG hoặc Mermaid), ảnh đã render, chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. luồng xử lý nếu việc bị nâng mức](img/small-work-flow.svg)
- File nguồn: img/small-work-flow.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Đã ghi mức (0 hoặc 1) và không có điều kiện nâng mức nào đánh dấu "có".
- [ ] Mục 2 có tiêu chí kiểm được bằng lệnh hoặc quan sát (mức 1).
- [ ] Đã ghi tên nhánh và tác giả không tự merge.
- [ ] Mục 4 liệt kê lệnh đã chạy và kết quả, không tuyên bố PASS.
- [ ] Mục 5 do agent khác điền, hoặc CI cộng rà mẫu ở đường nhanh.
- [ ] Dòng backlog và commit đều trỏ tới ID (Conventional Commit).
- [ ] Trường Token đã điền khi đóng phiếu.
- [ ] Không còn "TBD"; việc chưa rõ là ID Q-.
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4 (nếu có hình).
