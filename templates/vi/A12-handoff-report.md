---
id: DOC-HANDOFF-E3-07-r1  # DOC-HANDOFF-<ID task>-r<N>
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Engineer
sources: SDP-NNN, kết quả lệnh ở mục 2-3 (đường dẫn file log), commit <hash>
links: SDP-NNN, E3-07, REQ-031, DEF-051 (vòng sửa)
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: cho Tester đủ bằng chứng và lệnh chép được để kiểm lại độc lập; Engineer KHÔNG tuyên bố đạt.
Người viết: Engineer. Người duyệt: không có (Tester là người kiểm, không phê duyệt báo cáo này). Tham vấn (C): Reviewer, PM.
Lưu tại: docs/08-implementation/reports/AAAA-MM-DD-handoff-<chủ đề>-r<N>.md (ví dụ 2026-12-11-handoff-reset-password-r1.md).
Tạo khi: kết thúc mỗi vòng cài đặt (r1, r2...). Cập nhật khi: không sửa báo cáo cũ; vòng mới là file mới.
Cổng: ③ Engineer -> Tester (ch.4.1, 4.4, E.1): nhánh riêng, test xanh cục bộ, lint sạch, báo cáo đủ các trường bằng chứng.
Chuẩn: không có.
Đầu vào: SDP-NNN, bộ test, DEF- của vòng trước (nếu có). Độ dài: 1-2 trang.
Anti-pattern: (1) viết "PASS", "hoàn thành", "đã đạt" (chỉ Tester được kết luận PASS); (2) báo "test xanh" mà không có lệnh, mã thoát và đường dẫn log; (3) sửa expected để test xanh thay vì ghi ở mục 4; (4) bỏ trống mục 5 hoặc giấu giới hạn.
Hình: không bắt buộc, nhưng thay đổi UI phải có ảnh chụp/log bằng chứng (ảnh màn hình trước/sau, không chứa dữ liệu nhạy cảm).
-->

# Bàn giao — <ID> r<N>
- Nhánh: <feature/...>   Commit: <hash đầy đủ>   SDP: SDP-NNN   Môi trường đã chạy: <OS, runtime, phiên bản, cấu hình>
- Bản build: khóa <key>   SHA-256 <...>   (chép từ `tools/build-once.sh build`; Tester lấy lại đúng bản này)
- Tuyên bố: tài liệu này mô tả việc đã làm và bằng chứng tự kiểm. Nó không phải kết luận PASS; chỉ Tester kết luận PASS/FAIL.

## 1. Đã làm (theo REQ/task)
<!-- [Required] Một dòng mỗi REQ/task trong SDP; trạng thái chỉ dùng: đã cài / cài một phần / chưa cài. -->
| REQ / task | Trạng thái | File / commit chính | Ghi chú |
|------------|------------|---------------------|---------|
| REQ-031 | đã cài | auth/reset.py, a1b2c3d | Ví dụ |

## 2. Cách build, chạy, kiểm (lệnh chép được)
<!-- [Required] Từ máy sạch: mỗi lệnh một dòng trong khối code, chạy được nguyên văn, không giả định biến môi trường chưa nêu. -->
```
<lệnh cài đặt>
tools/build-once.sh build
tools/build-once.sh run <lệnh chạy bộ test>
<lệnh lint/format>
```

## 3. Kết quả tự kiểm: số test, lint, benchmark — chưa phải xác nhận pass
<!-- [Required] Mỗi lệnh ở mục 2 một dòng bằng chứng. Chép nguyên số liệu, không diễn giải; nếu không chạy được ghi "không chạy" và lý do. -->
| Lệnh | Mã thoát | Kết quả thô (chạy/đạt/lỗi/bỏ qua) | File log | Thời điểm |
|------|----------|------------------------------------|----------|-----------|
| `<lệnh test>` | 0 | 120 / 120 / 0 / 0 | reports/logs/r1-test.txt | AAAA-MM-DD hh:mm |

## 4. Spec gap, mâu thuẫn (không tự sửa expected)
<!-- [Required] Ghi "Không có" nếu không. Mỗi điểm: ca/REQ liên quan, mâu thuẫn gì, đề xuất; không đổi expected, tạo Q- hoặc CD-. -->
| Ref | Mâu thuẫn / thiếu | Đề xuất | Q-/CD- |
|-----|-------------------|---------|--------|

## 5. Chưa làm, giới hạn đã biết, rủi ro, điểm Tester cần chú ý
<!-- [Required] Liệt kê mọi thứ chưa xong hoặc chưa chắc; không để trống. Mỗi dòng nêu ảnh hưởng và cách kiểm. -->
- Chưa làm: <REQ/task và lý do>
- Giới hạn đã biết: <...>
- Tester nên thử: <điều kiện biên, đồng thời, cấu hình>

## 6. Vòng sửa lỗi: DEF đã sửa và cách kiểm lại
<!-- [Optional cho r1; Required từ r2] Mỗi DEF-: nguyên nhân ngắn, commit sửa, lệnh/ca kiểm lại. Không tự đóng DEF; Tester đóng. -->
| DEF | Đã sửa bằng (commit) | Cách kiểm lại (lệnh/TC) |
|-----|----------------------|--------------------------|
| DEF-051 | b2c3d4e | `<lệnh>` / TC-120 |

## Hình / sơ đồ
<!-- [Optional] Không bắt buộc nếu không đổi UI; ghi "Không áp dụng: không đổi UI". Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 12.1. Ảnh chụp bằng chứng thay đổi UI (trước/sau)](img/handoff-evidence.svg)
- Nguồn: docs/<nhóm>/img/handoff-evidence.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Mục đầu ghi nhánh, commit đầy đủ, SDP và môi trường.
- [ ] Nhánh đã cập nhật theo nhánh chính; bản build đã cất vào kho và khóa build được ghi ở mục đầu.
- [ ] Danh mục mã (docs/02-architecture/code-map.md) khớp với phần công khai đã đổi, hoặc ghi "không đổi".
- [ ] Không có chữ "PASS" hay "hoàn thành" mang nghĩa kết luận ở bất kỳ đâu.
- [ ] Mọi lệnh ở mục 2 chạy được nguyên văn từ máy sạch.
- [ ] Mỗi kết quả ở mục 3 có lệnh, mã thoát, số liệu thô và đường dẫn log.
- [ ] Không có expected nào bị sửa; mâu thuẫn nằm ở mục 4 với Q-/CD-.
- [ ] Mục 5 không trống.
- [ ] Từ r2: mọi DEF- của vòng trước xuất hiện ở mục 6 kèm cách kiểm lại.
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
