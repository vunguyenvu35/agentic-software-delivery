---
id: SDP-NNN               # ví dụ: SDP-014
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Engineer
sources: SRS (REQ-, RULE-), SAD, ADR-, ghi chú khảo sát mã nguồn
links: E3-07, REQ-031, RULE-004, ADR-012, SCR-xx
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: chốt cách làm và thứ tự làm trước khi viết mã, để PM/Reviewer chặn sai hướng sớm.
Người viết: Engineer. Người duyệt: PM. Tham vấn (C): TA (nếu đụng kiến trúc), Tester (phần test mới).
Lưu tại: docs/08-implementation/implementation-plan-<ID task>.md (ví dụ implementation-plan-E3-07.md); mỗi task một file.
Tạo khi: task đã ở trạng thái "Selected" và đạt Definition of Ready. Cập nhật khi: phạm vi, phương án hoặc ADR thay đổi (ghi vào mục 3 hoặc 6, không viết lại âm thầm).
Cổng: bước 3 (ch.4); phải ở status approved trước khi viết mã; cổng ② (ADR Accepted) phải qua trước nếu đổi API/ABI/schema.
Chuẩn: không có (nên theo cấu trúc chia việc của ch.4.10 và 8.5).
Đầu vào: SRS approved, SAD, ADR liên quan, bộ test đã viết trước (ch.7.3), backlog.
Độ dài: 1-2 trang.
Anti-pattern: (1) liệt kê "sẽ làm tốt" mà không nêu module/file cụ thể; (2) thêm việc ngoài REQ đã chọn; (3) bỏ qua test hoặc tự ý đổi expected; (4) tự quyết câu hỏi nghiệp vụ thay vì tạo CD-.
Hình (bắt buộc): (1) sơ đồ module/phụ thuộc cho phần thay đổi (module đụng tới, hướng phụ thuộc); (2) sơ đồ tuần tự cho luồng mới. Là file trong repo (SVG/PNG/Mermaid), render và kiểm trước khi commit.
-->

# SDP-NNN — <tính năng>   Task: E-   Nhánh: <feature/...>

## 1. Phạm vi: REQ, RULE, ADR, màn hình liên quan
<!-- [Required] Bảng; mỗi REQ/RULE trong phạm vi một dòng; thêm dòng "Ngoài phạm vi" nếu cần. -->
| ID | Loại | Trong phạm vi? | Ghi chú |
|----|------|----------------|---------|
| REQ-031 | REQ | Có | Ví dụ: gửi liên kết đặt lại mật khẩu |
| ADR-012 | ADR | Tuân theo | Ví dụ: so sánh token hằng thời gian |

## 2. Phương án kỹ thuật: module đụng tới, API/ABI/schema thay đổi
<!-- [Required] Mỗi module/file một dòng; ghi rõ thay đổi công khai (API/ABI/schema) và có nâng version không. Quyết định kỹ thuật mới -> ADR, không viết ở đây. -->
| Module / file | Thay đổi | Công khai? | Version |
|---------------|----------|------------|---------|
| Ví dụ: auth/reset.py | Thêm hàm tạo token | Không | - |

## 3. Phân rã công việc: thứ tự, ước lượng, phụ thuộc
<!-- [Required] Mỗi bước <= nửa ngày; bước test đứng trước bước mã (TDD); ước lượng 3 điểm nếu rủi ro cao. -->
| # | Việc | Phụ thuộc | Ước lượng | Ref |
|---|------|-----------|-----------|-----|
| 1 | Chạy bộ test có sẵn, xác nhận đỏ đúng chỗ | - | 0.5h | REQ-031 |

## 4. Chiến lược test: ca có sẵn sẽ chạy, test mới cần Tester duyệt
<!-- [Required] Liệt kê TC- đã có và lệnh chạy; test mới đánh dấu "chờ Tester duyệt". Không sửa expected của ca có sẵn. -->
- Ca có sẵn: TC-101..TC-110. Lệnh: `<lệnh chạy>`
- Test mới (chờ Tester duyệt): <mô tả> -> Ref REQ-

## 5. Quan sát: log, metric, trace sẽ thêm
<!-- [Required] Mỗi dòng: loại, tên, khi nào phát, trường nhạy cảm bị cấm. Ghi "Không có" kèm lý do nếu không thêm. -->
- Ví dụ: log `reset_requested` (không ghi email thô), metric `reset_email_sent_total`.

## 6. Rủi ro, điểm cần spike, cần migration hay flag
<!-- [Required] Mỗi rủi ro một dòng với ID R-n hoặc link R1; nêu spike cần làm, migration (MIG-), feature flag. -->
| ID | Rủi ro / điểm chưa chắc | Cách xử lý (spike / flag / MIG-) | Q-/CD- liên quan |
|----|--------------------------|----------------------------------|------------------|

## 7. Điều kiện bàn giao
<!-- [Required] Chép điều kiện cổng ③ và thêm điều kiện riêng của task. -->
- Nhánh riêng, test xanh cục bộ, format/lint sạch, báo cáo bàn giao đủ (A12).
- Điều kiện riêng: <...>

## Hình / sơ đồ
<!-- [Required] Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 11.1. Sơ đồ module/phụ thuộc của phần thay đổi](img/sdp-modules.svg)
- Nguồn: docs/<nhóm>/img/sdp-modules.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>
![Hình 11.2. Sơ đồ tuần tự của luồng mới](img/sdp-sequence.svg)
- Nguồn: docs/<nhóm>/img/sdp-sequence.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Mọi REQ/RULE trong phạm vi có ID thật và có ít nhất một bước trong mục 3.
- [ ] Mục 3 đặt bước test trước bước mã.
- [ ] Mọi thay đổi API/ABI/schema có ADR `Accepted` hoặc ghi "không đổi".
- [ ] Không còn "TBD"; điểm chưa rõ là Q- hoặc CD- có ID.
- [ ] Không có việc nào ngoài phạm vi đã chọn.
- [ ] Đã nêu quan sát (log/metric) hoặc lý do không cần.
- [ ] Front-matter đủ 5 trường; status chuyển `approved` bởi PM.
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
