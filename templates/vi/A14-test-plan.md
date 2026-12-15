---
id: DOC-TESTPLAN-NNN      # ví dụ: DOC-TESTPLAN-M1
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Tester
sources: SRS (REQ-, RULE-, NFR-), SAD, ADR-, master plan, ISO/IEC/IEEE 29119-3
links: REQ-031, RULE-004, NFR-1, R1, E3-07
version: 0.1
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: chốt cái gì được kiểm, kiểm bằng cách nào, khi nào dừng/ra, để "PASS" có định nghĩa kiểm chứng được.
Người viết: Tester. Người duyệt: PM (ghi ở mục 7). Tham vấn (C): BA (phủ REQ), Engineer (môi trường), domain expert (golden).
Lưu tại: docs/05-quality/test-plan-<milestone|tính năng>.md (ví dụ test-plan-m1.md).
Tạo khi: bắt đầu milestone hoặc tính năng có ít nhất một REQ mới, trước khi Engineer viết mã (ch.7.3). Cập nhật khi: REQ/NFR đổi, môi trường đổi, hoặc sau postmortem; tăng version.
Cổng: "tests before code" (ch.7.3) và cổng ④ (E.1); phải `approved` trước khi Engineer bắt đầu.
Chuẩn: ISO/IEC/IEEE 29119-3 (Test plan: context, test items, features to be tested/not tested, approach, pass/fail criteria, suspension/resumption, deliverables, environment, staffing, schedule, risks).
Đầu vào: SRS approved, bảng NFR (ch.7.5), SAD, danh sách rủi ro. Độ dài: 2-3 trang.
Anti-pattern: (1) tiêu chí ra mơ hồ ("đủ tốt") thay vì con số; (2) NFR không có ngưỡng và cách đo; (3) không nêu cái gì KHÔNG kiểm và lý do; (4) sao chép REQ thay vì tham chiếu ID.
Hình (bắt buộc): kim tự tháp test / phủ theo mức test, hoặc sơ đồ ma trận môi trường. Là file trong repo (SVG/PNG/Mermaid), render và kiểm trước khi commit.
-->

# Kế hoạch test — <milestone/tính năng>   version: 0.1

## 1. Đối tượng và phạm vi: tính năng được kiểm, không được kiểm (lý do)
<!-- [Required] Test items (29119-3): build/module cụ thể. Tính năng không kiểm phải có lý do và chủ sở hữu rủi ro. -->
| Hạng mục | Được kiểm? | Lý do (nếu không) |
|----------|-----------|--------------------|
| Ví dụ: đặt lại mật khẩu qua email | Có | - |
| Ví dụ: đăng nhập SSO | Không | Ngoài phạm vi CR-014 |

## 2. Yêu cầu được phủ: REQ, RULE, NFR
<!-- [Required] Mỗi ID một dòng; cột Mức dùng giá trị ở mục 3. REQ chưa có dòng nào là lỗ hổng phủ. -->
| ID | Mức test | Ca test (TC-) | Ngưỡng / cách đo (với NFR) |
|----|----------|----------------|-----------------------------|
| REQ-031 | Golden | TC-101..TC-105 | - |
| NFR-1 | Hiệu năng | TC-201 | p99 < 100 µs, benchmark |

## 3. Chiến lược và mức test: golden, unit, property, fuzz, hiệu năng, bảo mật, ma trận môi trường, hồi quy
<!-- [Required] Mỗi mức: dùng hay không, ai viết, công cụ, tiêu chí cụ thể (ch.7.2). Mức không dùng ghi "Không" + lý do. -->
| Mức | Dùng? | Người viết | Công cụ / lệnh | Phạm vi |
|-----|-------|-----------|----------------|---------|
| Golden (bảng) | Có | Tester + domain expert | `<lệnh>` | REQ-031..035 |

## 4. Môi trường và dữ liệu test
<!-- [Required] Môi trường: OS/runtime/phiên bản/cấu hình; dữ liệu: nguồn, ẩn danh, cách tạo lại. Không dùng dữ liệu thật nhạy cảm. -->
- Môi trường: <...>   Dữ liệu: <nguồn, cách dựng lại>

## 5. Tiêu chí vào, tiêu chí ra, tiêu chí tạm dừng và tiếp tục
<!-- [Required] Mỗi tiêu chí kiểm chứng được bằng lệnh hoặc số liệu. Tiêu chí ra phải khớp cổng ④: 0 blocker/major. -->
- Vào: báo cáo bàn giao đủ trường bằng chứng (A12); test của mục 2 đã commit trên nhánh tính năng.
- Ra: 100% ca golden xanh; 0 lỗi blocker/major mở; mọi NFR đạt ngưỡng; <số liệu khác>.
- Tạm dừng: <ví dụ: build không chạy được, > N lỗi blocker>. Tiếp tục khi: <điều kiện>.

## 6. Sản phẩm bàn giao: ca test, báo cáo, báo cáo lỗi
<!-- [Required] Liệt kê file và đường dẫn: A15 test-cases, A16 test-report, A17 defect-report. -->
- docs/05-quality/test-cases/, docs/05-quality/reports/ (test-report, DEF-NNN)

## 7. Lịch, phân công, người duyệt kế hoạch
<!-- [Required] Bảng; người duyệt là PM; không để "TBD". -->
| Việc | Người/vai | Hạn |
|------|-----------|-----|
| Duyệt kế hoạch | PM | AAAA-MM-DD |

## 8. Rủi ro kiểm thử và giảm thiểu
<!-- [Required] Mỗi rủi ro một dòng, ID R-n hoặc R1, có chủ sở hữu và biện pháp. -->
| ID | Rủi ro | Mức | Giảm thiểu | Chủ sở hữu |
|----|--------|-----|-----------|------------|

## Hình / sơ đồ
<!-- [Required] Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 14.1. Kim tự tháp test / phủ theo mức](img/testplan-pyramid.svg)
- Nguồn: docs/<nhóm>/img/testplan-pyramid.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>
![Hình 14.2. Ma trận môi trường](img/testplan-matrix.svg)
- Nguồn: docs/<nhóm>/img/testplan-matrix.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Mọi REQ/RULE/NFR trong phạm vi xuất hiện ở mục 2 với ít nhất một TC- hoặc lý do.
- [ ] Mọi NFR có ngưỡng và cách đo.
- [ ] Tiêu chí ra có con số kiểm chứng được và khớp cổng ④.
- [ ] Phần "không kiểm" có lý do.
- [ ] Mục 4 đủ để dựng lại môi trường.
- [ ] Không còn "TBD"; điểm chưa rõ là Q- với ID.
- [ ] PM đã duyệt, status `approved`, `version` tăng khi sửa.
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
