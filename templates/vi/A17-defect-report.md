---
id: DEF-NNN               # ví dụ: DEF-051
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Tester
sources: ca test thất bại (TC-), log chạy, REQ-/RULE- vi phạm
links: TC-120, REQ-032, DOC-TESTREPORT-E3-07-r1, E3-07
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: cho Engineer tái hiện và sửa lỗi mà không phải hỏi lại.
Người viết: Tester. Người duyệt: PM (đặt Ưu tiên P1-P4). Tham vấn (C): Engineer (nhận), BA (nếu lỗi do spec).
Lưu tại: docs/05-quality/reports/AAAA-MM-DD-DEF-NNN-<tóm tắt>.md (ví dụ 2026-12-10-DEF-051-reset-link-reuse.md).
Tạo khi: Tester gặp hành vi sai lệch tái hiện được so với REQ/RULE. Cập nhật khi: đổi Trạng thái (mới / đang sửa / đã sửa / đã kiểm lại / đóng); chỉ Tester chuyển sang "đã kiểm lại" và "đóng".
Cổng: ④ (E.1): FAIL phải kèm báo cáo lỗi tái hiện được; PASS cần 0 blocker/major mở (ch.4.5).
Chuẩn: ISO/IEC/IEEE 29119-3 (test incident report).
Đầu vào: ca test thất bại, log, spec. Độ dài: 0,5-1 trang.
Anti-pattern: (1) bước tái hiện thiếu cấu hình/dữ liệu; (2) mô tả nguyên nhân như sự thật khi chưa kiểm chứng; (3) gộp nhiều lỗi vào một DEF; (4) log/ảnh chứa dữ liệu nhạy cảm.
Hình (bắt buộc với lỗi UI): ảnh chụp hoặc log chụp kết quả thực tế. Lỗi không phải UI: log là đủ, hình tùy chọn. Hình là file trong repo (PNG/SVG), kiểm trước khi commit.
-->

# DEF-NNN — <tóm tắt: hiện tượng + điều kiện>
- Mức độ: <blocker / major / minor / trivial>     - Ưu tiên (PM đặt): <P1-P4>
- Phiên bản/commit: <hash>   Môi trường: <OS, runtime, cấu hình>   Tần suất: <luôn / thỉnh thoảng (x/10) / một lần>
- Phát hiện ở: <vòng r<N>, TC->   Người giữ: <Engineer>   Trạng thái: <mới / đang sửa / đã sửa / đã kiểm lại / đóng>
<!-- Mức độ (ch.4.5): blocker = không dùng được, mất dữ liệu, lỗi bảo mật; major = chức năng chính hỏng, khó vòng qua; minor = chức năng phụ hỏng, dễ vòng qua; trivial = thẩm mỹ, câu chữ. -->

## 1. Bước tái hiện (đủ chi tiết, gồm cấu hình và dữ liệu)
<!-- [Required] Đánh số; người khác làm theo được từ trạng thái sạch; nêu dữ liệu và cấu hình cụ thể. -->
Ví dụ: 1. Tạo tài khoản a@x.test. 2. Yêu cầu đặt lại mật khẩu, lấy liên kết. 3. Mở liên kết ở hai tab. 4. Bấm "Đặt mật khẩu" ở cả hai tab gần như cùng lúc.

## 2. Kết quả mong đợi (theo REQ/RULE nào)
<!-- [Required] Trích ID và nội dung yêu cầu; không suy từ mã. -->
Ví dụ: REQ-032, chỉ một lần đặt thành công.

## 3. Kết quả thực tế (kèm log, ảnh, không chứa dữ liệu nhạy cảm)
<!-- [Required] Mô tả quan sát được; đính kèm log/ảnh (xem mục Hình). Che mật khẩu, token, email thật. -->
Ví dụ: cả hai lần trả 200; token vẫn dùng được.

## 4. Ca test thất bại / ca cần thêm
<!-- [Required] TC- đã thất bại; nếu chưa có ca bắt được lỗi, đề xuất ca mới với Ref. -->
- Thất bại: TC-120   Cần thêm: ca đồng thời cho REQ-032

## 5. Ghi chú nguyên nhân (không bắt buộc)
<!-- [Optional] Chỉ giả thuyết có đánh dấu "giả thuyết"; không bắt buộc, Engineer xác định nguyên nhân. -->

## Hình / sơ đồ
<!-- [Required] Bắt buộc với lỗi UI; lỗi khác ghi "Không áp dụng: không phải lỗi UI, log ở mục 3". Mỗi hình: file trong repo (PNG/SVG), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 17.1. Ảnh chụp/log kết quả thực tế](img/def-actual.svg)
- Nguồn: docs/05-quality/reports/img/def-actual.png   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Bước tái hiện chạy được từ trạng thái sạch, có cấu hình và dữ liệu.
- [ ] Mong đợi trích REQ-/RULE- cụ thể.
- [ ] Kết quả thực tế có log hoặc ảnh, không chứa dữ liệu nhạy cảm.
- [ ] Mức độ và tần suất đã ghi; Ưu tiên do PM đặt, không do Tester.
- [ ] Mỗi DEF chỉ một lỗi; có TC- thất bại hoặc ca đề xuất thêm.
- [ ] Nguyên nhân chưa kiểm chứng được đánh dấu "giả thuyết".
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
