---
id: backlog
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <CR-, kế hoạch tổng, cuộc họp lập kế hoạch, báo cáo kiểm thử>
links: <master-plan, risk-register, CD- đang chặn>
version: 0.1
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: một nơi duy nhất cho mọi việc cần làm, để biết việc nào đang ở trạng thái nào và việc nào được phép bắt đầu.
Người viết (R/A): PM. Người duyệt: người ưu tiên theo mô hình vận hành (PO, trưởng nhóm, chủ dự án). Tham vấn (C): BA, TA, Tester.
Lưu tại: docs/04-planning/backlog.md (một file; chia theo epic). PM là người duy nhất sửa file này; ngoại lệ ghi trong process.md.
Tạo khi: bắt đầu dự án hoặc khi có kế hoạch tổng. Cập nhật khi: có CR mới, đổi trạng thái, xong task, đổi lịch, cuối mỗi luồng.
Cổng: PM đổi trạng thái theo vòng đời mục 3.2; agent chỉ bắt đầu việc ở "Được chọn"; cổng ⑤ (E.1) yêu cầu backlog được cập nhật trước khi merge.
Chuẩn: không có (mục 3.2, 8.5, 4.11 của sách).
Đầu vào: master-plan.md, change-request đã duyệt, srs.md, risk-register.md.
Độ dài: một dòng cho mỗi việc; cả file theo số việc.
Hình bắt buộc: bảng trạng thái (board): cột là các trạng thái vòng đời mục 3.2, thẻ là mục backlog, sinh từ bảng ở mục 2. Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) ô "Tiêu chí chấp nhận" ghi "chạy tốt"; (2) việc không có REQ, hoặc REQ không có việc (kiểm phủ trống); (3) agent tự đổi trạng thái thành "Được chọn"; (4) việc lớn hơn L không tách.
-->
# Backlog
<!-- [Bắt buộc] Bảng theo dõi luồng đang chạy ở đầu file (mục 10.4), rồi các epic. -->

## 1. Luồng đang chạy
| ID | Tính năng | Người yêu cầu | Bước hiện tại | Vòng | Bị chặn bởi | Nhánh |
|---|---|---|---|---|---|---|
| E3-07 | Đặt lại mật khẩu | PO | 4. Kiểm thử | r2 | – | `feat/E3-07-reset-password` |

## 2. Danh sách việc theo epic
<!-- [Bắt buộc] Mỗi epic một tiêu đề `### E<n> — <tên>`; mỗi việc một dòng. ID = E<epic>-<số>, không dùng lại. -->
| ID | Mô tả | Loại | Mức | REQ | Người yêu cầu | Vai | MS/Sprint | MoSCoW | Cỡ | Tiêu chí chấp nhận | Phụ thuộc | Trạng thái | Token | Phút duyệt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3-07 | Người dùng đặt lại mật khẩu qua email | tính năng | 2 | REQ-031…034 | PO | EN | S5 | Must | L | Ca TC-031..034 xanh; link hết hạn sau 30 phút | E3-06 | Chờ kiểm thử | 180k | 25 |

## 3. Định nghĩa cột
| Cột | Ý nghĩa | Giá trị cho phép |
|---|---|---|
| ID | Mã việc, ghi ở nhánh, báo cáo, CR | `E<epic>-<số>`, ví dụ E1-05 |
| Mô tả | Một câu nêu kết quả | ≤ 120 ký tự |
| Loại | Phân loại | tính năng / thay đổi / lỗi / nợ kỹ thuật |
| Mức | Mức quy trình (mục 4.8) | 0 / 1 / 2; mức 2 đi đủ đội thì ghi `2, đủ đội: <lý do>` |
| REQ | Yêu cầu liên quan | `REQ-NNN`; ghi "–" nếu là việc quản trị |
| Người yêu cầu / Vai | Ai yêu cầu; vai làm chính | vai trong RACI |
| MS/Sprint | Milestone hoặc sprint | M1, S5; theo mô hình vận hành |
| MoSCoW | Mức cam kết | Must / Should / Could / Won't (Won't kèm lý do) |
| Cỡ | Ước lượng | S ≤ 0,5 ngày / M ≤ 2 ngày / L ≤ 5 ngày; lớn hơn thì tách |
| Tiêu chí chấp nhận | Điều kiện xong, kiểm được | đo được; trỏ TC- hoặc lệnh |
| Phụ thuộc | Việc phải xong trước | ID việc, `CD-NNN`, `ADR-NNN`; task code phụ thuộc task test |
| Trạng thái | Vòng đời mục 3.2 | Mới / Đã phân loại / Sẵn sàng / Được chọn / Đang làm / Chờ kiểm thử / Xong; phụ: Bị chặn (kèm lý do), Hủy (kèm lý do), Đã tách (kèm ID việc con), Hoãn (kèm ngày đặt lại hạn mức tuần, mục 4.14) |
| Token | Số token đã dùng (mục 4.11) | số, lấy từ báo cáo chi phí công cụ; tùy chọn |
| Phút duyệt | Thời gian người đọc và duyệt phiếu, spec, ADR, diff của việc (mục 4.11) | số phút, người duyệt tự ghi; tùy chọn |

## 4. Kiểm phủ yêu cầu
<!-- [Bắt buộc] Mỗi REQ có ít nhất một việc; kiểm bằng script. -->
| REQ | Việc (ID) | Có |
|---|---|---|
| REQ-031 | E3-07 | có |

## 5. Việc của stakeholder
<!-- [Bắt buộc nếu có] Xếp theo ưu tiên; mỗi việc có hạn và lý do. -->
| CD | Câu hỏi | Hạn | Việc bị chặn | Vì sao |
|---|---|---|---|---|
| CD-08 | Định dạng CSV cần cột nào? | 2026-12-20 | E3-09 | BA không phân tích tiếp được |

## Hình / sơ đồ
<!-- [Bắt buộc] Bảng trạng thái (board): cột là các trạng thái vòng đời mục 3.2, thẻ là mục backlog, sinh từ bảng ở mục 2. Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản.  -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/backlog-board.svg)
- Nguồn: `docs/<nhóm>/img/backlog-board.svg` (hoặc `backlog-board.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Mỗi việc có ID duy nhất, Loại, Mức, Cỡ, Trạng thái hợp lệ.
- [ ] Mỗi việc có Tiêu chí chấp nhận đo được; không ghi "chạy tốt".
- [ ] Mỗi REQ có ít nhất một việc; bảng kiểm phủ khớp.
- [ ] Task code phụ thuộc task test tương ứng.
- [ ] Việc "Bị chặn" hoặc "Hủy" có lý do; việc Won't có lý do.
- [ ] Không có việc lớn hơn cỡ L chưa tách.
- [ ] Việc "Đang làm" đều đã từng ở "Được chọn" (có người chọn).
- [ ] Không còn "TBD"; câu hỏi mở là Q- hoặc CD-.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
