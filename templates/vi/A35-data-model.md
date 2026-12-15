---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Data
sources: SRS, RULE-, ADR- về lưu trữ, luật bảo vệ dữ liệu áp dụng, hệ thống hiện có
links: REQ-, RULE-, NFR-, ADR-NNN, MIG-NNN, TM-NNN
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: chốt thực thể, khóa, quan hệ, phân loại dữ liệu cá nhân và thời hạn lưu để mọi migration và API dựa trên cùng một mô hình.
Người viết (R): Data/DBA. Người duyệt (A): PM; Security duyệt phần dữ liệu cá nhân. Tham vấn (C): TA, Engineer, SRE, BA.
Lưu tại: docs/02-architecture/data-model.md (hệ thống lớn tách theo miền: data-model-<miền>.md).
Tạo khi: ADR lưu trữ dữ liệu Accepted, trước migration đầu tiên. Cập nhật khi: thêm/đổi thực thể, thuộc tính, quan hệ; mỗi thay đổi có MIG- tương ứng. Cổng: Migration (E.1): kế hoạch MIG- chỉ được duyệt khi mô hình khớp.
Chuẩn: ISO/IEC 27701 và luật bảo vệ dữ liệu áp dụng cho phân loại; ISO/IEC/IEEE 29148 cho truy vết REQ-.
Đầu vào: SRS, RULE-, ADR lưu trữ, SAD mục 9 (riêng tư), ch.16.4 và ch.18.1. Độ dài: 80-200 dòng.
Phản mẫu: (1) thuộc tính không có kiểu và ràng buộc; (2) bỏ phân loại cá nhân hoặc thời hạn lưu vì "chưa biết" thay vì hỏi bằng CD-; (3) ERD và bảng lệch nhau; (4) không nêu thuê bao (tenant) khi hệ thống đa thuê bao.
Hình (bắt buộc): ERD; nguồn mermaid kèm ảnh đã render. Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# Mô hình dữ liệu — <hệ thống>

## 1. Phạm vi và nguyên tắc
<!-- [Bắt buộc] Kho dữ liệu, quy ước đặt tên, khóa (UUID/tuần tự), cột tenant nếu đa thuê bao, múi giờ. -->

## 2. Thực thể
<!-- [Bắt buộc] Một dòng mỗi thực thể; REQ- là nguồn. -->
| Thực thể | Mô tả | Khóa chính | REQ | Chủ dữ liệu (vai) |
|---|---|---|---|---|
| password_reset_token | Token đặt lại mật khẩu, dùng một lần | id | REQ-031 | Engineer |

## 3. Thuộc tính
<!-- [Bắt buộc] Mỗi thực thể một bảng thuộc tính; phân loại cá nhân: Không / Cá nhân / Nhạy cảm. -->
| Thực thể | Thuộc tính | Kiểu | Null? | Khóa / ràng buộc | Phân loại | Ghi chú |
|---|---|---|---|---|---|---|
| password_reset_token | user_id | UUID | Không | FK user.id | Cá nhân (định danh gián tiếp) | |
| password_reset_token | token_hash | char(64) | Không | UNIQUE | Nhạy cảm | Chỉ lưu băm |

## 4. Quan hệ
| Từ | Đến | Bội số | Hành vi khi xóa | Ghi chú |
|---|---|---|---|---|
| user | password_reset_token | 1..n | CASCADE | |

## 5. Phân loại dữ liệu cá nhân, thời hạn lưu
<!-- [Bắt buộc] Mỗi nhóm thuộc tính cá nhân/nhạy cảm: mục đích, căn cứ, thời hạn lưu, cách xóa. Thời hạn chưa rõ: tạo CD-, không đoán. -->
| Thực thể.thuộc tính | Phân loại | Mục đích | Thời hạn lưu | Cách xóa/ẩn danh | Nguồn (luật/CD-) |
|---|---|---|---|---|---|
| user.email | Cá nhân | Đăng nhập, gửi thư | Đến khi xóa tài khoản + 30 ngày | Xóa cứng | CD-07 |

## 6. Truy vết migration
<!-- [Bắt buộc] Mỗi thay đổi mô hình trỏ MIG-. -->
| Thay đổi | MIG | Phiên bản mô hình | ADR |
|---|---|---|---|
| Thêm password_reset_token | MIG-009 | 0.2 | ADR-012 |

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Sơ đồ quan hệ thực thể (ERD)](img/erd.svg)
- Nguồn: `docs/02-architecture/img/erd.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Mọi thực thể trong ERD có trong bảng mục 2 và ngược lại.
- [ ] Mọi thuộc tính có kiểu, null, ràng buộc và phân loại.
- [ ] Mọi thuộc tính cá nhân/nhạy cảm có mục đích, thời hạn lưu, cách xóa; chỗ chưa rõ là CD-.
- [ ] Mỗi thực thể trỏ về REQ- nguồn.
- [ ] Mỗi thay đổi có MIG- tương ứng.
- [ ] Không có "TBD"; điểm mở là Q- hoặc CD-.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
