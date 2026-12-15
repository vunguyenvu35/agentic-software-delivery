---
id: DOC-NNN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: Designer
sources: hướng dẫn giao diện của nền tảng, WCAG 2.2 (SC 1.4.3, 1.4.11), thương hiệu do stakeholder cung cấp
links: docs/03-design/README.md, docs/03-design/screens/, REQ-, NFR-
version: 0.1
---

<!-- TEMPLATE GUIDE (xóa khối này khi điền xong)
Mục đích: một nguồn duy nhất cho màu, chữ, khoảng cách, bo góc, đổ bóng, chuyển động để mockup và mã dùng cùng giá trị.
Người viết (R): Designer. Người duyệt (A): PM; stakeholder duyệt màu thương hiệu. Tham vấn (C): Engineer, Tester.
Lưu tại: docs/03-design/design-tokens.md; script sinh mockup đọc cùng giá trị (docs/03-design/tools/).
Tạo khi: bắt đầu thiết kế giao diện. Cập nhật khi: đổi giá trị token (sửa file này và script, sinh lại mockup). Cổng: bước 1 Phân tích (ch.4); phải ở review trở lên trước khi Engineer dựng giao diện.
Chuẩn: WCAG 2.2 mức AA (chữ >= 4.5:1, chữ lớn và thành phần giao diện >= 3:1), hướng dẫn giao diện của nền tảng (ch.9.3).
Đầu vào: README thiết kế, thương hiệu, ch.9. Độ dài: 60-120 dòng.
Phản mẫu: (1) giá trị màu không có tỉ lệ tương phản đã tính; (2) chỉ có bản sáng; (3) token đặt tên theo giá trị ("blue-500") thay vì vai trò ("accent"); (4) màu là kênh duy nhất truyền trạng thái.
Hình (bắt buộc): ảnh bảng màu (sáng và tối) và ảnh thang chữ (bắt buộc). Quy tắc: sơ đồ là file trong repo, render và xem lại trước khi commit.
-->

# Design token — <sản phẩm>

## 1. Nguyên tắc
<!-- [Bắt buộc] 3-5 dòng: dùng màu hệ thống cho điều khiển; màu thương hiệu chỉ làm điểm nhấn; token đặt tên theo vai trò. -->

## 2. Màu (sáng và tối) và tương phản WCAG 2.2
<!-- [Bắt buộc] Mỗi token màu: giá trị sáng, tối, tỉ lệ so với nền tương ứng (tính bằng script, làm tròn 2 số), yêu cầu, kết quả. Yêu cầu: chữ thường 4.5, chữ lớn và thành phần giao diện 3.0. -->
| Token | Vai trò | Sáng | Tối | Tỉ lệ sáng (nền #FFFFFF) | Tỉ lệ tối (nền #0D1117) | Yêu cầu | Đạt? |
|---|---|---|---|---|---|---|---|
| text.primary | Chữ chính | #1F2328 | #E6EDF3 | 15.80 | 16.02 | 4.5 | Có |
| accent | Liên kết, nút chính | #0B57D0 | #8AB4F8 | 6.39 | 8.98 | 4.5 | Có |
| danger | Lỗi (kèm biểu tượng và chữ) | #B3261E | #F2B8B5 | 6.54 | 11.08 | 4.5 | Có |
| border.control | Viền ô nhập | #8C959F | #6E7781 | 3.04 | 4.16 | 3.0 | Có |

<!-- Ví dụ: các giá trị trên chỉ minh họa, thay bằng giá trị của dự án và tính lại. -->

## 3. Kiểu chữ
<!-- [Bắt buộc] Họ chữ (ưu tiên chữ hệ thống), thang cỡ, độ đậm, chiều cao dòng; đơn vị co giãn được. -->
| Token | Cỡ | Độ đậm | Chiều cao dòng | Dùng cho |
|---|---|---|---|---|
| type.body | 16 | 400 | 24 | Nội dung |

## 4. Khoảng cách
<!-- [Bắt buộc] Thang theo một bước cơ sở (ví dụ 4). -->
| Token | Giá trị | Dùng cho |
|---|---|---|
| space.2 | 8 | Khoảng cách giữa nhãn và ô nhập |

## 5. Bo góc
| Token | Giá trị | Dùng cho |
|---|---|---|
| radius.control | 8 | Nút, ô nhập |

## 6. Độ nổi (đổ bóng)
<!-- [Bắt buộc] Giá trị sáng và tối riêng; ở chế độ tối ưu tiên đổi màu nền thay vì bóng. -->
| Token | Sáng | Tối | Dùng cho |
|---|---|---|---|
| elevation.1 | 0 1 3 rgba(0,0,0,.2) | nền #161B22 | Thẻ |

## 7. Chuyển động
<!-- [Bắt buộc] Thời lượng, đường cong; phải có quy tắc giảm chuyển động (prefers-reduced-motion). -->
| Token | Giá trị | Dùng cho |
|---|---|---|
| motion.fast | 150 ms ease-out | Hover, bật tắt |

## 8. Thuật ngữ Dùng / Không dùng
| Dùng | Không dùng | Ghi chú |
|---|---|---|

## Hình / sơ đồ
<!-- [Bắt buộc] Mỗi hình là file trong repo (SVG/PNG, hoặc nguồn Mermaid kèm bản render), có chú thích, được nhắc trong văn bản; chữ trong ảnh đọc được ở khổ A4; nhãn khớp thuật ngữ và ID. Một khối mỗi hình. -->
![Hình <số>.1. Bảng màu sáng và tối](img/swatches.svg)
- Nguồn: `docs/03-design/img/swatches.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

![Hình <số>.2. Thang chữ](img/type-scale.svg)
- Nguồn: `docs/03-design/img/type-scale.mmd` (hoặc script sinh)
- Văn bản thay thế: <1-2 câu mô tả nội dung hình>

## Điều kiện hoàn thành
- [ ] Mọi token màu có giá trị sáng và tối.
- [ ] Mỗi tỉ lệ tương phản được tính bằng script, ghi lệnh tái tạo.
- [ ] Mọi dòng "Đạt?" là Có; dòng không đạt có CD-.
- [ ] Token đặt theo vai trò, không theo giá trị.
- [ ] Có quy tắc giảm chuyển động.
- [ ] Script mockup dùng cùng giá trị; sinh lại mockup sau khi đổi.
- [ ] Không nhúng chữ vào ảnh; màu không là kênh duy nhất báo trạng thái.
- [ ] Hình tồn tại dưới dạng file (SVG/PNG hoặc nguồn Mermaid kèm bản render), mỗi hình có chú thích, được nhắc trong văn bản, chữ đọc được ở khổ A4, nhãn khớp thuật ngữ và ID.
