---
id: DOC-COMPETITIVE-ANALYSIS
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: BA
sources: tài liệu công khai <URL, ngày truy cập>, quan sát hộp đen <E-ID>, buổi họp stakeholder <ngày>
links: CR-NNN, REQ-NNN, Q-NNN
---
<!-- HƯỚNG DẪN MẪU (TEMPLATE GUIDE; xóa khối này khi hoàn thành)
Mục đích: so sánh sản phẩm của ta với các lựa chọn có tên dựa trên hành vi quan sát được, để hỗ trợ quyết định phạm vi và ưu tiên.
Người viết (Owner): BA. Người duyệt (Approver): Stakeholder (product owner). Người góp ý (Reviewers, C): PM, Designer, Chuyên gia miền.
Lưu tại: docs/01-business-analysis/competitive-analysis.md
Tạo khi: CR hỏi "người khác làm gì" hoặc trước khi định phạm vi một mảng tính năng mới (bước 1). Cập nhật khi: sản phẩm so sánh ra thay đổi lớn hoặc phạm vi đổi.
Cổng: không bắt buộc; làm nguồn cho phát biểu REQ- ở cổng (1). Nhật ký pháp lý phải cập nhật trước cổng (5).
Tiêu chuẩn: không (phương pháp quan sát theo mục 3.7 của sách). Ranh giới clean-room: mục 3.6 của sách.
Đầu vào: CR-, SRS nháp, CLEANROOM-LOG. Độ dài: 2-4 trang.
Lỗi thường gặp: chép văn bản, ảnh chụp, code hay câu chữ của sản phẩm có giấy phép; dịch ngược; tính năng liệt kê
không nguồn và không ngày truy cập; ý kiến viết như sự kiện; tự quyết ưu tiên (đó là việc của CD-).
Hình (bắt buộc): biểu đồ ma trận so sánh tính năng và biểu đồ định vị (hai trục theo tiêu chí của ta). File Mermaid/SVG; dựng từ dữ liệu mục 3, không chép đồ họa của hãng.
-->
# Phân tích đối thủ: <thị trường/mảng tính năng>

## 1. Phạm vi và ranh giới pháp lý
<!-- [Bắt buộc] Quy tắc clean-room, ngắn gọn. -->
- Câu hỏi phân tích này trả lời: <một câu>
- Được phép: tài liệu công khai, hành vi người dùng nhìn thấy, đầu vào/đầu ra ghi lại bằng công cụ của ta.
- Không được phép: chép code có giấy phép, tài sản giao diện, văn bản; dịch ngược; đọc mã nguồn sản phẩm có giấy phép (chỉ BA/chuyên gia miền được đọc nguồn tham chiếu, và chỉ để viết ghi chú bằng ngôn ngữ thường).
- Mọi lần đọc ghi trong: spec/CLEANROOM-LOG.md (mã mục: <danh sách>)

## 2. Các sản phẩm được so sánh
<!-- [Bắt buộc] 2-6 sản phẩm. -->
| Sản phẩm | Phiên bản / ngày quan sát | Loại (trực tiếp / gián tiếp / mã nguồn mở) | Giấy phép | Cách quan sát (tài liệu / hộp đen) |
|---|---|---|---|---|
| Sản phẩm A | 4.2, 2026-03-01 | trực tiếp | độc quyền | hộp đen |

## 3. So sánh tính năng và hành vi
<!-- [Bắt buộc] Mỗi năng lực một dòng, bằng lời của ta. Giá trị ô: có / một phần / không / chưa rõ (giả thuyết) + ghi chú ngắn. Mỗi ô có E- hoặc nguồn. -->
| Năng lực | Của ta | Sản phẩm A | Sản phẩm B | Nguồn (E-ID / URL + ngày) | Ghi chú |
|---|---|---|---|---|---|
| Đặt lại mật khẩu qua email | dự kiến | có, liên kết hiệu lực 1 giờ | một phần | E-021 | thời hạn liên kết quan sát được |

## 4. Điểm mạnh, điểm yếu, khoảng trống
<!-- [Bắt buộc] 3-8 gạch đầu dòng, mỗi dòng gắn với một dòng ở mục 3. Viết như quan sát, không phải ý kiến. -->

## 5. Hệ quả cho phạm vi của ta
<!-- [Bắt buộc] Chỉ là đề xuất. Mỗi dòng: REQ hoặc thay đổi đề xuất, lý do, mức tin cậy. Quyết định ưu tiên đi vào CD-. -->
| Đề xuất | Lý do (dòng ở mục 3) | Mức tin cậy (quan sát / giả thuyết) | Mã Q- / CD- |
|---|---|---|---|

## 6. Câu hỏi mở
<!-- [Bắt buộc] Mục chưa kiểm chứng là giả thuyết kèm mã Q-. -->

## Hình / sơ đồ
<!-- [Bắt buộc] Sơ đồ là file trong repo (SVG hoặc nguồn Mermaid + bản dựng), kiểm tra trước khi commit. Mỗi hình một khối; xóa khối không dùng. -->

![Hình 4.1. Ma trận so sánh tính năng](img/competitive-matrix.svg)
- File nguồn: docs/img/competitive-matrix.mmd hoặc .svg
- Văn bản thay thế: Năng lực theo sản phẩm: có/một phần/không

![Hình 4.2. Biểu đồ định vị](img/competitive-positioning.svg)
- File nguồn: docs/img/competitive-positioning.mmd hoặc .svg
- Văn bản thay thế: Các sản phẩm đặt trên hai trục <trục X> và <trục Y>

## Điều kiện hoàn thành
- [ ] Mỗi sản phẩm có phiên bản/ngày, giấy phép và cách quan sát
- [ ] Mỗi ô so sánh có nguồn hoặc ghi chưa rõ (giả thuyết) kèm mã Q-
- [ ] Không chép văn bản, code, ảnh chụp hay tài sản từ sản phẩm có giấy phép
- [ ] Mọi lần đọc tài liệu tham chiếu có trong nhật ký clean-room
- [ ] Mục 5 chỉ có đề xuất; quyết định ưu tiên là mã CD-
- [ ] PM đã xem ranh giới pháp lý trước khi chuyển status `approved`
- [ ] Các hình bắt buộc tồn tại dưới dạng file (SVG hoặc nguồn Mermaid + bản dựng), mỗi hình có chú thích, được nhắc trong văn bản, đọc được ở khổ A4
