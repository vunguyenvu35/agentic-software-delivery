---
id: MIG-NNN               # ví dụ MIG-003
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Data/DBA
sources: <REQ-NNN, ADR-NNN, số liệu bảng từ bản sao dữ liệu, tài liệu DDL của hệ quản trị>
links: <REQ-, ADR-, SDP-, RB-, R1>
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: cho người duyệt và người chạy đủ thông tin để đổi schema/dữ liệu an toàn, với đường quay lại đã thử.
Người viết: Data/DBA (agent soạn). Người duyệt: Data/DBA (người) và SRE. Tham vấn (C): TA, Engineer, Tester.
Lưu tại: docs/02-architecture/migrations/MIG-NNN-<chủ-đề>.md.
Tạo khi: mọi thay đổi schema hoặc dữ liệu (thêm/đổi/xóa cột, bảng, chỉ mục, backfill) (ch.17).
Cập nhật khi: đổi nhịp, đổi ước lượng sau khi thử trên bản sao, sau mỗi lần chạy thật (ghi kết quả vào mục 5 và 6).
Cổng: "Migration" (E.1): plan có rollback đã thử; Data/DBA và SRE duyệt (status approved) trước khi chạy production. Người chạy migration production là người, hoặc pipeline do người phê duyệt.
Chuẩn: mẫu expand-contract (ch.17.1); tài liệu DDL trực tuyến của hệ quản trị đang dùng.
Đầu vào: SAD (mục 6, 8), ADR liên quan, SDP, số liệu bảng thật (đã ẩn danh).
Hình (bắt buộc): sơ đồ dòng thời gian expand / migrate / contract theo phiên bản code.
Độ dài: 55-100 dòng.
Lỗi thường gặp: (1) ước lượng thời gian bịa, không đo trên bản sao; (2) rollback chỉ viết mà chưa chạy thử; (3) gộp expand, migrate, contract vào một lần phát hành; (4) đưa dữ liệu khách hàng thật vào tài liệu hay câu giao việc.
-->

# MIG-NNN — <thay đổi schema/dữ liệu>

## 1. Mục đích, REQ/ADR liên quan
<!-- [Bắt buộc] 2-4 câu: đổi gì, vì sao; liệt kê REQ-/ADR-. Không mô tả cách làm ở đây. -->
Ví dụ: tách cột `users.full_name` thành `first_name`, `last_name` (REQ-NNN, ADR-NNN).

## 2. Ảnh hưởng: bảng, số dòng, kích thước, tần suất ghi
<!-- [Bắt buộc] Số liệu đo thật, ghi nguồn và ngày đo. -->
| Bảng | Số dòng | Kích thước | Ghi/giây (đỉnh) | Truy vấn/code phụ thuộc | Nguồn số liệu |
|---|---|---|---|---|---|
| users | 12 triệu | 8 GB | 40 | login, hồ sơ | đo trên bản sao, AAAA-MM-DD |

## 3. Nhịp expand / migrate / contract và phiên bản code
<!-- [Bắt buộc] Mỗi nhịp một lần phát hành; mỗi nhịp ghi code cũ và mới đều chạy được. Contract chỉ sau một chu kỳ an toàn. -->
| Nhịp | Thay đổi | Phiên bản code | Điều kiện sang nhịp sau |
|---|---|---|---|
| Expand | Thêm cột mới (nullable); code ghi cả cũ và mới | v1.4 | 100% ghi kép, không lỗi 7 ngày |
| Migrate | Chuyển dữ liệu cũ theo lô, dừng/chạy tiếp được | v1.4 | Số dòng lệch = 0 |
| Contract | Code chỉ dùng cột mới; xóa cột cũ | v1.6 | Sau 1 chu kỳ phát hành an toàn |

## 4. Lệnh, ước lượng thời gian, dung lượng tạm
<!-- [Bắt buộc] Lệnh chép được, ưu tiên DDL trực tuyến; thời gian và dung lượng đo trên bản sao dữ liệu thật. -->
```sql
-- Ví dụ (MySQL/MariaDB)
ALTER TABLE users ADD COLUMN first_name VARCHAR(100) NULL, ALGORITHM=INPLACE, LOCK=NONE;
```
- Kích thước lô: <N dòng>, nghỉ <ms> giữa lô. Thời gian ước lượng: <giờ>. Dung lượng tạm: <GB>. Nguồn: <lần chạy thử>.

## 5. Theo dõi trong khi chạy
<!-- [Bắt buộc] Chỉ số, ngưỡng dừng, người theo dõi. -->
| Chỉ số | Ngưỡng dừng | Cách xem | Hành động |
|---|---|---|---|
| Độ trễ nhân bản | > 5 giây | dashboard <tên> | Tạm dừng lô |

## 6. Rollback
<!-- [Bắt buộc] Lệnh quay lại cho từng nhịp; đã chạy thử ở đâu và kết quả. Chưa thử thì status không được là approved. -->
| Nhịp | Lệnh rollback | Chạy thử ở | Ngày | Kết quả |
|---|---|---|---|---|
| Expand | `ALTER TABLE users DROP COLUMN first_name` | staging (bản sao) | AAAA-MM-DD | Đạt, mất 3 phút |

- Điểm không thể quay lại (nếu có) và cách giảm thiểu: <...>. Sao lưu trước khi chạy: <ID/vị trí>, RPO/RTO: <...>.

## 7. Người duyệt, cửa sổ thời gian, người chạy
| Vai trò | Tên (người) | Ngày duyệt/chạy |
|---|---|---|
| Data/DBA duyệt | | |
| SRE duyệt | | |
| Người chạy production | | |

Cửa sổ chạy: <ngày giờ, ngoài giờ cao điểm>.

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: dòng thời gian ba nhịp, trục là phiên bản phát hành; thể hiện code ghi cũ/mới ở mỗi nhịp và điểm không thể quay lại. Nguồn là file trong repo, đã render và kiểm trước khi commit. -->
![Hình 3.1. Dòng thời gian expand, migrate, contract của MIG-NNN](img/mig-NNN-timeline.svg)
- File nguồn: `docs/02-architecture/migrations/img/mig-NNN-timeline.mmd`. Alt text: <ba nhịp, phiên bản code và điều kiện chuyển nhịp>.

## Điều kiện hoàn thành
- [ ] Ba nhịp expand, migrate, contract đều có phiên bản code tương ứng.
- [ ] Số dòng, kích thước, tần suất ghi là số đo có nguồn và ngày.
- [ ] Thời gian chạy và dung lượng tạm đo trên bản sao dữ liệu thật (đã ẩn danh).
- [ ] Rollback cho từng nhịp đã chạy thử, có ngày và kết quả.
- [ ] Có ngưỡng dừng và chỉ số theo dõi khi chạy.
- [ ] Đã có sao lưu và RPO/RTO được ghi.
- [ ] Data/DBA và SRE duyệt; người chạy là người, đã ghi tên.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
