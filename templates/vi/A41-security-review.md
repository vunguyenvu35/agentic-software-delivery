---
id: DOC-SECREVIEW-AAAA-MM-DD   # ví dụ DOC-SECREVIEW-2026-12-15
status: draft                  # draft / review / approved
date: AAAA-MM-DD
author-role: Security
sources: <diff/PR/commit, TM-NNN, SRS, kết quả quét CI, OWASP ASVS, OWASP Top 10:2025>
links: <TM-, CR-, REQ-, NFR-, E1-NN, DEF-, ADR->
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: ghi kết quả rà bảo mật một thay đổi cụ thể và kết luận đạt hay không đạt trước khi sang Tester/merge.
Người viết: Security (khác Engineer viết mã). Người duyệt: TA; PM cho rủi ro chấp nhận (cùng stakeholder). Tham vấn (C): Engineer, Reviewer, Tester.
Lưu tại: docs/05-quality/reports/AAAA-MM-DD-security-review-<chủ-đề>.md.
Tạo khi: thay đổi đụng xác thực, phân quyền, dữ liệu cá nhân, thanh toán, tích hợp ngoài, hoặc thêm phụ thuộc mới; ở bước 3.5 sau Engineer, trước Tester (ch.14.2, 16.2).
Cập nhật khi: Engineer sửa phát hiện và gửi lại (tạo bản r2 trong cùng file hoặc file mới ghi rõ vòng).
Cổng: "Bảo mật" (E.1): threat model có cho tính năng nhạy cảm; quét CI sạch; không còn phát hiện Critical/High chưa xử lý hoặc chưa được chấp nhận.
Chuẩn: OWASP ASVS, OWASP Top 10:2025, STRIDE (đối chiếu TM-).
Đầu vào: diff, TM- liên quan, SRS/NFR bảo mật, báo cáo quét CI (phụ thuộc, bí mật, SAST).
Hình: DFD tham chiếu từ TM- (bắt buộc dẫn); biểu đồ phát hiện theo mức nghiêm trọng (tùy chọn).
Độ dài: 55-100 dòng.
Lỗi thường gặp: (1) tích "đạt" mà không ghi bằng chứng (lệnh, file:dòng, kết quả quét); (2) phạm vi rà không nêu rõ commit nên không biết đã rà gì; (3) phát hiện không có mức nghiêm trọng hoặc đề xuất sửa; (4) agent tự ghi rủi ro chấp nhận thay người có quyền.
-->

# Rà bảo mật — <chủ-đề>   Commit: <hash>   Người viết mã: <vai/phiên>   Người rà: Security

## 1. Phạm vi
<!-- [Bắt buộc] Commit/PR, file, module đã rà; phần không rà và lý do; TM- liên quan. -->
- Thay đổi: <PR/commit>. Đã rà: <file, module>. Không rà: <phần, lý do>. Threat model: TM-NNN.

## 2. Kiểm tra theo OWASP
<!-- [Bắt buộc] Duyệt đủ 10 nhóm Top 10:2025, thêm chương ASVS liên quan. Kết quả: Đạt / Phát hiện / Không áp dụng (lý do). Bằng chứng là lệnh, file:dòng hoặc báo cáo quét. -->
| Nhóm | ASVS chương | Kết quả | Bằng chứng | Phát hiện |
|---|---|---|---|---|
| A01 Kiểm soát truy cập hỏng | V8 | Đạt | kiểm quyền ở máy chủ `file.php:42` | |
| A02 Cấu hình sai bảo mật | V13 | | | |
| A03 Lỗi chuỗi cung ứng phần mềm | V15 | | quét phụ thuộc CI | |
| A04 Lỗi mật mã | V11 | | | |
| A05 Injection | V1 | | | |
| A06 Thiết kế không an toàn | V2 | | đối chiếu TM-NNN | |
| A07 Lỗi xác thực | V6, V7 | | | |
| A08 Lỗi toàn vẹn phần mềm hoặc dữ liệu | V15 | | | |
| A09 Lỗi ghi log và cảnh báo bảo mật | V16 | | | |
| A10 Xử lý sai điều kiện ngoại lệ | V16 | | | |

<!-- Số chương ASVS ghi theo phiên bản đang dùng; ghi phiên bản ASVS ở đây: <5.0>. -->

## 3. Phát hiện
<!-- [Bắt buộc, có thể rỗng] Mức: Critical / High / Medium / Low / Info. Mỗi phát hiện có vị trí, mô tả, tác động, đề xuất sửa. -->
| ID | Mức | Nhóm OWASP | Vị trí | Mô tả và tác động | Đề xuất sửa | Trạng thái |
|---|---|---|---|---|---|---|
| SEC-01 | High | A05 | `file.php:87` | Ví dụ: tham số `id` nối chuỗi vào SQL | Dùng truy vấn tham số hóa | Mở / Đã sửa r2 / Chấp nhận |

## 4. Kết luận
<!-- [Bắt buộc] ĐẠT / ĐẠT CÓ ĐIỀU KIỆN / KHÔNG ĐẠT, kèm một câu lý do. KHÔNG ĐẠT nếu còn Critical/High chưa sửa hoặc chưa được chấp nhận. -->
Kết luận: <...>. Lý do: <...>.

## 5. Rủi ro chấp nhận
<!-- [Bắt buộc, có thể rỗng] Chỉ người có quyền ghi tên và ngày; agent chỉ đề xuất và mở CD-. -->
| Phát hiện | Lý do | Người chấp nhận | Ngày | Hạn xem lại | CD- |
|---|---|---|---|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: dẫn DFD từ TM-NNN (không vẽ lại khác bản gốc). [Tùy chọn] Hình 2: số phát hiện theo mức nghiêm trọng. -->
![Hình 5.1. DFD của TM-NNN dùng làm căn cứ rà](../../02-architecture/threat-models/img/tm-NNN-dfd.svg)
- File nguồn: `docs/02-architecture/threat-models/img/tm-NNN-dfd.mmd`. Alt text: <mô tả luồng và ranh giới tin cậy>.
- (Tùy chọn) `![Hình 5.2. Phát hiện theo mức nghiêm trọng](img/AAAA-MM-DD-sec-findings.svg)`, nguồn: <file>.

## Điều kiện hoàn thành
- [ ] Phạm vi nêu commit/PR cụ thể và phần không rà.
- [ ] Đủ 10 nhóm Top 10:2025, mỗi nhóm có kết quả và bằng chứng hoặc lý do "không áp dụng".
- [ ] Mỗi phát hiện có mức, vị trí, đề xuất sửa và trạng thái.
- [ ] Kết luận một trong ba giá trị, khớp với phát hiện còn mở.
- [ ] Rủi ro chấp nhận có tên người và ngày; không do agent tự quyết.
- [ ] Đối chiếu TM-: mỗi mối đe dọa Vừa trở lên có biện pháp đã cài.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-; không chứa bí mật hay dữ liệu thật.
