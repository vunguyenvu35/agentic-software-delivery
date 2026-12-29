---
id: DOC-TESTREPORT-E3-07-r1   # DOC-TESTREPORT-<ID>-r<N>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Tester
sources: kết quả chạy do Tester tự thực hiện (file log), DOC-TESTPLAN-NNN, DOC-HANDOFF-<ID>-r<N>
links: DOC-TESTPLAN-NNN, DOC-HANDOFF-E3-07-r1, E3-07, REQ-031, DEF-051
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: ghi kết luận PASS/FAIL độc lập và bằng chứng, để PM quyết định merge.
Người viết: Tester (chỉ Tester được kết luận PASS). Người duyệt: PM (nhận để merge). Tham vấn (C): Engineer (đọc DEF), BA (phủ REQ).
Lưu tại: docs/05-quality/reports/AAAA-MM-DD-test-report-<chủ đề>-r<N>.md (ví dụ 2026-12-11-test-report-login-r2.md).
Tạo khi: sau mỗi vòng bàn giao (r1, r2...). Cập nhật khi: không sửa báo cáo cũ; vòng mới là file mới.
Cổng: ④ Tester -> PM/Engineer (E.1): PASS = mọi ca xanh, 0 blocker/major, báo cáo đã lưu; FAIL = có báo cáo lỗi tái hiện được. Cổng phát hành (ch.7.6) dùng thêm ma trận môi trường và NFR.
Chuẩn: ISO/IEC/IEEE 29119-3 (test status/completion report).
Đầu vào: báo cáo bàn giao, kế hoạch test, ca test. Độ dài: 1-2 trang.
Anti-pattern: (1) chép số liệu của Engineer thay vì tự chạy lại; (2) PASS khi còn blocker/major mở; (3) kết luận không kèm lệnh, commit và môi trường; (4) giấu ca không chạy.
Hình (bắt buộc): biểu đồ kết quả đạt/lỗi theo nhóm và biểu đồ lỗi theo mức độ. Là file trong repo (SVG/PNG), sinh từ số liệu ở mục 2-3, render và kiểm trước khi commit.
-->

# Báo cáo kiểm thử — <ID> r<N>
- Bản kiểm (commit): <hash đầy đủ>   Ngày: AAAA-MM-DD   Môi trường: <OS, runtime, cấu hình>   Kế hoạch: DOC-TESTPLAN-NNN
- Bản build: khóa <key> lấy bằng `tools/build-once.sh get`; khớp báo cáo bàn giao: <có / không>

## 1. Kết luận: PASS / FAIL (một câu lý do)
<!-- [Required] PASS chỉ khi tiêu chí ra của kế hoạch test được thỏa: 0 blocker/major mở, mọi ca xanh. Một câu lý do kèm số liệu. -->
Kết luận: <PASS | FAIL>. Lý do: <ví dụ: 118/120 ca đạt, DEF-051 (major) còn mở>.

## 2. Số liệu: chạy / đạt / lỗi / bỏ qua theo nhóm
<!-- [Required] Số do Tester tự chạy, kèm lệnh và file log; không chép từ báo cáo bàn giao. -->
| Nhóm | Chạy | Đạt | Lỗi | Bỏ qua | Lệnh / file log |
|------|------|-----|-----|--------|------------------|
| Golden | 100 | 100 | 0 | 0 | `<lệnh>` / reports/logs/golden-r1.txt |

## 3. Lỗi mới, lỗi đã đóng, lỗi còn mở (theo mức độ)
<!-- [Required] Mỗi DEF- một dòng, link tới báo cáo lỗi (A17). Mức: blocker / major / minor / trivial. -->
| DEF | Mức | Trạng thái (mới / đã đóng / còn mở) | Ca liên quan |
|-----|-----|--------------------------------------|---------------|
| DEF-051 | major | mới | TC-120 |

## 4. Kiểm ngoài bộ: ca thêm, fuzz, hiệu năng, ma trận
<!-- [Required] Ghi "Không" nếu không có; nếu có nêu lệnh, thời lượng, kết quả. -->
- Fuzz: <thời lượng, kết quả>   Hiệu năng: <NFR-n, số đo>   Ma trận: <môi trường>

## 5. Sai khác so với kế hoạch (ca không chạy, lý do)
<!-- [Required] Ghi "Không có" nếu không. Mỗi ca không chạy nêu TC- và lý do. -->
| TC / hạng mục | Lý do không chạy | Tác động |
|---------------|-------------------|----------|

## 6. Truy vết: REQ/RULE đã phủ, chưa phủ
<!-- [Required] Mỗi REQ/RULE trong kế hoạch một dòng; "chưa phủ" phải có lý do. -->
| REQ/RULE | Ca đã chạy | Kết quả | Phủ? |
|----------|------------|---------|------|
| REQ-031 | TC-101..105 | đạt | Có |

## 7. Rủi ro còn lại và khuyến nghị
<!-- [Required] Mỗi rủi ro: ID R-n, khuyến nghị cho PM; quyết định nghiệp vụ -> CD-. -->
- <rủi ro> -> khuyến nghị: <...>

## Hình / sơ đồ
<!-- [Required] Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 16.1. Kết quả đạt/lỗi theo nhóm](img/report-results.svg)
- Nguồn: docs/<nhóm>/img/report-results.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>
![Hình 16.2. Lỗi theo mức độ](img/report-defects.svg)
- Nguồn: docs/<nhóm>/img/report-defects.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Số liệu ở mục 2 do Tester tự chạy, có lệnh và file log.
- [ ] Kết luận khớp tiêu chí ra của kế hoạch: PASS chỉ khi 0 blocker/major mở.
- [ ] Commit, ngày và môi trường được ghi đầy đủ.
- [ ] Kiểm trên bản build của Engineer, khóa khớp báo cáo bàn giao; không tự build lại.
- [ ] Mỗi DEF- ở mục 3 có file báo cáo lỗi.
- [ ] Ca không chạy và REQ/RULE chưa phủ đều có lý do.
- [ ] Không còn "TBD"; điểm chưa chắc là Q-.
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
