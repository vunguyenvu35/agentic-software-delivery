---
id: status-report-AAAA-MM-DD
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <backlog, báo cáo kiểm thử, CI, sổ rủi ro, nhật ký thay đổi lịch>
links: <milestone, CD- chờ quyết, R- thay đổi, E- đã xong>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: cho stakeholder biết trong 2 phút: tình trạng, điều cần họ quyết, và rủi ro, mà không phải mở từng file.
Người viết (R/A): PM. Người nhận (I): stakeholder. Tham vấn (C): Tester (mục 6), Engineer (mục 2).
Lưu tại: docs/06-governance/reports/AAAA-MM-DD-status-report-<kỳ>.md (ví dụ 2026-12-11-status-report-tuan-50.md).
Tạo khi: hết mỗi tuần hoặc milestone, và sau mỗi luồng hoàn tất. Cập nhật khi: không sửa sau khi gửi; sai thì phát hành bản mới.
Cổng: cổng ⑥ (E.1) "PM → Stakeholder": đã làm gì, kết quả test, việc mở, quyết định cần họ; bước 6 của bảy bước.
Chuẩn: báo cáo tình trạng dự án (PMBOK).
Đầu vào: backlog.md, risk-register.md, báo cáo kiểm thử gần nhất, kế hoạch tổng và nhật ký thay đổi lịch, CI.
Độ dài: một trang, 30-60 dòng.
Hình bắt buộc: bảng tình trạng (status board) kèm timeline milestone: kế hoạch so với dự báo, đánh dấu Xanh/Vàng/Đỏ. Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) tình trạng Xanh dù có milestone lệch hoặc CD quá hạn; (2) liệt kê hoạt động ("họp, viết tài liệu") thay vì kết quả; (3) số liệu chất lượng không có nguồn hoặc lấy từ trí nhớ; (4) giấu việc cần stakeholder quyết ở cuối.
-->
# Báo cáo tiến độ — <tuần/milestone>   Tình trạng chung: Xanh / Vàng / Đỏ
<!-- [Bắt buộc] Một màu. Xanh: đúng kế hoạch. Vàng: lệch nhưng còn trong đệm, hoặc có CD đến hạn trong kỳ tới. Đỏ: milestone sẽ lệch quá đệm, hoặc có lỗi blocker/major mở, hoặc CD quá hạn đang chặn. Ghi lý do chọn màu một câu. -->
Ví dụ: Vàng, vì CD-08 quá hạn 3 ngày và chặn E3-09.

## 1. Đã xong (task, PR)
<!-- [Bắt buộc] Bảng; chỉ việc đã qua cổng ④ và ⑤. -->
| ID | Kết quả | PR/commit | Báo cáo kiểm thử |
|---|---|---|---|
| E3-07 | Đặt lại mật khẩu qua email | #42 | test-report r2 PASS |

## 2. Đang làm (luồng, bước hiện tại)
<!-- [Bắt buộc] Lấy từ bảng luồng đang chạy trong backlog. -->
| ID | Bước hiện tại | Vòng | Bị chặn bởi |
|---|---|---|---|
| E3-09 | 1. Phân tích | – | CD-08 |

## 3. Cần stakeholder quyết (CD-, hạn)
<!-- [Bắt buộc] Đặt đầu đọc được; ghi "không có" nếu trống. -->
| CD | Câu hỏi | Hạn | Việc bị chặn |
|---|---|---|---|
| CD-08 | Định dạng CSV cần cột nào? | 2026-12-20 | E3-09 |

## 4. Rủi ro mới hoặc thay đổi
<!-- [Bắt buộc] Chỉ rủi ro mới hoặc đổi mức trong kỳ; trỏ R-ID trong risk-register. -->
- R4 (mới): <rủi ro>; Mức Cao; biện pháp: <...>; người giữ: <vai>

## 5. Tiến độ so với kế hoạch (milestone, lệch bao nhiêu)
<!-- [Bắt buộc] Mỗi milestone một dòng; lệch ghi số ngày và lý do; nếu đổi lịch thì trỏ dòng trong nhật ký thay đổi lịch. -->
| Milestone | Kế hoạch | Dự báo | Lệch (ngày) | Lý do |
|---|---|---|---|---|
| M2 | 2027-01-15 | 2027-01-19 | +4 | CD-08 chậm |

## 6. Chất lượng (test, lỗi mở theo mức độ, sự cố)
<!-- [Bắt buộc] Số lấy từ báo cáo kiểm thử và CI, kèm tên báo cáo. -->
- Test: <đạt>/<tổng> xanh (nguồn: <báo cáo>). Lỗi mở: blocker <n>, major <n>, minor <n>, trivial <n>. Sự cố: <DEF-/postmortem hoặc "không có">.

## 7. Việc kỳ tới
<!-- [Bắt buộc] 3-7 việc, mỗi việc có ID backlog. -->
- E3-09: tiếp tục sau khi có CD-08.

## Hình / sơ đồ
<!-- [Bắt buộc] Bảng tình trạng (status board) kèm timeline milestone: kế hoạch so với dự báo, đánh dấu Xanh/Vàng/Đỏ. Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản.  -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/status-timeline.svg)
- Nguồn: `docs/<nhóm>/img/status-timeline.svg` (hoặc `status-timeline.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Tình trạng chung là một màu, có lý do một câu khớp quy tắc màu.
- [ ] Mục 3 liệt kê mọi CD đang chờ, kèm hạn; không có CD quá hạn mà báo Xanh.
- [ ] Mục 1 chỉ gồm việc đã qua cổng ④ và ⑤, mỗi việc có tham chiếu báo cáo kiểm thử.
- [ ] Mục 5 ghi số ngày lệch cho từng milestone; lệch đổi lịch có dòng trong nhật ký thay đổi lịch.
- [ ] Số liệu mục 6 có nguồn là báo cáo hoặc CI.
- [ ] Mọi ID (E-, CD-, R-, DEF-) tồn tại trong tài liệu nguồn.
- [ ] Không còn "TBD"; điều chưa rõ là Q- hoặc CD-.
- [ ] Độ dài một trang.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
