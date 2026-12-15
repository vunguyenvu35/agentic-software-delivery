---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Designer
sources: SRS mục <…>, US-, hướng dẫn giao diện của nền tảng, WCAG 2.2; không sao chép sản phẩm khác
links: REQ-, US-, E-, CD-, docs/03-design/mockups/<màn>.svg, docs/03-design/design-tokens.md
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: cho Engineer dựng đúng một màn hình và Tester viết ca test giao diện mà không phải hỏi lại.
Người viết (R): Designer. Người duyệt (A): PM; stakeholder quyết các CD- liên quan. Tham vấn (C): BA, Engineer, Tester.
Lưu tại: docs/03-design/screens/<màn>.md (tên màn viết thường, nối bằng dấu gạch, ví dụ reset-password.md).
Tạo khi: một REQ/US có giao diện mới hoặc đổi giao diện. Cập nhật khi: đổi mockup, nhãn, hành vi; mỗi thay đổi cập nhật mockup bằng script trước. Cổng: bước 1 Phân tích (ch.4) và cổng ① (SRS approved); đặc tả ở review trở lên trước khi Engineer dựng.
Chuẩn: hướng dẫn giao diện của nền tảng, WCAG 2.2 mức AA.
Đầu vào: SRS, US-, docs/03-design/README.md, design-tokens.md, bảng thuật ngữ Dùng/Không dùng, ch.9. Độ dài: 60-120 dòng.
Phản mẫu: (1) nhãn mô tả chung chung ("nút gửi") thay vì đúng chữ và khóa bản địa hóa; (2) chỉ vẽ trạng thái thành công; (3) màu là kênh duy nhất báo trạng thái; (4) bỏ trống trợ năng.
Hình (bắt buộc): ảnh mockup của mọi trạng thái (rỗng, đang tải, lỗi, thành công) và bố cục có chú thích (bắt buộc). Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# <Tên màn hình>   Mockup: <file>   REQ/US: <…>   Task: <E->

## 1. Mục đích và khi nào người dùng tới đây
<!-- [Bắt buộc] 2-3 câu: mục tiêu của người dùng, điểm vào (từ màn nào, sự kiện nào). -->
Ví dụ: Người dùng quên mật khẩu nhập email để nhận liên kết đặt lại; tới từ màn Đăng nhập.

## 2. Bố cục và thành phần
<!-- [Bắt buộc] Liệt kê theo thứ tự đọc; mỗi thành phần dùng điều khiển chuẩn của nền tảng. -->
| # | Thành phần | Loại điều khiển | Dữ liệu / nguồn | Bắt buộc? |
|---|---|---|---|---|
| 1 | Ô email | Ô nhập văn bản | Người dùng nhập | Có |

## 3. Nhãn và chữ
<!-- [Bắt buộc] Đúng từng chữ; mọi chuỗi qua khóa bản địa hóa; dùng thuật ngữ trong bảng "Dùng". -->
| Khóa | Chữ (vi) | Chữ (en) | Ghi chú |
|---|---|---|---|
| reset.email.label | Địa chỉ email | Email address | |

## 4. Trạng thái
<!-- [Bắt buộc] Đủ năm trạng thái; ghi "Không áp dụng" kèm lý do nếu không có. -->
| Trạng thái | Điều kiện | Hiển thị (khóa chữ) | Hành động còn lại |
|---|---|---|---|
| Rỗng | Chưa nhập | Nút Gửi bị tắt | Nhập email |
| Đang tải | Đang gửi | Nút Gửi có vòng quay | Không |
| Lỗi | Email sai định dạng | reset.email.error | Sửa và gửi lại |
| Thành công | Đã gửi thư | reset.sent | Quay lại Đăng nhập |
| Không có quyền | – | Không áp dụng: màn công khai | – |

## 5. Hành vi và điều hướng
<!-- [Bắt buộc] Mỗi hàng một sự kiện; kết quả kiểm được. Không hộp thoại chặn khi không cần. -->
| Sự kiện | Điều kiện | Kết quả | Đi tới |
|---|---|---|---|
| Nhấn Gửi | Email hợp lệ | Gọi API, hiện reset.sent | Màn Đăng nhập |

## 6. Trợ năng
<!-- [Bắt buộc] WCAG 2.2 AA: thứ tự tab, nhãn cho trình đọc màn hình, tương phản (giá trị trong design-tokens.md), cỡ chữ co giãn, vùng chạm. -->
- Thứ tự tab: 1 → 2 → ...
- Nhãn trình đọc màn hình: <điều khiển → nhãn>.
- Trạng thái lỗi có chữ và biểu tượng, không chỉ màu.

## 7. Sáng/tối, kích thước màn hình
<!-- [Bắt buộc] Mockup cho cả sáng và tối; các cỡ màn hình áp dụng và hành vi co giãn. -->

## 8. Điểm cần quyết
<!-- [Bắt buộc] Mỗi điểm một CD-; ghi "Không có" nếu không. Agent không tự quyết. -->
| CD | Câu hỏi | Phương án | Khuyến nghị |
|---|---|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Bố cục có chú thích](img/layout-annotated.svg)
- Nguồn: `docs/03-design/img/layout-annotated.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.2. Trạng thái rỗng](img/state-empty.svg)
- Nguồn: `docs/03-design/img/state-empty.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.3. Trạng thái đang tải](img/state-loading.svg)
- Nguồn: `docs/03-design/img/state-loading.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.4. Trạng thái lỗi](img/state-error.svg)
- Nguồn: `docs/03-design/img/state-error.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.5. Trạng thái thành công](img/state-success.svg)
- Nguồn: `docs/03-design/img/state-success.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Có mockup do script sinh, đường dẫn ghi ở dòng đầu.
- [ ] Mọi nhãn đúng chữ, có khóa bản địa hóa, khớp bảng thuật ngữ.
- [ ] Đủ năm trạng thái (hoặc ghi lý do không áp dụng).
- [ ] Mỗi sự kiện có kết quả kiểm được.
- [ ] Trợ năng có thứ tự tab, nhãn trình đọc, tương phản.
- [ ] Có bản sáng và tối.
- [ ] Không có "TBD"; điểm mở là CD-.
- [ ] Màn không hiển thị hay lưu dữ liệu nhạy cảm ngoài những gì data-model.md cho phép.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
