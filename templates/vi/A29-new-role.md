---
id: DOC-ROLE-<TÊN>        # ví dụ DOC-ROLE-COMPLIANCE
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <yêu cầu của stakeholder, ADR-NNN hoặc mục có ngày trong process.md, chuẩn lĩnh vực, quan sát>
links: <ADR-NNN, DOC-PROCESS, các mẫu thêm vào>
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: quyết định có nên thêm vai đặc thù hay không và, nếu có, định nghĩa vai để agent đóng được mà không phải đoán.
Người viết: PM soạn. Người duyệt: stakeholder có quyền quyết định. Người góp ý (C): BA, TA, Tester (RACI và cổng).
Lưu tại: file định nghĩa agent <thư mục agent>/<vai>.md (ví dụ .claude/agents/compliance.md) cộng một mục có ngày trong docs/00-overview/process.md (hoặc ADR trong docs/02-architecture/adr/).
Tạo khi: cả ba câu kiểm tra ở mục 2.5 đều có câu trả lời. Cập nhật khi: tài liệu, cổng, quyền hoặc giới hạn của vai đổi; ở retro chạy thử.
Cổng: không có trong E.1; đây là quy trình "thêm vai" ở mục 2.5 (bước 1-4). Vai chỉ có hiệu lực khi status approved và đã ghi vào process.md.
Hình (tùy chọn): không bắt buộc: định nghĩa năm phần là văn bản; chỉ thêm sơ đồ vị trí bước khi vai chen vào nhiều bước. Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: không có (RACI theo PMBOK).
Đầu vào: chương 2 (vai, RACI), docs/00-overview/process.md, bảng RACI hiện có. Độ dài: 40-60 dòng.
Lỗi hay gặp: (1) Vai không sở hữu tài liệu nào: đó chỉ là mục checklist của vai cũ. (2) "Giới hạn" để trống hoặc chung chung. (3) Cho vai quyết định câu hỏi kinh doanh. (4) Không có việc chạy thử và ngày rà ở retro.
-->

# Vai: <tên vai>   Ngày thêm: AAAA-MM-DD   ADR/quyết định: ADR-NNN
<!-- [Bắt buộc] Ví dụ: "Vai: Compliance   Ngày thêm: 2026-12-11   ADR/quyết định: ADR-012" -->

## Kiểm tra trước khi thêm
<!-- [Bắt buộc] Cần đủ ba câu trả lời. Thiếu một câu thì dừng: dùng một mục checklist của vai cũ. -->
| Câu hỏi | Trả lời |
|---|---|
| Tài liệu vai này sở hữu mà vai hiện có không sở hữu | Ví dụ: bảng đối chiếu quy định, hồ sơ chứng minh tuân thủ |
| Cổng vai này chặn (nêu tên cổng trong E.1) | Ví dụ: không cho SRS `approved` khi chưa đối chiếu quy định |
| Quyền khác biệt (được / bị cấm) | Ví dụ: được đọc dữ liệu kiểm toán; bị cấm sửa mã |

## Định nghĩa (năm phần)
<!-- [Bắt buộc] Mỗi phần đủ cụ thể để agent khác kiểm được. Mỗi phần một dòng hoặc danh sách ngắn. -->
- Mục tiêu (một câu): <Ví dụ: Đối chiếu từng REQ với quy định áp dụng và báo chỗ thiếu.>
- Tài liệu phải đọc trước: <file chỉ dẫn gốc, process.md, các mẫu của vai, ...>
- Đầu ra bắt buộc (file, mẫu, nơi lưu): <Ví dụ: regulation-map.md, mẫu <ID>, docs/01-business-analysis/>
- Giới hạn (không được làm): <Ví dụ: không tự diễn giải quy định, nêu CD- thay vì quyết; không viết mã>
- Công cụ được phép: <đọc / ghi tài liệu / chạy script; ghi rõ cái bị cấm, ví dụ không có quyền sửa src/>

## Gắn vào quy trình
<!-- [Bắt buộc] Điền mọi dòng; ghi "không có" nếu không áp dụng. -->
- Chen vào bước: <1-6 trong bảy bước, trước hoặc sau vai nào>
- Cổng cần vai duyệt: <Ví dụ: cổng 1, BA sang TA/Engineer, với REQ có quy định>
- Cột RACI thêm: <có/không; liệt kê các dòng vai là R, A hoặc C>
- Mẫu tài liệu thêm: <tên file thêm vào docs/templates/>
- Điều kiện nâng mức thêm: <Ví dụ: đụng dữ liệu bệnh nhân thì lên mức 2>

## Chạy thử và rà lại
<!-- [Bắt buộc] Chạy thử trên việc thật; kết luận ghi ở retro, không ghi trước. -->
- Việc chạy thử: <ID hạng mục backlog, ví dụ E2-04>
- Ngày rà ở retro: AAAA-MM-DD
- Kết luận: giữ / sửa / bỏ     Lý do: <sau retro>

## Hình / sơ đồ
<!-- [Tùy chọn] Lý do: không bắt buộc: định nghĩa năm phần là văn bản; chỉ thêm sơ đồ vị trí bước khi vai chen vào nhiều bước. File nguồn trong repo (SVG hoặc Mermaid), ảnh đã render, chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. luồng bảy bước với vai mới và các cổng vai duyệt](img/role-placement.svg)
- File nguồn: img/role-placement.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Cả ba câu "Kiểm tra trước khi thêm" có câu trả lời cụ thể.
- [ ] Năm phần định nghĩa đã điền; "Giới hạn" có ít nhất một điều cấm thật.
- [ ] Vai sở hữu ít nhất một tài liệu có tên và chặn ít nhất một cổng có tên.
- [ ] Đã thêm cột RACI và mẫu của vai, process.md có mục có ngày.
- [ ] Đã thêm điều kiện nâng mức, hoặc ghi "không có" kèm lý do.
- [ ] Có việc chạy thử và ngày rà ở retro.
- [ ] Stakeholder có quyền quyết định đã duyệt (status approved).
- [ ] Không còn "TBD"; việc chưa rõ là ID Q-.
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4 (nếu có hình).
