---
id: DOC-RELEASE-<version>   # ví dụ DOC-RELEASE-1.2.0
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <milestone trong kế hoạch tổng, báo cáo test, kế hoạch migration MIG-, SLO, quyết định CD- của stakeholder>
links: <DOC-MASTER-PLAN, báo cáo test, MIG-, RB-, ghi chú phát hành, ADR-, R1..>
version: 0.1
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: để người duyệt quyết định go hay no-go cho một bản phát hành, và để ai cũng thực hiện được triển khai và rollback mà không phải ứng biến.
Người viết: PM. Người duyệt: stakeholder có quyền quyết định (người phê duyệt production). Người góp ý (C): Tester, Engineer, SRE, Data/DBA nếu có migration.
Lưu tại: docs/06-governance/release-plan.md (mỗi lần một bản) hoặc docs/06-governance/release-plan-<version>.md khi các bản chồng nhau.
Tạo khi: milestone sắp xong và có kế hoạch phát hành lên production. Cập nhật khi: phạm vi, kết quả checklist, lịch triển khai hoặc người phụ trách đổi; chốt file sau phát hành và ghi kết quả.
Cổng: "Production" trong E.1 (người phê duyệt, canary, rollback tự động theo SLO) và cổng 5 (PM vào main); cần status approved trước khi triển khai. Cổng Migration áp dụng nếu mục 1 có MIG-.
Hình (bắt buộc): luồng triển khai (các giai đoạn, phần trăm, cửa sổ quan sát, điểm go/no-go) kèm đường rollback. Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: SemVer 2.0.0 cho số phiên bản; PMBOK (quản lý phát hành); chương 19.
Đầu vào: kế hoạch tổng, báo cáo test mới nhất, bản nháp ghi chú phát hành, kế hoạch migration và runbook, tài liệu SLO. Độ dài: 60-90 dòng.
Lỗi hay gặp: (1) Tick checklist mà không có liên kết bằng chứng. (2) Rollback ghi "hoàn lại nếu cần" không có điều kiện kích hoạt, lệnh hay giới hạn thời gian. (3) Có migration mà không diễn tập rollback. (4) Người phụ trách ghi "đội" thay vì vai hoặc người cụ thể.
-->

# Kế hoạch phát hành — <sản phẩm> <phiên bản>   version: 0.1

## 1. Phạm vi
<!-- [Bắt buộc] Cái gì được phát hành và cái gì không; mỗi mục trỏ tới ID. Ghi số SemVer và cờ. -->
| Mục | ID (REQ-/CR-/DEF-) | Cờ | Migration (MIG-) | Thay đổi phá vỡ? |
|---|---|---|---|---|
| Đặt lại mật khẩu qua email | REQ-032 | reset_email_v2 | MIG-009 | không |

Không nằm trong bản này: <mục và lý do>. Cửa sổ phát hành dự kiến: <ngày, giờ, múi giờ>.

## 2. Checklist go/no-go
<!-- [Bắt buộc] Mỗi dòng có bằng chứng (liên kết hoặc file) và kết quả; dòng không có bằng chứng coi như chưa làm. Bất kỳ "no-go" nào chặn phát hành trừ khi người duyệt miễn bằng văn bản. -->
| # | Điều kiện | Bằng chứng | Kết quả (go/no-go) | Người kiểm |
|---|---|---|---|---|
| 1 | Báo cáo test PASS, 0 blocker/major | docs/05-quality/reports/<file> | go | Tester |
| 2 | CI xanh trên main; toàn bộ test xanh | <liên kết lần chạy CI> | go | PM |
| 3 | Migration đã diễn tập trên staging kèm rollback | MIG-009 | go | Data/DBA |
| 4 | Kiểm tra bảo mật sạch; có mô hình đe dọa nếu nhạy cảm | TM-004 | go | Security |
| 5 | Có bản nháp ghi chú phát hành; thay đổi phá vỡ có hướng dẫn chuyển đổi | <liên kết> | go | PM |
| 6 | Runbook, cảnh báo và dashboard SLO sẵn sàng | RB-003 | go | SRE |
| 7 | Rollback đã thử trên staging | mục 4 | go | SRE |
| 8 | Đã ghi nhận phê duyệt của người | <tên, ngày> | go | Stakeholder |

