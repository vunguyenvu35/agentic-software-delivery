---
id: DOC-REVIEW-E3-07-r1   # DOC-REVIEW-<ID task>-r<N>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Reviewer
sources: diff của commit <hash>, SRS, SAD, ADR-, SDP-NNN
links: SDP-NNN, E3-07, DOC-HANDOFF-E3-07-r1, ADR-012
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: ghi các điểm chất lượng mã còn tồn tại để Engineer sửa trước khi sang Tester.
Người viết: Reviewer (agent khác Engineer, không chung ngữ cảnh). Người duyệt: PM (nhận kết luận). Tham vấn (C): TA khi điểm liên quan ADR.
Lưu tại: docs/08-implementation/reports/AAAA-MM-DD-review-<chủ đề>-r<N>.md.
Tạo khi: hệ thống lớn hoặc theo mức quy trình yêu cầu review, sau handoff và trước/song song Tester. Cập nhật khi: mỗi vòng sửa là file r mới.
Cổng: "Review (hệ thống lớn)" trong E.1: Reviewer khác Engineer; 0 điểm "chặn". Đây là bước 3.5 (ch.10.3).
Chuẩn: không có (tiêu chí theo ch.4.7 và Phụ lục A.13).
Đầu vào: báo cáo bàn giao, diff, SRS, ADR, SDP. Độ dài: 1 trang.
Anti-pattern: (1) "LGTM" không nêu phạm vi đã rà; (2) điểm không có vị trí file:dòng; (3) trộn ý kiến sở thích vào mức "chặn"; (4) kết luận ĐẠT nhưng còn điểm "chặn".
Lưu ý: kết luận ĐẠT của review không phải PASS kiểm thử; chỉ Tester kết luận PASS.
Hình: không bắt buộc (biên bản dạng văn bản/bảng).
-->

# Review — <ID> r<N>   Commit: <hash>   Người viết mã: <Engineer>   Reviewer: <agent/vai>

## 1. Kết luận: ĐẠT / CẦN SỬA (còn điểm "chặn")
<!-- [Required] Chọn một. ĐẠT chỉ khi 0 điểm "chặn" ở mục 3. Nhắc: đây không phải PASS kiểm thử. -->
Kết luận: <ĐẠT | CẦN SỬA>. Số điểm chặn: <n>. Nên sửa: <n>. Gợi ý: <n>.

## 2. Phạm vi đã rà (file, module)
<!-- [Required] Liệt kê file/module đã đọc; nêu rõ phần KHÔNG rà và lý do. -->
- Đã rà: auth/reset.py, tests/test_reset.py
- Không rà: <phần, lý do>

## 3. Các điểm — mỗi dòng: mức (chặn / nên sửa / gợi ý), vị trí, vấn đề, đề xuất
<!-- [Required] Một dòng một điểm; chặn = sai spec/ADR, lỗ hổng, mất dữ liệu; nên sửa = lỗi tiềm ẩn, thiếu test; gợi ý = cải thiện. -->
Tiêu chí: đúng spec · xử lý lỗi · bảo mật · hiệu năng · dễ đọc, dễ bảo trì · test đủ · log/metric · tương thích ngược

| # | Mức | Vị trí (file:dòng) | Tiêu chí | Vấn đề | Đề xuất | Ref |
|---|-----|--------------------|----------|--------|---------|-----|
| 1 | chặn | auth/reset.py:42 | bảo mật | Ví dụ: token so sánh bằng `==`, trái ADR-012 | Dùng so sánh hằng thời gian | ADR-012 |

## 4. Điểm đã sửa so với vòng trước
<!-- [Required từ r2; "Không áp dụng" ở r1] Mỗi điểm vòng trước: đã sửa ở commit nào; Reviewer xác nhận lại. -->
| Điểm (vòng, #) | Commit sửa | Reviewer xác nhận |
|----------------|------------|-------------------|

## Hình / sơ đồ
<!-- [Optional] Chỉ thêm khi sơ đồ làm rõ một điểm "chặn"; nếu không, ghi "Không áp dụng". Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 13.1. Sơ đồ làm rõ một điểm review](img/review-figure.svg)
- Nguồn: docs/<nhóm>/img/review-figure.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Reviewer khác Engineer và không chung ngữ cảnh.
- [ ] Mục 2 nêu cả phần đã rà và phần không rà.
- [ ] Mỗi điểm có mức, vị trí file:dòng, vấn đề và đề xuất.
- [ ] Kết luận ĐẠT chỉ khi 0 điểm "chặn".
- [ ] Không viết "PASS" như kết luận kiểm thử.
- [ ] Từ r2: mọi điểm chặn vòng trước có trạng thái ở mục 4.
- [ ] Điểm cần quyết định nghiệp vụ được chuyển thành CD-, không tự quyết.
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
