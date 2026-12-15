---
id: DOC-CAPACITY          # hoặc DOC-CAPACITY-<dịch-vụ>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: SRE
sources: <số đo tải từ dashboard, SLO, dự báo kinh doanh CD-NNN, kết quả kiểm thử tải TC-/báo cáo>
links: <SLO, NFR-, ADR-, RB-, R1>
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: biết khi nào hệ thống chạm giới hạn và việc nào phải làm trước đó, để mở rộng có kế hoạch thay vì chữa cháy.
Người viết: SRE. Người duyệt: PM (ngân sách và lịch) và TA (giới hạn kiến trúc). Tham vấn (C): Engineer, Data/DBA, stakeholder (dự báo tăng trưởng).
Lưu tại: docs/10-operations/capacity-plan.md.
Tạo khi: trước phát hành production đầu tiên (cùng SLO). Cập nhật khi: theo chu kỳ rà soát ở mục 7, trước chiến dịch/sự kiện tăng tải, khi headroom dưới ngưỡng, sau sự cố do thiếu dung lượng.
Cổng: "Production" (E.1) và mục 18.3 của sách: có kế hoạch dung lượng và kiểm thử tải trước phát hành; status approved.
Chuẩn: thực hành SRE (capacity planning), USE cho tài nguyên, kiểm thử tải theo 29119.
Đầu vào: SLO, metric USE 90 ngày, kết quả kiểm thử tải, dự báo từ stakeholder, SAD mục 8.
Hình (bắt buộc): biểu đồ tải so với dung lượng theo thời gian, có đường headroom (mục Hình / sơ đồ).
Độ dài: 50-90 dòng.
Lỗi thường gặp: (1) giả định tăng trưởng không có nguồn; (2) giới hạn lấy từ tài liệu nhà cung cấp mà chưa kiểm thử tải; (3) bỏ qua nút cổ chai không phải CPU (kết nối CSDL, hàng đợi, giới hạn API ngoài); (4) kế hoạch không có ngưỡng kích hoạt hành động.
-->

# Kế hoạch dung lượng — <dịch vụ>

## 1. Tải hiện tại
<!-- [Bắt buộc] Số đo thật, đỉnh và trung bình, kèm nguồn và khoảng thời gian. -->
| Chỉ số | Trung bình | Đỉnh | Khoảng đo | Nguồn |
|---|---|---|---|---|
| Yêu cầu/giây | 120 | 410 | 90 ngày | dashboard RED |
| CPU nút API (USE) | 35% | 71% | 90 ngày | dashboard USE |

## 2. Giả định tăng trưởng
<!-- [Bắt buộc] Mỗi giả định có tỉ lệ, nguồn (stakeholder, lịch sử) và ID; chưa xác nhận thì "giả thuyết" kèm Q-ID. -->
| ID | Giả định | Tỉ lệ / thời điểm | Nguồn | Trạng thái |
|---|---|---|---|---|
| G1 | Số người dùng tăng theo tháng | +8%/tháng | CD-NNN | Giả thuyết, Q-NNN |

## 3. Headroom
<!-- [Bắt buộc] Headroom = (dung lượng - tải đỉnh) / dung lượng. Ghi mục tiêu tối thiểu (ví dụ 30%) và kết quả tính. -->
| Tài nguyên | Dung lượng | Tải đỉnh | Headroom | Mục tiêu tối thiểu |
|---|---|---|---|---|
| API (req/s) | 800 | 410 | 49% | 30% |

## 4. Giới hạn
<!-- [Bắt buộc] Cứng (hạn mức nhà cung cấp, kết nối CSDL, kích thước bảng) và mềm; nguồn: kiểm thử tải hay tài liệu. -->
| Giới hạn | Giá trị | Loại | Nguồn | Thể hiện ra sao khi chạm |
|---|---|---|---|---|
| Kết nối CSDL tối đa | 500 | Cứng | kiểm thử tải TC-NNN | Lỗi 503, hàng đợi dài |

## 5. Hành động mở rộng
<!-- [Bắt buộc] Mỗi hành động có ngưỡng kích hoạt, lead time, chi phí ước tính, người giữ và ID task. -->
| Ngưỡng kích hoạt | Hành động | Lead time | Chi phí | Người giữ | Task |
|---|---|---|---|---|---|
| Headroom API < 30% | Thêm 2 nút API | 2 ngày | <ước tính> | SRE | E1-NN |

## 6. Dự báo thời điểm chạm giới hạn
<!-- [Bắt buộc] Từ mục 1-4: tháng nào mỗi tài nguyên chạm ngưỡng headroom; nêu công thức. -->
| Tài nguyên | Chạm ngưỡng headroom vào | Chạm giới hạn vào | Hành động trước ngày |
|---|---|---|---|

## 7. Chu kỳ rà soát
Rà soát mỗi <quý/tháng>; người giữ: <tên>; lần rà gần nhất: AAAA-MM-DD.

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: tải so với dung lượng theo thời gian (số đo + dự báo), có đường headroom và các giới hạn cứng. Nguồn là file trong repo, đã render. -->
![Hình 10.1. Tải so với dung lượng, có đường headroom](img/capacity-load-vs-capacity.svg)
- File nguồn: `docs/10-operations/img/capacity-load-vs-capacity.mmd` (hoặc `.py`/`.csv` sinh biểu đồ). Alt text: <mô tả bằng một câu: tải đỉnh chạm đường headroom vào tháng nào>.

## Điều kiện hoàn thành
- [ ] Tải hiện tại là số đo có nguồn và khoảng thời gian.
- [ ] Mỗi giả định tăng trưởng có ID, nguồn hoặc Q-ID.
- [ ] Headroom tính theo công thức, có mục tiêu tối thiểu.
- [ ] Giới hạn cứng đã kiểm bằng kiểm thử tải hoặc đánh dấu "giả thuyết".
- [ ] Mỗi hành động mở rộng có ngưỡng, lead time, người giữ, task.
- [ ] Có dự báo thời điểm chạm giới hạn và chu kỳ rà soát.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-.
