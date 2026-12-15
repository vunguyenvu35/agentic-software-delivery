---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: TA
sources: SRS (docs/01-business-analysis/srs.md), NFR-, ADR-, quan sát hệ thống hiện có
links: DOC-NNN (SRS), ADR-NNN, DOC-NNN (ICD), NFR-NNN
version: 0.1
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: chốt kiến trúc tổng thể để Engineer cài đặt nhất quán và Tester biết cần đo gì.
Người viết (R): TA. Người duyệt (A): PM, stakeholder xác nhận mục tiêu chất lượng. Tham vấn (C): BA, Engineer, Security, Data, SRE, Designer.
Lưu tại: docs/02-architecture/sad.md (một file cho mỗi hệ thống; hệ thống lớn tách sad-<thành phần>.md).
Tạo khi: SRS ở trạng thái review, trước khi mở thư mục mã nguồn. Cập nhật khi: có ADR mới Accepted, đổi ranh giới module, đổi môi trường. Cổng: bước 2 Kiến trúc (ch.4); cổng ② cần SAD khớp ADR Accepted và SAD ở review trở lên.
Chuẩn: arc42 (12 mục, đánh số 1-12 + thuật ngữ), ISO/IEC/IEEE 42010 (stakeholder, mối quan tâm, góc nhìn, quan điểm).
Đầu vào: SRS, NFR-, danh sách ADR, ch.6 và ch.18 của sách. Độ dài: 150-400 dòng, mỗi mục 5-30 dòng.
Phản mẫu: (1) vẽ sơ đồ nhưng không ghi trách nhiệm module; (2) mục tiêu chất lượng chung chung ("nhanh", "an toàn") thay vì số đo; (3) chép nguyên SRS; (4) ghi quyết định ngay trong SAD thay vì ADR.
Hình (bắt buộc): sơ đồ bối cảnh, sơ đồ khối xây dựng (container/component), sơ đồ trình tự runtime cho luồng chính và luồng lỗi, sơ đồ triển khai (cả bốn đều bắt buộc). Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# SAD — <hệ thống>

## 1. Giới thiệu và mục tiêu chất lượng
<!-- [Bắt buộc] 2-4 câu mô tả hệ thống + bảng 3-5 mục tiêu chất lượng xếp ưu tiên, mỗi mục có NFR-. -->
| Ưu tiên | Mục tiêu chất lượng | Mô tả ngắn | NFR |
|---|---|---|---|
| 1 | Bảo mật | Token đặt lại mật khẩu dùng một lần | NFR-004 |

## 2. Stakeholder và mối quan tâm
<!-- [Bắt buộc] Theo ISO 42010: mỗi stakeholder gắn mối quan tâm và góc nhìn (mục 6-8) trả lời nó. -->
| Stakeholder (vai) | Mối quan tâm | Góc nhìn trả lời | Mục |
|---|---|---|---|
| SRE | Triển khai, rollback | Triển khai | 8 |

## 3. Ràng buộc
<!-- [Bắt buộc] Bảng; mỗi ràng buộc có nguồn (luật, chuẩn, quyết định stakeholder). Không có thì ghi "Không", không bỏ trống. -->
| Loại (kỹ thuật/tổ chức/pháp lý) | Ràng buộc | Nguồn |
|---|---|---|

## 4. Bối cảnh và phạm vi
<!-- [Bắt buộc] Sơ đồ bối cảnh (mermaid) + bảng hệ thống ngoài; mỗi giao diện trỏ ICD. -->
| Hệ thống ngoài / người dùng | Dữ liệu vào | Dữ liệu ra | ICD |
|---|---|---|---|

## 5. Chiến lược giải pháp
<!-- [Bắt buộc] 5-10 gạch đầu dòng: quyết định then chốt dẫn đến kiến trúc, mỗi dòng trỏ ADR-. -->
Ví dụ: Lõi viết bằng ngôn ngữ X vì an toàn bộ nhớ (ADR-002).

