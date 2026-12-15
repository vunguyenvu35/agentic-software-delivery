---
id: retro-<milestone>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <báo cáo kiểm thử, báo cáo bàn giao, biên bản review, backlog, báo cáo chi phí, nhật ký thay đổi lịch>
links: <milestone, E- đã xong, DEF-, R-, ADR- hoặc mục process.md bị đề xuất đổi>
---
<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: biến số liệu và sự cố của một milestone/sprint thành thay đổi quy trình có người giữ.
Người viết (R/A): PM. Tham vấn (C): mọi vai tham gia (Engineer, Tester, BA, TA, Reviewer). Người duyệt thay đổi quy trình: stakeholder, nếu đổi cổng, vai hoặc phạm vi.
Lưu tại: docs/06-governance/retro-<milestone>.md (ví dụ retro-M1.md) hoặc docs/06-governance/retro/AAAA-MM-DD-retro-<milestone>.md; ghi lựa chọn vào process.md.
Tạo khi: kết thúc mỗi milestone hoặc sprint, và sau sự cố lớn. Cập nhật khi: stakeholder quyết các đề xuất ở mục 4.
Cổng: không có cổng riêng; đề xuất đổi quy trình đi qua duyệt của stakeholder rồi vào process.md.
Chuẩn: không có (retrospective theo thực hành Agile; số liệu theo mục 4.11 của sách).
Đầu vào: báo cáo kiểm thử và bàn giao của kỳ, backlog (cột Token), nhật ký thay đổi lịch, retro trước.
Độ dài: 30-60 dòng.
Hình bắt buộc: biểu đồ xu hướng các số liệu mục 1 qua các kỳ (đường hoặc cột). Tùy chọn nếu đây là retro đầu tiên (chưa có kỳ trước). Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid kèm bản render), kiểm tra trước khi commit; không dán ảnh từ chat.
Lỗi thường gặp: (1) số liệu ước chừng, không có nguồn; (2) "điều vướng" nêu cảm tưởng mà không có sự kiện; (3) đề xuất không có người giữ hay hạn; (4) agent tự áp dụng thay đổi quy trình mà chưa được duyệt.
-->
# Retro — <milestone/sprint>
<!-- [Bắt buộc] Ghi mốc thời gian của kỳ và các việc bao gồm (từ E-NN đến E-NN). -->

## 1. Số liệu: vòng FAIL trung bình, spec gap, lỗi lọt, lệch lịch
<!-- [Bắt buộc] Mỗi số có nguồn và so với kỳ trước; thiếu số thì ghi "chưa đo" và tạo việc đo. -->
| Chỉ số | Kỳ này | Kỳ trước | Nguồn |
|---|---|---|---|
| Vòng FAIL trung bình mỗi việc | 1,4 | 2,0 | báo cáo kiểm thử r1..r3 |
| Số spec gap báo | 3 | 5 | báo cáo bàn giao |
| Lỗi lọt sau PASS | 0 | 1 | DEF-… |
| Lệch lịch (ngày) | +4 | 0 | nhật ký thay đổi lịch |
| Token trung bình mỗi việc theo mức | mức 0: 20k; mức 2: 180k | – | cột Token trong backlog |

## 2. Điều chạy tốt
<!-- [Bắt buộc] 2-5 mục, mỗi mục là một sự kiện có ID hoặc số liệu, không phải nhận xét chung. -->
- Test viết trước giúp phát hiện sớm 3 spec gap (E3-07).

## 3. Điều vướng
<!-- [Bắt buộc] 2-5 mục, mỗi mục nêu sự kiện, hậu quả và nguyên nhân gốc đã biết (hoặc "giả thuyết" kèm Q-NN). -->
- CD-08 trả lời chậm 6 ngày làm E3-09 chờ (nguyên nhân: không có người thay thế khi stakeholder vắng).

## 4. Thay đổi quy trình đề xuất (người giữ, cần stakeholder duyệt không)
<!-- [Bắt buộc] Mỗi đề xuất có hành động cụ thể, người giữ, hạn, và cờ duyệt. Đổi cổng, vai, phạm vi thì phải stakeholder duyệt. Được duyệt thì cập nhật process.md hoặc ghi ADR. -->
| # | Đề xuất | Căn cứ (mục 1-3) | Người giữ | Hạn | Cần stakeholder duyệt | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | Chỉ định người quyết định thay thế khi vắng | mục 3 | PM | AAAA-MM-DD | có | chờ |

## Hình / sơ đồ
<!-- [Bắt buộc] Biểu đồ xu hướng các số liệu mục 1 qua các kỳ (đường hoặc cột). Mỗi hình: file nguồn trong repo, chú thích, alt text, và được nhắc trong văn bản.  -->
![Hình N.x. <chú thích: hình cho thấy gì>](img/metrics-trend.svg)
- Nguồn: `docs/<nhóm>/img/metrics-trend.svg` (hoặc `metrics-trend.mmd` kèm bản render)
- Alt text: <mô tả hình bằng một câu cho người không nhìn được>

## Điều kiện hoàn thành
- [ ] Mọi số liệu ở mục 1 có nguồn và có cột kỳ trước (hoặc "chưa đo" kèm việc đo).
- [ ] Mục 2 và 3 mỗi mục dẫn một sự kiện hoặc ID cụ thể.
- [ ] Mỗi đề xuất ở mục 4 có người giữ, hạn, căn cứ.
- [ ] Đề xuất đổi cổng, vai hoặc phạm vi có cờ "cần stakeholder duyệt = có".
- [ ] Không có đề xuất nào được áp dụng khi chưa được duyệt.
- [ ] Đề xuất đã duyệt đã vào process.md hoặc ADR, và việc thực hiện vào backlog.
- [ ] Không còn "TBD"; đã xóa khối TEMPLATE GUIDE.
- [ ] Hình tồn tại dưới dạng file (SVG hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, không dùng ảnh chụp màn hình chỉ chứa chữ thay cho sơ đồ.
