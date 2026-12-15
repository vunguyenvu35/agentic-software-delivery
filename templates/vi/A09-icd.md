---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: TA
sources: ADR-, SAD mục 4 và 6, file định nghĩa nguồn (OpenAPI, protobuf, header, schema sự kiện)
links: ADR-NNN, REQ-, NFR-, SAD
version: 0.1              # SemVer của hợp đồng
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: chốt hợp đồng giữa bên cung cấp và bên sử dụng để hai bên làm và test độc lập.
Người viết (R): TA. Người duyệt (A): PM; bên cung cấp và bên sử dụng (Engineer) xác nhận. Tham vấn (C): Security, Tester, SRE.
Lưu tại: docs/02-architecture/icd-<tên>.md (một file cho mỗi API, ABI hoặc luồng sự kiện).
Tạo khi: có ranh giới giữa hai module/dịch vụ/hệ thống ngoài. Cập nhật khi: đổi bất kỳ điều gì quan sát được qua ranh giới; mỗi thay đổi tăng version theo SemVer và cần ADR nếu phá vỡ tương thích.
Cổng: ② TA → Engineer: đổi API/ABI có ghi và tăng phiên bản; ICD ở review trở lên trước khi cài đặt.
Chuẩn: ISO/IEC/IEEE 42010 (mô tả giao diện), SemVer, OpenAPI/AsyncAPI nếu áp dụng.
Đầu vào: SAD mục 4 và 6, ADR liên quan, ch.18.1-18.2 của sách. Độ dài: 60-150 dòng; định nghĩa đầy đủ nằm ở file nguồn, không chép lại.
Phản mẫu: (1) chép lại schema thay vì trỏ file nguồn nên hai bản lệch nhau; (2) bỏ ngữ nghĩa (idempotency, thứ tự, timeout); (3) mã lỗi không kèm cách xử lý; (4) đổi hợp đồng mà không tăng version.
Hình (bắt buộc): sơ đồ trình tự của luồng gọi. Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# ICD — <API/ABI/sự kiện>   version: <SemVer>

## 1. Bên cung cấp, bên sử dụng
<!-- [Bắt buộc] Bảng; mỗi bên có chủ (vai) và REQ- phụ thuộc vào hợp đồng này. -->
| Bên | Vai trong hợp đồng | Chủ | REQ liên quan |
|---|---|---|---|
| auth-service | Cung cấp | TA | REQ-031 |

## 2. Định nghĩa
<!-- [Bắt buộc] Trỏ file nguồn (OpenAPI, protobuf, header C, schema sự kiện) và commit; không chép lại. Thêm 1-2 ví dụ yêu cầu/phản hồi. -->
- File nguồn: `<đường dẫn>` @ `<commit>`

## 3. Ngữ nghĩa
<!-- [Bắt buộc] Mỗi hàng một thao tác; ghi số, không ghi "hợp lý". -->
| Thao tác | Idempotent? (khóa) | Thứ tự | Thời gian chờ | Giới hạn tốc độ |
|---|---|---|---|---|
| POST /reset-requests | Có (Idempotency-Key) | Không cần | 5 s | 5 lần/giờ/tài khoản |

## 4. Mã lỗi và cách xử lý
<!-- [Bắt buộc] Mỗi mã lỗi có nguyên nhân và hành động của bên sử dụng. -->
| Mã | Nguyên nhân | Thử lại? | Bên sử dụng làm gì |
|---|---|---|---|
| 429 | Vượt giới hạn tốc độ | Có, backoff | Chờ theo Retry-After |

## 5. Xác thực, phân quyền
<!-- [Bắt buộc] Cơ chế, phạm vi quyền (scope/vai), dữ liệu cá nhân đi qua giao diện này (trỏ docs/02-architecture/data-model.md). -->

## 6. Tương thích ngược, chính sách ngừng hỗ trợ
<!-- [Bắt buộc] Quy tắc SemVer áp dụng, thời gian báo trước khi gỡ, cách phát hiện bên sử dụng bị ảnh hưởng. -->

## 7. Lịch sử thay đổi
<!-- [Bắt buộc] Bản mới nhất ở trên cùng. -->
| Phiên bản | Ngày | Thay đổi | Phá vỡ tương thích? | ADR |
|---|---|---|---|---|
| 0.1 | AAAA-MM-DD | Bản đầu | – | ADR-NNN |

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Sơ đồ trình tự luồng gọi](img/icd-call-flow.svg)
- Nguồn: `docs/02-architecture/img/icd-call-flow.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Mục 2 trỏ file nguồn có commit; không chép schema.
- [ ] Mỗi thao tác có idempotency, thời gian chờ, giới hạn tốc độ bằng số.
- [ ] Mỗi mã lỗi có hành động của bên sử dụng.
- [ ] Xác thực, phân quyền nêu đủ; dữ liệu cá nhân được đánh dấu.
- [ ] Version theo SemVer và khớp dòng đầu lịch sử thay đổi.
- [ ] Thay đổi phá vỡ tương thích có ADR.
- [ ] Bên sử dụng đã xác nhận (ghi người, ngày).
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
