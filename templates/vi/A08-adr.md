---
id: ADR-NNN
status: draft             # tài liệu: draft / review / approved; trạng thái quyết định nằm ở dòng "Trạng thái" bên dưới
date: AAAA-MM-DD
author-role: TA
sources: SRS mục <…>, NFR-, spike, tài liệu công khai của công cụ/thư viện
links: REQ-, NFR-, SAD, ADR-XXX
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: ghi một quyết định kiến trúc, lý do, cách kiểm chứng và điều kiện xem lại để về sau không ai phải đoán.
Người viết (R): TA/Engineer đề xuất. Người duyệt (A): stakeholder đổi Proposed thành Accepted (PM điều phối). Tham vấn (C): Engineer, Security, Data, SRE.
Lưu tại: docs/02-architecture/adr/ADR-NNN.md (NNN tăng dần, không dùng lại); mẫu gốc 000-template.md; thêm một dòng vào adr/README.md (bảng ch.6.3).
Tạo khi: chọn ngôn ngữ/framework, chia module, tích hợp nền tảng, lưu trữ dữ liệu, giấy phép, kênh phân phối, hoặc đổi hợp đồng giữa module (API, ABI, schema). Cập nhật khi: có kết quả spike, hoặc thỏa điều kiện xem lại; không sửa ADR đã Accepted, tạo ADR mới và đánh Superseded.
Cổng: ② TA → Engineer cần ADR nền tảng Accepted trước khi mở thư mục mã nguồn (ch.6.6).
Chuẩn: ADR của Michael Nygard (Bối cảnh, Quyết định, Hệ quả, Trạng thái), mở rộng thêm Cách kiểm chứng và Điều kiện xem lại.
Đầu vào: SRS, NFR-, SAD mục 3 và 5, ch.6 của sách. Độ dài: 40-100 dòng.
Phản mẫu: (1) chỉ có một lựa chọn; (2) lý do kiểu "phổ biến", "hiện đại" không có số đo; (3) bỏ trống Cách kiểm chứng hoặc Điều kiện xem lại; (4) ghi "đã chạy" cho điều chỉ đọc từ tài liệu.
Hình (tùy chọn): sơ đồ của phương án được chọn. Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# ADR-NNN: <quyết định, dạng câu ngắn>
- Trạng thái: Proposed | Accepted | Deprecated | Superseded by ADR-XXX
- Ngày:   Người đề xuất (vai):   Người quyết định:   Liên kết: REQ-, NFR-

## Bối cảnh
<!-- [Bắt buộc] Vấn đề, lực tác động, ràng buộc (kỹ thuật, pháp lý, thời gian); 5-15 dòng, mỗi dữ kiện có nguồn. -->
Ví dụ: Token đặt lại mật khẩu cần hết hạn sau 30 phút và dùng một lần (REQ-031, NFR-004).

## Các lựa chọn
<!-- [Bắt buộc] Tối thiểu 2 lựa chọn, kể cả "không làm gì" khi hợp lý. -->
| Lựa chọn | Ưu | Nhược | Chi phí |
|---|---|---|---|
| A. Token lưu trong database | Thu hồi được | Thêm một bảng | 2 ngày |
| B. Token tự ký (JWT) | Không cần bảng | Khó thu hồi | 1 ngày |

## Quyết định
<!-- [Bắt buộc] Đúng một câu: "Chọn <lựa chọn> vì <lý do chính>." -->

## Hệ quả
<!-- [Bắt buộc] Bốn gạch đầu dòng. -->
- Tốt:
- Xấu:
- Việc phải làm tiếp (mục backlog E-):
- Rủi ro còn lại:

## Cách kiểm chứng
<!-- [Bắt buộc] Spike, test hoặc số đo chứng minh quyết định đúng. Ghi kết quả theo định dạng ch.6.4. Chưa chạy thì ghi "chưa chạy" và tạo task. -->
- Môi trường: hệ điều hành, phiên bản công cụ, phần cứng.
- Kết quả theo hạng mục:

| Hạng mục đã thử | Chạy được? | Số đo / bằng chứng |
|---|---|---|
| Ví dụ: tạo và xác minh 10.000 token | Có | 12 ms/token, log tại <đường dẫn> |
| Ví dụ (xấu, không dùng): "Tích hợp ổn" | – | – |

- Kết luận một câu: giữ hay xem lại quyết định.
- Việc còn lại:

## Ghi chú trung thực
<!-- [Bắt buộc nếu có phần chưa kiểm; ghi "Không có" nếu đã kiểm hết]. Ch.6.5. -->
- Chỉ tổng hợp từ tài liệu công khai, chưa chạy: <liệt kê>.
- Cần thử tay (thiết bị thật, tài khoản trả phí, giao diện): <mỗi mục một task E->.

## Điều kiện xem lại
<!-- [Bắt buộc] Điều kiện cụ thể, kiểm được, khớp cột "Điều kiện đổi ý" trong adr/README.md. -->
Ví dụ: Nếu thu hồi token hàng loạt trở thành yêu cầu mới (NFR-), mở lại quyết định.

## Hình / sơ đồ
<!-- [Tùy chọn] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Sơ đồ phương án được chọn](img/adr-NNN-option.svg)
- Nguồn: `docs/02-architecture/img/adr-NNN-option.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Có ít nhất 2 lựa chọn với ưu, nhược, chi phí.
- [ ] Quyết định là một câu, nêu lý do.
- [ ] Cách kiểm chứng có môi trường, bảng hạng mục, kết luận; hoặc ghi rõ chưa chạy kèm task.
- [ ] Phần chưa kiểm nằm trong "Ghi chú trung thực" và có task.
- [ ] Điều kiện xem lại cụ thể, đã có trong adr/README.md.
- [ ] Mọi dữ kiện có nguồn; giả định chưa xác nhận có Q-.
- [ ] Trạng thái Accepted chỉ do stakeholder đặt, ghi người và ngày.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
