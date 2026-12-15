---
id: risk-register
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <kế hoạch tổng, retro, báo cáo kiểm thử, sự cố, ý kiến chuyên gia (ghi tên vai)>
links: <master-plan, backlog, ADR-, CD- liên quan>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: ghi các điều có thể làm hỏng kế hoạch, mỗi điều có người giữ và biện pháp, để xử lý trước khi thành vấn đề.
Người viết (R/A): PM. Người duyệt: chủ dự án. Tham vấn (C): TA, Security, SRE, Engineer, Tester.
Lưu tại: docs/04-planning/risk-register.md (một file; dòng không bị xóa, rủi ro đã đóng đổi trạng thái).
Tạo khi: lập kế hoạch tổng. Cập nhật khi: có rủi ro mới, rủi ro đổi mức, xảy ra sự cố, mỗi milestone hoặc mỗi báo cáo tiến độ.
Cổng: kế hoạch tổng mục 7 (sổ rủi ro); báo cáo tiến độ mục 4 lấy từ đây.
Chuẩn: quản lý rủi ro (PMBOK).
Đầu vào: master-plan.md, backlog.md, báo cáo kiểm thử và retro gần nhất.
Độ dài: một dòng cho mỗi rủi ro; thường 5-20 dòng.
Hình bắt buộc: bản đồ nhiệt rủi ro (risk heat map) 3x3: trục Xác suất x Tác động, mỗi ô liệt kê các R-ID. Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) rủi ro chung chung ("trễ lịch") không có nguyên nhân; (2) biện pháp là "theo dõi" mà không có hành động; (3) không có người giữ hoặc người giữ là "cả đội"; (4) agent chấm Xác suất/Tác động không có căn cứ.
-->
# Sổ rủi ro
<!-- [Bắt buộc] Một bảng; ID là R1, R2... không dùng lại. -->

| R | Rủi ro | Nguyên nhân | Xác suất | Tác động | Mức | Biện pháp | Dấu hiệu sớm | Người giữ | Trạng thái | Cập nhật |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Link đặt lại mật khẩu bị lạm dụng để dò tài khoản | Phản hồi khác nhau giữa email tồn tại và không tồn tại | Trung | Cao | Cao | Phản hồi giống nhau; giới hạn tần suất (ADR-012); threat model TM-005 | Số yêu cầu đặt lại từ một IP tăng đột biến | Security | Đang xử lý | AAAA-MM-DD |

## Định nghĩa cột
| Cột | Ý nghĩa | Giá trị cho phép |
|---|---|---|
| R | Mã rủi ro | `R<số>` |
| Rủi ro | Điều có thể xảy ra, một câu "nếu... thì..." | cụ thể, không chung chung |
| Nguyên nhân | Vì sao có thể xảy ra | một câu, có nguồn hoặc "giả thuyết" kèm Q-NN |
| Xác suất | Khả năng xảy ra | Thấp / Trung / Cao |
| Tác động | Hậu quả với phạm vi, lịch, chất lượng, pháp lý | Thấp / Trung / Cao |
| Mức | Suy ra từ Xác suất và Tác động | Cao nếu một ô Cao và ô kia từ Trung; Thấp nếu cả hai Thấp; còn lại Trung (quy ước tham khảo, ghi vào process.md nếu đổi) |
| Biện pháp | Việc làm để giảm hoặc chấp nhận | hành động cụ thể, trỏ E-NN, ADR-, CD- nếu có |
| Dấu hiệu sớm | Điều quan sát được trước khi rủi ro xảy ra | đo hoặc thấy được |
| Người giữ | Một vai chịu trách nhiệm | một vai trong RACI |
| Trạng thái | Tình trạng | Mở / Đang xử lý / Đã xảy ra / Đã đóng (kèm lý do) |
| Cập nhật | Ngày sửa dòng gần nhất | AAAA-MM-DD |

## Hình / sơ đồ
<!-- [Bắt buộc] Bản đồ nhiệt rủi ro (risk heat map) 3x3: trục Xác suất x Tác động, mỗi ô liệt kê các R-ID. Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản.  -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/risk-heatmap.svg)
- Nguồn: `docs/<nhóm>/img/risk-heatmap.svg` (hoặc `risk-heatmap.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Mỗi rủi ro có ID R duy nhất và viết dạng "nếu... thì...".
- [ ] Xác suất, Tác động đều là Thấp/Trung/Cao; Mức khớp quy ước.
- [ ] Mỗi rủi ro có đúng một Người giữ là một vai.
- [ ] Mỗi biện pháp là hành động cụ thể, không chỉ "theo dõi".
- [ ] Mỗi rủi ro Mức Cao có Dấu hiệu sớm và biện pháp gắn với một việc backlog hoặc ADR.
- [ ] Rủi ro đã đóng còn trong bảng, kèm lý do đóng.
- [ ] Ngày Cập nhật không cũ hơn milestone gần nhất.
- [ ] Không còn "TBD"; điều chưa xác nhận là "giả thuyết" kèm Q-NN.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
