---
id: TM-NNN                # ví dụ TM-001
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Security
sources: <CR-NNN, SRS REQ-NNN, SAD mục 4 và 8, OWASP, STRIDE, quan sát>
links: <CR-, REQ-, NFR-, ADR-, TC-, R1>
---

<!-- TEMPLATE GUIDE (xóa khi điền xong)
Mục đích: liệt kê mối đe dọa của một tính năng/hệ thống và gắn mỗi mối với biện pháp và ca test, để quyết định chấp nhận hay xử lý rủi ro.
Người viết: Security. Người duyệt: TA (kỹ thuật) và stakeholder (rủi ro chấp nhận). Tham vấn (C): BA, Engineer, SRE, Data/DBA.
Lưu tại: docs/02-architecture/threat-models/TM-NNN-<chủ-đề>.md (một file mỗi tính năng/hệ thống).
Tạo khi: tính năng đụng xác thực, phân quyền, dữ liệu cá nhân, thanh toán hoặc tích hợp bên ngoài (ch.16.1), ở bước 1 cùng BA.
Cập nhật khi: đổi luồng dữ liệu, thêm tích hợp, thêm loại dữ liệu nhạy cảm, sau sự cố bảo mật.
Cổng: "Bảo mật" (E.1): threat model có cho tính năng nhạy cảm, status approved trước khi Engineer vào bước 3.
Chuẩn: STRIDE (Microsoft); OWASP Threat Modeling; OWASP Top 10:2025 để đặt tên loại lỗi.
Đầu vào: SRS (mục 3, 5, 6), SAD (mục 4, 8, 9), ICD liên quan, bảng dữ liệu cá nhân.
Hình (bắt buộc): sơ đồ luồng dữ liệu (DFD) có ranh giới tin cậy, xuất thành file.
Độ dài: 60-110 dòng; mỗi mối đe dọa một dòng bảng.
Lỗi thường gặp: (1) bịa thành phần hoặc luồng không có trong SAD; (2) liệt kê mối đe dọa chung chung ("hacker tấn công") không gắn thành phần; (3) mối đe dọa không có biện pháp hoặc ca test; (4) agent tự ghi "rủi ro chấp nhận" thay stakeholder.
-->

# TM-NNN — <tính năng/hệ thống>

## 1. Phạm vi, sơ đồ luồng dữ liệu, ranh giới tin cậy
<!-- [Bắt buộc] Phạm vi trong/ngoài; sơ đồ DFD bằng Mermaid; bảng ranh giới tin cậy. Mọi thành phần phải có trong SAD. -->
- Trong phạm vi: <thành phần>. Ngoài phạm vi: <thành phần, lý do>.

```mermaid
flowchart LR
  U[Người dùng] -->|F1 HTTPS| W[Web app]
  subgraph TB1[Ranh giới tin cậy: hệ thống của ta]
    W -->|F2 gọi nội bộ| A[API]
    A -->|F3 SQL| D[(CSDL)]
  end
  A -->|F4 HTTPS| M[Dịch vụ email ngoài]
```

| Luồng | Từ -> Đến | Dữ liệu | Giao thức | Qua ranh giới nào |
|---|---|---|---|---|
| F1 | Người dùng -> Web app | email, mật khẩu mới | HTTPS | Internet -> hệ thống |

## 2. Tài sản cần bảo vệ và mức nhạy cảm
<!-- [Bắt buộc] Mỗi tài sản một dòng. Mức: Công khai / Nội bộ / Nhạy cảm / Rất nhạy cảm. -->
| Tài sản | Nơi lưu / đi qua | Mức nhạy cảm | Yêu cầu CIA (bảo mật, toàn vẹn, sẵn sàng) |
|---|---|---|---|
| Ví dụ: mã băm mật khẩu | CSDL, F3 | Rất nhạy cảm | C cao, I cao |

## 3. Mối đe dọa (STRIDE)
<!-- [Bắt buộc] Duyệt từng luồng và thành phần trong mục 1 với đủ 6 loại S, T, R, I, D, E; ghi "không áp dụng" kèm lý do nếu bỏ. Khả năng và tác động: Thấp/Vừa/Cao. Mức rủi ro = khả năng x tác động. -->
| ID | Thành phần/Luồng | STRIDE | Mô tả mối đe dọa | Khả năng | Tác động | Mức rủi ro |
|---|---|---|---|---|---|---|
| TM-NNN-01 | F1 | S | Ví dụ: kẻ tấn công đoán token đặt lại mật khẩu | Vừa | Cao | Cao |

<!-- S giả mạo, T sửa đổi, R chối bỏ, I lộ thông tin, D từ chối dịch vụ, E leo thang đặc quyền. -->

## 4. Biện pháp, ca test tương ứng, REQ/NFR sinh ra
<!-- [Bắt buộc] Mỗi mối đe dọa mức Vừa trở lên có ít nhất một biện pháp, một TC-, một REQ-/NFR- (hoặc ADR-). -->
| Mối đe dọa | Biện pháp | Ca test (TC-) | REQ/NFR/ADR sinh ra | Trạng thái |
|---|---|---|---|---|
| TM-NNN-01 | Token ngẫu nhiên 128 bit, hết hạn 15 phút, dùng một lần | TC-NNN | NFR-NNN | Mới / Đã cài / Đã kiểm |

## 5. Rủi ro chấp nhận
<!-- [Bắt buộc, có thể rỗng] Chỉ người có quyền chấp nhận (stakeholder) ghi tên và ngày. Agent chỉ đề xuất và mở CD-. -->
| Mối đe dọa | Lý do chấp nhận | Người chấp nhận | Ngày | Hạn xem lại | CD- |
|---|---|---|---|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Hình 1: DFD có ranh giới tin cậy và nhãn luồng F1..Fn khớp bảng mục 1. Nguồn Mermaid trong mục 1 phải lưu thành file và có bản render. Nguồn là file trong repo, đã render và kiểm trước khi commit. -->
![Hình 1.1. Sơ đồ luồng dữ liệu và ranh giới tin cậy của TM-NNN](img/tm-NNN-dfd.svg)
- File nguồn: `docs/02-architecture/threat-models/img/tm-NNN-dfd.mmd`. Alt text: <mô tả thành phần, luồng và ranh giới tin cậy>.

## Điều kiện hoàn thành
- [ ] Sơ đồ DFD có đủ thành phần, luồng (F1...) và ranh giới tin cậy, khớp SAD.
- [ ] Mỗi tài sản có mức nhạy cảm.
- [ ] Mỗi luồng được duyệt đủ 6 loại STRIDE hoặc ghi "không áp dụng" kèm lý do.
- [ ] Mỗi mối đe dọa mức Vừa trở lên có biện pháp, TC- và REQ-/NFR-/ADR-.
- [ ] Rủi ro chấp nhận có tên người và ngày; không do agent tự quyết.
- [ ] Giả định chưa kiểm được đánh dấu "giả thuyết" kèm Q-ID.
- [ ] Không còn "TBD"; việc mở là Q- hoặc CD-.
- [ ] `status: approved` có người duyệt trước khi vào bước 3.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid + bản render), có chú thích, được dẫn trong văn bản, đọc được ở khổ A4, không chứa bí mật.
