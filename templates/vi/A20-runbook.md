---
id: RB-NNN                # ví dụ RB-007
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: SRE
sources: <cảnh báo, SLO, SAD mục 8, sự cố PM-AAAA-MM-DD, lần diễn tập>
links: <SLO, PM-, MIG-, ADR-, ID cảnh báo>
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: cho người trực làm đúng một thao tác vận hành hoặc xử lý một cảnh báo, kể cả lúc 3 giờ sáng, không cần đoán.
Người viết: SRE (agent soạn). Người duyệt: SRE (người, chủ runbook). Tham vấn (C): Engineer, TA, Data/DBA.
Lưu tại: docs/10-operations/runbooks/RB-NNN-<tên-thao-tác>.md.
Tạo khi: có cảnh báo mới (mỗi cảnh báo trỏ tới một runbook, ch.15.3) hoặc một quy trình lặp lại (khởi động lại, mở rộng, khôi phục, xoay khóa) (ch.15.5).
Cập nhật khi: sau mỗi sự cố dùng nó, đổi hạ tầng/lệnh, hoặc lần diễn tập phát hiện sai; ghi "Lần thử gần nhất".
Cổng: "Production" (E.1) và Checklist ch.15: không phát hành cảnh báo mới thiếu runbook; runbook approved và đã thử.
Chuẩn: thực hành SRE (Google SRE Book/Workbook, ch. on-call và playbook).
Đầu vào: cảnh báo hoặc thao tác cần viết, SAD mục 7-8, SLO, postmortem liên quan.
Hình (bắt buộc): lưu đồ quyết định của các bước xử lý (mục 3), gồm điểm leo thang.
Độ dài: 45-90 dòng.
Lỗi thường gặp: (1) lệnh bịa hoặc chưa chạy thử; (2) bước thiếu kết quả mong đợi nên không biết đã đúng chưa; (3) không có cách quay lại; (4) thao tác production giao agent tự chạy trong sự cố (phải do người quyết và chạy hoặc duyệt từng lệnh).
-->

# RB-NNN — <thao tác hoặc cảnh báo>   Chủ: <tên người>   Lần thử gần nhất: AAAA-MM-DD

## 1. Khi nào dùng
<!-- [Bắt buộc] Tên cảnh báo/ID, dấu hiệu người dùng thấy, SLO bị ảnh hưởng, mức sự cố thường gặp (SEV1/2/3). -->
- Cảnh báo: <tên, ID>. Dấu hiệu: <triệu chứng>. SLO liên quan: <SLI>. Mức thường gặp: SEV2.
- Không dùng khi: <trường hợp cần runbook khác, RB-NNN>.

## 2. Kiểm tra trước
<!-- [Bắt buộc] Lệnh chép được kèm kết quả mong đợi; xác nhận đúng tình huống và đủ quyền. -->
| # | Lệnh | Kết quả mong đợi | Nếu khác |
|---|---|---|---|
| 1 | `<lệnh>` | Ví dụ: `status: unhealthy` | Dừng, chuyển mục 5 |

## 3. Các bước xử lý
<!-- [Bắt buộc] Đánh số; mỗi bước một lệnh chép được, kết quả mong đợi và thời gian chờ tối đa. Ưu tiên giảm thiểu (rollback, tắt flag, chuyển lưu lượng) trước tìm nguyên nhân. Thao tác ghi lên production ghi rõ "cần người phê duyệt". -->
| # | Việc | Lệnh | Kết quả mong đợi | Chờ tối đa |
|---|---|---|---|---|
| 1 | Ví dụ: tắt feature flag `password_reset_v2` | `<lệnh>` | Tỉ lệ lỗi giảm dưới 1% | 5 phút |

## 4. Cách quay lại
<!-- [Bắt buộc] Đưa hệ thống về trạng thái trước bước 3; lệnh và kết quả mong đợi. -->
| # | Lệnh | Kết quả mong đợi |
|---|---|---|
| 1 | `<lệnh>` | <trạng thái ban đầu> |

## 5. Khi nào leo thang, gọi ai
<!-- [Bắt buộc] Điều kiện cụ thể (số phút, mức SEV), liên hệ theo vai và kênh; không ghi số điện thoại cá nhân vào repo. -->
| Điều kiện | Gọi vai | Kênh |
|---|---|---|
| Sau 15 phút chưa hết triệu chứng | Chỉ huy sự cố | <kênh trực> |
| Nghi mất dữ liệu | Data/DBA, nâng SEV1 | <kênh> |

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: lưu đồ quyết định, mỗi nút trùng số bước trong mục 3; các nhánh "kết quả khác mong đợi" dẫn tới quay lại (mục 4) hoặc leo thang (mục 5). Nguồn là file trong repo, đã render và kiểm trước khi commit. -->
![Hình 3.1. Lưu đồ xử lý RB-NNN](img/rb-NNN-flow.svg)
- File nguồn: `docs/10-operations/runbooks/img/rb-NNN-flow.mmd`. Alt text: <các nhánh quyết định chính và điểm leo thang>.

## Điều kiện hoàn thành
- [ ] Có tên người chủ và ngày "Lần thử gần nhất" trong 90 ngày.
- [ ] Mục 1 nêu cảnh báo/ID và SLO liên quan.
- [ ] Mọi lệnh chép được, mỗi lệnh có kết quả mong đợi.
- [ ] Có cách quay lại đã thử.
- [ ] Điều kiện leo thang là số cụ thể, không dùng từ "nếu cần".
- [ ] Bước ghi lên production ghi rõ người phê duyệt.
- [ ] Không chứa bí mật, mật khẩu hay dữ liệu khách hàng.
- [ ] Không còn "TBD"; việc mở là Q- ID.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
