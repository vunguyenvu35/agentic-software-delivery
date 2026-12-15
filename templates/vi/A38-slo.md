---
id: DOC-SLO               # hoặc DOC-SLO-<dịch-vụ> nếu mỗi dịch vụ một file
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: SRE
sources: <NFR-NNN, số đo hiện tại từ dashboard, quyết định của stakeholder CD-NNN, SAD mục 11>
links: <NFR-, CD-, RB-, PM-, ADR->
version: 0.1
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: chốt mục tiêu độ tin cậy đo được của dịch vụ và quy tắc hành xử khi hết ngân sách lỗi.
Người viết: SRE (đề xuất kèm chi phí để đạt). Người duyệt: stakeholder (SLO là quyết định kinh doanh, ch.15.2). Tham vấn (C): PM, TA, Engineer.
Lưu tại: docs/10-operations/slo.md (nhiều dịch vụ: slo.md có một mục mỗi dịch vụ).
Tạo khi: trước khi phát hành một dịch vụ cho người dùng thật. Cập nhật khi: đổi kiến trúc, đổi kỳ vọng khách hàng, sau mỗi kỳ rà soát hoặc khi ngân sách lỗi cạn nhiều lần; tăng version.
Cổng: "Production" (E.1) và Checklist ch.15: mỗi dịch vụ có SLO được stakeholder duyệt (status approved) trước phát hành.
Chuẩn: thực hành SRE (SLI/SLO/ngân sách lỗi, cảnh báo tốc độ đốt), RED/USE.
Đầu vào: NFR trong SRS, số đo thực tế 30 ngày (nếu có), SAD, hợp đồng/SLA với khách hàng.
Hình (bắt buộc): biểu đồ đốt ngân sách lỗi theo cửa sổ, hoặc sơ đồ ánh xạ cảnh báo tới SLI/SLO.
Độ dài: 50-90 dòng.
Lỗi thường gặp: (1) đặt mục tiêu 100% hoặc số "đẹp" không dựa số đo; (2) SLI đo nguyên nhân (CPU) thay vì điều người dùng thấy; (3) agent tự chốt SLO thay stakeholder; (4) cảnh báo không trỏ tới runbook.
-->

# SLO — <dịch vụ>   version: 0.1

## 1. Phạm vi và người dùng
<!-- [Bắt buộc] Dịch vụ, hành trình quan trọng của người dùng, ngoài phạm vi (bảo trì có báo trước, ...). -->
Ví dụ: API đặt lại mật khẩu; hành trình "yêu cầu link -> đặt mật khẩu".

## 2. SLI (số đo)
<!-- [Bắt buộc] Mỗi SLI: công thức tốt/tổng, nơi đo, theo RED cho dịch vụ. Đo ở phía người dùng thấy (load balancer, client) khi có thể. -->
| SLI | Công thức (sự kiện tốt / sự kiện hợp lệ) | Nguồn đo | Loại |
|---|---|---|---|
| Khả dụng | yêu cầu mã không phải 5xx / tổng yêu cầu | log LB | Lỗi |
| Độ trễ | yêu cầu hoàn thành dưới 300 ms / tổng yêu cầu | metric API | Thời gian |

## 3. Mục tiêu SLO và cửa sổ
<!-- [Bắt buộc] Mục tiêu phải dựa số đo hiện tại và NFR; ghi chi phí để đạt. Cửa sổ cuốn 28 hoặc 30 ngày. -->
| SLI | SLO | Cửa sổ | Số đo hiện tại | Nguồn | Chi phí/độ khó để đạt |
|---|---|---|---|---|---|
| Khả dụng | 99,9% | 30 ngày cuốn | <đo được> | dashboard | <ước tính> |

## 4. Ngân sách lỗi và chính sách
<!-- [Bắt buộc] Ngân sách = 100% - SLO. Nêu ngưỡng và hành động khi dùng hết. -->
- Ngân sách: 0,1% = khoảng 43 phút lỗi / 30 ngày.
| Ngân sách đã dùng | Hành động | Người quyết |
|---|---|---|
| < 50% | Phát hành bình thường | PM |
| 50-100% | Giảm phát hành rủi ro cao, ưu tiên sửa độ ổn định | PM |
| > 100% | Đóng băng tính năng mới, chỉ phát hành sửa lỗi độ tin cậy cho đến khi hồi phục | Stakeholder |

## 5. Cảnh báo ánh xạ tới SLO
<!-- [Bắt buộc] Cảnh báo theo triệu chứng người dùng và tốc độ đốt ngân sách; mỗi cảnh báo có runbook (RB-). -->
| Cảnh báo | Điều kiện | Mức | Runbook | Kênh |
|---|---|---|---|---|
| Đốt nhanh | đốt 14x trong 1 giờ và 5 phút | Gọi người trực | RB-NNN | <kênh> |
| Đốt chậm | đốt 1x trong 3 ngày | Tạo ticket | RB-NNN | <kênh> |

## 6. Chủ sở hữu và rà soát
| Mục | Giá trị |
|---|---|
| Chủ SLO (người) | <tên> |
| Người duyệt (stakeholder) | <tên>, CD-NNN, ngày |
| Chu kỳ rà soát | mỗi quý hoặc sau sự cố SEV1 |
| Ngoại lệ đã chấp nhận | <bảo trì, đối tác ngoài> |

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: biểu đồ ngân sách lỗi còn lại theo thời gian (hoặc tốc độ đốt) với ngưỡng chính sách mục 4. Hình 2 (nếu chưa có dữ liệu): sơ đồ cảnh báo -> SLI -> SLO -> runbook. Nguồn là file trong repo, đã render và kiểm trước khi commit. -->
![Hình 4.1. Ngân sách lỗi còn lại theo cửa sổ 30 ngày](img/slo-burn.svg)
- File nguồn: `docs/10-operations/img/slo-burn.mmd` (hoặc `.csv`/script sinh biểu đồ). Alt text: <ngân sách còn lại, ngưỡng chính sách, điểm đốt nhanh>.

## Điều kiện hoàn thành
- [ ] Mỗi SLI có công thức tốt/tổng và nguồn đo cụ thể.
- [ ] Mỗi SLO có cửa sổ và số đo hiện tại có nguồn (hoặc đánh dấu "giả thuyết" kèm Q-ID).
- [ ] Ngân sách lỗi tính ra phút hoặc số yêu cầu.
- [ ] Chính sách ngân sách lỗi có ngưỡng, hành động và người quyết.
- [ ] Mỗi cảnh báo trỏ tới runbook RB-.
- [ ] Stakeholder duyệt, có CD- và ngày; agent không tự chốt.
- [ ] Có tên chủ SLO là người và chu kỳ rà soát.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
