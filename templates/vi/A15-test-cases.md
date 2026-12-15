---
id: DOC-TESTCASES-NNN     # ví dụ: DOC-TESTCASES-RESET
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Tester
sources: SRS (REQ-, RULE-), domain expert, ISO/IEC/IEEE 29119-3
links: DOC-TESTPLAN-NNN, REQ-031, RULE-004
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: định nghĩa các ca test truy vết được tới REQ/RULE, là "hợp đồng" Engineer phải làm xanh (ch.7).
Người viết: Tester (+ domain expert cho golden). Người duyệt: PM. Tham vấn (C): BA, Engineer (chỉ bình luận, không sửa expected).
Lưu tại: docs/05-quality/test-cases/<nhóm>.md (một file bảng mỗi nhóm tính năng) hoặc test-cases/TC-<ID>.md cho ca phức tạp.
Tạo khi: sau SRS approved, trước khi viết mã (ch.7.3). Cập nhật khi: REQ đổi; ca mới thêm ở cuối, không đổi số TC- đã cấp; không sửa expected để cho test xanh.
Cổng: "tests before code" (ch.7.3), cổng ③ ③ qua test đã tồn tại; mỗi ca có Ref.
Chuẩn: ISO/IEC/IEEE 29119-3 (test case specification: objective, inputs, expected results, preconditions).
Đầu vào: SRS approved, bảng RULE, kế hoạch test. Độ dài: bảng, không giới hạn; mỗi ca <= 1 dòng.
Anti-pattern: (1) ca không có Ref; (2) expected mơ hồ ("hiển thị đúng"); (3) nhiều hành vi trong một ca; (4) expected suy từ mã thay vì từ spec.
Hình: không bắt buộc (tài liệu là bảng).
-->

# Đặc tả ca test — <nhóm tính năng>

| TC | Tiêu đề | Ref (REQ/RULE) | Tiền điều kiện | Bước / đầu vào | Kết quả mong đợi | Mức | Tự động |
|----|---------|----------------|----------------|----------------|------------------|-----|---------|
| TC-101 | Email chưa đăng ký | REQ-031 | Ở màn Quên mật khẩu | Nhập x@y.z, Gửi | Hiện thông báo chung, không lộ email có tồn tại | Chức năng | Có |

## Định nghĩa cột
| Cột | Ý nghĩa | Giá trị cho phép |
|-----|---------|------------------|
| TC | ID ca test, duy nhất, không dùng lại | `TC-` + số, tăng dần |
| Tiêu đề | Hành vi kiểm, 3-8 từ | văn bản ngắn |
| Ref | Truy vết tới yêu cầu | một hoặc nhiều `REQ-`/`RULE-`/`NFR-` (bắt buộc) |
| Tiền điều kiện | Trạng thái hệ thống/dữ liệu trước khi chạy | văn bản đo được; hoặc "Không" |
| Bước / đầu vào | Hành động hoặc dữ liệu vào, đủ để người khác chạy | văn bản, giá trị cụ thể |
| Kết quả mong đợi | Kết quả quan sát được, theo spec | giá trị/thông báo cụ thể, không dùng "đúng", "ổn" |
| Mức | Mức test (ch.7.2) | Golden / Unit / Property / Fuzz / Hiệu năng / Ma trận / Chức năng / Differential |
| Tự động | Có chạy tự động trong CI không | Có / Không (nếu Không, ghi lý do ở cột Tiêu đề hoặc ghi chú) |

## Hình / sơ đồ
<!-- [Optional] Chỉ thêm khi sơ đồ trạng thái giúp hiểu ca test; nếu không, ghi "Không áp dụng". Mỗi hình: file trong repo (SVG/PNG/Mermaid), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm. -->
![Hình 15.1. Sơ đồ trạng thái minh họa ca test](img/testcases-flow.svg)
- Nguồn: docs/<nhóm>/img/testcases-flow.svg (hoặc .mmd)   Alt: <mô tả bằng lời nội dung hình>

## Điều kiện hoàn thành
- [ ] Mỗi ca có TC- duy nhất và cột Ref không trống.
- [ ] Mỗi REQ/RULE trong phạm vi kế hoạch test có ít nhất một ca (kiểm bằng script hoặc bảng phủ).
- [ ] Expected là giá trị quan sát được, không có từ mơ hồ.
- [ ] Mỗi ca kiểm một hành vi.
- [ ] Ca không tự động có lý do.
- [ ] Expected suy từ spec/domain expert, có nguồn trong `sources`.
- [ ] Ca chưa xác nhận spec gắn Q- và đánh dấu "giả thuyết".
- [ ] Hình tồn tại dạng file, mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4, ảnh chụp không chứa dữ liệu nhạy cảm.
