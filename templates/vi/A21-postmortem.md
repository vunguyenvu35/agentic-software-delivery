---
id: PM-AAAA-MM-DD         # ngày bắt đầu sự cố, ví dụ PM-2026-12-15
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: SRE
sources: <log, dashboard, cảnh báo, kênh sự cố, các commit/deploy liên quan, lời kể của người trực>
links: <RB-, SLO, DEF-, ADR-, ID task hành động E1-NN>
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: biến một sự cố thành bài học có ghi chép và hành động có hạn, không đổ lỗi cá nhân.
Người viết: SRE (agent dựng dòng thời gian và nháp; chỉ huy sự cố xác nhận). Người duyệt: PM. Tham vấn (C): Engineer, TA, người trực, Tester.
Lưu tại: docs/10-operations/postmortems/PM-AAAA-MM-DD-<tóm-tắt-ngắn>.md.
Tạo khi: mọi sự cố SEV1 và SEV2; SEV3 khi có bài học đáng ghi (ch.15.4). Hoàn thành trong 5 ngày làm việc kể từ khi khắc phục.
Cập nhật khi: hành động khắc phục đổi trạng thái hoặc phát hiện thêm nguyên nhân.
Cổng: bước 6 của quy trình sự cố (ch.15.4); status approved và mọi hành động đã vào backlog có người giữ và hạn.
Chuẩn: thực hành SRE (postmortem không đổ lỗi, Google SRE Book).
Đầu vào: log và dashboard của khoảng sự cố, dòng thời gian kênh sự cố, runbook đã dùng, SLO.
Hình (bắt buộc): sơ đồ dòng thời gian sự cố và đồ thị ảnh hưởng (tỉ lệ lỗi/SLI, ngân sách lỗi đã dùng).
Độ dài: 50-100 dòng.
Lỗi thường gặp: (1) nêu tên người là nguyên nhân ("X quên...") thay vì cơ chế thiếu; (2) dừng ở "lỗi con người" hay "lỗi cấu hình" mà không hỏi vì sao hệ thống cho phép; (3) bịa mốc thời gian không có trong log; (4) hành động mơ hồ ("cải thiện giám sát") không ID, người giữ, hạn.
-->

# PM-AAAA-MM-DD — <tóm tắt sự cố>

- Mức độ: SEV1 / SEV2 / SEV3   Bắt đầu: <giờ>   Phát hiện: <giờ>   Khắc phục: <giờ>   Chỉ huy sự cố: <tên người>
- Ảnh hưởng: người dùng <số>, thuê bao <số>, dữ liệu <mất/không>, SLO <tên> đã dùng <x>% ngân sách lỗi
- Thời gian phát hiện (TTD): <phút>   Thời gian khắc phục (TTR): <phút>

## 1. Tóm tắt
<!-- [Bắt buộc] Đúng 3 câu: điều gì xảy ra, ảnh hưởng ra sao, đã khắc phục bằng cách nào. -->

## 2. Dòng thời gian
<!-- [Bắt buộc] Giờ theo một múi giờ ghi rõ; mỗi mốc có nguồn (log, kênh, cảnh báo). Chỉ ghi điều có bằng chứng. -->
| Giờ (UTC+7) | Sự kiện | Nguồn |
|---|---|---|
| 14:02 | Ví dụ: triển khai v1.8 lên production | log pipeline |
| 14:09 | Cảnh báo tỉ lệ lỗi > 5% | cảnh báo ALR-NNN |

## 3. Phát hiện bằng cách nào; có thể phát hiện sớm hơn không
<!-- [Bắt buộc] Cảnh báo hay khách báo; nếu chậm thì thiếu cảnh báo/SLI nào. -->

## 4. Nguyên nhân gốc và yếu tố góp phần
<!-- [Bắt buộc] Hỏi "vì sao" ít nhất 3 lớp, mô tả cơ chế và hệ thống, không nêu lỗi cá nhân. Chưa chứng minh được thì đánh dấu "giả thuyết" kèm Q-ID. -->
- Nguyên nhân gốc: <cơ chế>.
- Yếu tố góp phần: <thiếu test, thiếu cảnh báo, rollback chậm...>.

## 5. Điều chạy tốt, điều chưa tốt
<!-- [Bắt buộc] Mỗi nhóm ít nhất 2 ý; ghi cả những chỗ may mắn. -->
| Chạy tốt | Chưa tốt |
|---|---|
| Ví dụ: rollback bằng flag trong 4 phút | Runbook RB-NNN thiếu bước kiểm kết quả |

## 6. Hành động khắc phục
<!-- [Bắt buộc] Mỗi hành động là một task trong backlog; loại: Phát hiện / Giảm thiểu / Phòng ngừa. -->
| ID task | Hành động | Loại | Người giữ | Hạn | Trạng thái |
|---|---|---|---|---|---|
| E1-NN | Thêm cảnh báo tốc độ đốt ngân sách lỗi | Phát hiện | <tên> | AAAA-MM-DD | Mới |

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: dòng thời gian sự cố khớp bảng mục 2. Hình 2: đồ thị SLI hoặc tỉ lệ lỗi theo thời gian, đánh dấu phát hiện/khắc phục và phần ngân sách lỗi đã dùng. Chụp từ dashboard, không chứa dữ liệu khách hàng. Nguồn là file trong repo, đã render và kiểm trước khi commit. -->
![Hình 2.1. Dòng thời gian sự cố](img/pm-AAAA-MM-DD-timeline.svg)

![Hình 2.2. Ảnh hưởng lên SLO và ngân sách lỗi](img/pm-AAAA-MM-DD-impact.svg)
- File nguồn: `docs/10-operations/postmortems/img/pm-AAAA-MM-DD-timeline.mmd` và `-impact.csv` hoặc ảnh xuất dashboard. Alt text: <mốc chính, đỉnh lỗi, ngân sách đã dùng>.

## Điều kiện hoàn thành
- [ ] Mức độ, giờ bắt đầu/phát hiện/khắc phục, chỉ huy sự cố và ảnh hưởng được điền.
- [ ] Mỗi mốc dòng thời gian có nguồn.
- [ ] Nguyên nhân gốc mô tả cơ chế, không nêu tên người là nguyên nhân.
- [ ] Giả thuyết chưa chứng minh có Q-ID.
- [ ] Mỗi hành động có ID task trong backlog, người giữ và hạn.
- [ ] Có ít nhất một hành động về phát hiện hoặc phòng ngừa.
- [ ] Ngân sách lỗi đã dùng được cập nhật vào SLO.
- [ ] Hoàn thành trong 5 ngày làm việc; không còn "TBD".
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