## 6. Góc nhìn khối xây dựng
<!-- [Bắt buộc] Mỗi module một dòng: trách nhiệm, phụ thuộc (chiều mũi tên), hợp đồng. Không có phụ thuộc vòng. -->
| Module | Trách nhiệm | Phụ thuộc vào | Hợp đồng (ICD) | Chủ (vai) |
|---|---|---|---|---|

## 7. Góc nhìn runtime
<!-- [Bắt buộc] 2-5 luồng chính + ít nhất 1 luồng lỗi; mỗi luồng một sơ đồ trình tự mermaid hoặc danh sách bước. -->
Ví dụ: Luồng "đặt lại mật khẩu": người dùng gửi email, dịch vụ tạo token, gửi thư; lỗi: thư thất bại thì xếp hàng thử lại.

## 8. Góc nhìn triển khai
<!-- [Bắt buộc] Bảng môi trường (dev/staging/production), hạ tầng, cách build và phân phối. -->
| Môi trường | Hạ tầng | Dữ liệu | Quyền ghi của agent |
|---|---|---|---|

## 9. Khái niệm xuyên suốt
<!-- [Bắt buộc] Mỗi khái niệm một đoạn ngắn thành quy tắc Engineer áp dụng: bảo mật, cấu hình, log, i18n, riêng tư, xử lý lỗi, timeout/retry (ch.18.2). -->
- Lỗi: mọi lời gọi ra ngoài có timeout; retry có backoff chỉ cho thao tác idempotent.

## 10. Quyết định kiến trúc
<!-- [Bắt buộc] Bảng ADR; trạng thái lấy từ chính file ADR, không tự đổi ở đây. -->
| ADR | Quyết định | Trạng thái | Điều kiện đổi ý |
|---|---|---|---|

## 11. Kịch bản chất lượng
<!-- [Bắt buộc] Mỗi mục tiêu ở mục 1 có >=1 kịch bản đo được. -->
| # | Kích thích | Phản hồi | Số đo | NFR |
|---|---|---|---|---|
| 1 | 500 yêu cầu/giây lúc cao điểm | Giữ độ trễ | p95 < 300 ms | NFR-002 |

## 12. Rủi ro và nợ kỹ thuật
<!-- [Bắt buộc] Mỗi dòng: mô tả, tác động, điều kiện xử lý, mục backlog hoặc R-ID trong sổ rủi ro. -->
| ID | Rủi ro / nợ | Tác động | Xử lý | Backlog |
|---|---|---|---|---|

## 13. Thuật ngữ
<!-- [Bắt buộc] Mỗi thuật ngữ một dòng; trùng với docs/00-overview/glossary. -->
| Thuật ngữ | Định nghĩa |
|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Sơ đồ bối cảnh](img/context.svg)
- Nguồn: `docs/02-architecture/img/context.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.2. Sơ đồ khối xây dựng](img/building-blocks.svg)
- Nguồn: `docs/02-architecture/img/building-blocks.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.3. Sơ đồ trình tự luồng chính và luồng lỗi](img/runtime-main-error.svg)
- Nguồn: `docs/02-architecture/img/runtime-main-error.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.4. Sơ đồ triển khai](img/deployment.svg)
- Nguồn: `docs/02-architecture/img/deployment.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Đủ 13 mục, không còn "TBD"; điểm chưa rõ là Q- hoặc CD-.
- [ ] Mỗi mục tiêu chất lượng có NFR- và kịch bản ở mục 11.
- [ ] Mỗi stakeholder ở mục 2 có góc nhìn trả lời.
- [ ] Mỗi giao diện ở mục 4 và 6 trỏ tới ICD.
- [ ] Mọi quyết định then chốt trỏ ADR-; không có quyết định nằm riêng trong SAD.
- [ ] Sơ đồ render được và đã xem lại.
- [ ] Front-matter đủ năm trường và version.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