## 3. Triển khai
<!-- [Bắt buộc] Các giai đoạn kèm phần trăm, cửa sổ quan sát và chỉ số làm dừng tiến trình. Agent không có quyền ghi trực tiếp production; người chạy hoặc duyệt từng bước production. -->
| Giai đoạn | Đối tượng / phần trăm | Bắt đầu | Cửa sổ quan sát | Tiếp tục nếu (SLO/chỉ số) | Người thực hiện |
|---|---|---|---|---|---|
| 1 Staging | nội bộ | AAAA-MM-DD | 1 ngày | smoke + hồi quy đạt | CI |
| 2 Canary | 5% | AAAA-MM-DD hh:mm | 60 phút | tỷ lệ lỗi < 1%, p95 < 500 ms | <người> |
| 3 Từng phần | 25%, 100% | AAAA-MM-DD | 24 giờ mỗi bước | cùng ngưỡng | <người> |

## 4. Rollback
<!-- [Bắt buộc] Điều kiện kích hoạt, các bước, giới hạn thời gian, xử lý dữ liệu. Bước đầu tiên là tắt feature flag nếu có. -->
| Mục | Nội dung |
|---|---|
| Điều kiện kích hoạt | Bất kỳ ngưỡng nào ở mục 3 bị vượt quá 5 phút, hoặc có báo cáo lỗi blocker (DEF-) |
| Người quyết định | <vai/người>; rollback tự động theo SLO nếu đã cấu hình |
| Các bước | 1. Tắt cờ. 2. Triển khai lại bản trước <tag>. 3. Chạy rollback MIG-009 nếu schema đã đổi. 4. Xác nhận bằng smoke test |
| Giới hạn thời gian | Hoàn tất trong <số phút> |
| Dữ liệu | <dữ liệu ghi trong lúc phát hành được xử lý thế nào> |

## 5. Truyền thông
<!-- [Bắt buộc] Ai được báo gì, khi nào, qua kênh nào. -->
| Khi nào | Đối tượng | Nội dung | Kênh | Người gửi |
|---|---|---|---|---|
| Trước 24 giờ | Người dùng, hỗ trợ | Phát hành theo kế hoạch, ảnh hưởng dự kiến | <kênh> | PM |
| Khi rollback | Stakeholder, hỗ trợ | Chuyện gì đã xảy ra, tình trạng, giờ cập nhật tiếp | <kênh> | PM |

## 6. Người phụ trách và liên hệ
<!-- [Bắt buộc] Mỗi nhiệm vụ một vai hoặc người cụ thể, gồm cả ai trực trong cửa sổ phát hành. -->
| Nhiệm vụ | Vai/người | Liên hệ |
|---|---|---|
| Quản lý phát hành (go/no-go) | PM | <liên hệ> |
| Triển khai | Engineer hoặc SRE | <liên hệ> |
| Trực trong cửa sổ | SRE | <liên hệ> |
| Phê duyệt cuối | Stakeholder | <liên hệ> |

## 7. Kết quả
<!-- [Tùy chọn] Điền sau phát hành: thời gian thực tế, sự cố, việc backlog phát sinh. -->

## Hình / sơ đồ
<!-- [Bắt buộc] Luồng triển khai với điểm go/no-go và đường rollback. File nguồn trong repo (SVG hoặc Mermaid), đã render, có chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. Các giai đoạn triển khai, điểm go/no-go và đường rollback](img/release-rollout.svg)
- File nguồn: img/release-rollout.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Phạm vi liệt kê mọi mục được phát hành kèm ID và nêu rõ mục bị loại.
- [ ] Mỗi dòng go/no-go có liên kết bằng chứng và kết quả; không dòng nào để trống.
- [ ] Các giai đoạn triển khai có phần trăm, cửa sổ quan sát và ngưỡng tiếp tục bằng số.
- [ ] Rollback có điều kiện kích hoạt, các bước, giới hạn thời gian, xử lý dữ liệu và đã được diễn tập.
- [ ] Truyền thông bao gồm cả phát hành bình thường và trường hợp rollback.
- [ ] Mỗi nhiệm vụ có vai hoặc người cụ thể, và có người trực trong cửa sổ phát hành.
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4.
- [ ] Đã ghi nhận phê duyệt của người (status approved); không còn "TBD", việc chưa rõ là ID Q-.
