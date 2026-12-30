---
id: DOC-PROCESS
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <quy trình stakeholder đã thống nhất ngày nào, chương 3, 4, 5 của sách, ISO/IEC/IEEE 29148 v.v.>
links: <DOC-CONTEXT, DOC-MASTER-PLAN, ADR-NNN cho vai đã thêm>
version: 0.1
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: chốt cách dự án vận hành (mô hình, mức, cổng, thư mục, ID, vai) để agent không phải đoán quy trình và PM thấy được chỗ còn thiếu.
Người viết: PM. Người duyệt: stakeholder có quyền quyết định. Người góp ý (C): BA, TA, Tester, Engineer.
Lưu tại: docs/00-overview/process.md (một file; tăng `version` mỗi lần thay đổi được duyệt).
Tạo khi: trước yêu cầu đầu tiên, cùng với AGENTS.md. Cập nhật khi: mô hình, cổng, điều kiện mức, thư mục, tiền tố ID hoặc vai đổi; bảng khoảng trống mỗi milestone.
Cổng: cần có trước khi hạng mục nào thành "Selected"; mọi cổng trong E.1 kiểm theo quy tắc ghi ở đây. Cần status approved.
Hình (bắt buộc): (1) sơ đồ luồng đường mặc định và bảy bước kèm vai và cổng, (2) sơ đồ chọn mức (điều kiện nâng mức tới mức 0/1/2, đường nhanh, đường mặc định hay đủ đội). Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: PMBOK (điều chỉnh quy trình); bảng khoảng trống theo mục 5.7.
Đầu vào: AGENTS.md, docs/00-overview/context.md, chương 2-5 và E.1 của sách. Độ dài: 90-125 dòng; điều chỉnh, không viết lại sách.
Lỗi hay gặp: (1) Chép sách mà không đổi tên vai, cổng, đường dẫn cho khớp dự án. (2) Bảng khoảng trống ghi mọi thứ là "Hiện có" mà không nêu file. (3) Thêm vai mà không ghi vào mục 8. (4) Cổng mô tả bằng cảm nhận ("trông ổn") thay vì điều kiện kiểm được.
-->

# Quy trình — <tên dự án>   version: 0.1

## 1. Mô hình vận hành
<!-- [Bắt buộc] Điền đủ mọi dòng; PM không được tự đoán (mục 3.2). -->
- Phát triển: <Scrum sprint 2 tuần | Kanban WIP=3 | theo milestone>; ưu tiên do <PO/chủ dự án> đặt.
- Lỗi và vận hành: <Kanban/SLA>; việc chặn chen ngay, báo <người>.
- Yêu cầu mới: PM phân loại, BA phân tích, vào backlog trạng thái "New"; chỉ làm hạng mục ở trạng thái "Selected".
- Chen việc giữa chu kỳ: <không bao giờ | chỉ việc chặn | qua PM + chủ dự án>.
- Nhịp làm việc: <planning/review/retro hoặc báo cáo tuần vào thứ X>.

## 2. Các mức quy trình
<!-- [Bắt buộc] Giữ ba mức và danh sách nâng mức; chỉnh con số (phút, dòng, file) theo dự án. -->
| Mức | Ví dụ | Điều kiện | Luồng | Tài liệu |
|---|---|---|---|---|
| 0 Sửa nhanh | Lỗi chính tả, cấu hình không đổi hành vi | Dưới 30 phút; không ảnh hưởng hành vi, bảo mật, dữ liệu, API | Engineer, Tester, PM merge | Phiếu A28 + 1 dòng backlog |
| 1 Việc nhỏ | Lỗi minor, chỉnh nhỏ | Nửa ngày; hành vi mô tả trong 1-3 câu | PM viết tiêu chí, Engineer viết test trước, Tester, PM merge | Phiếu A28 |
| 2 Tính năng, đường mặc định | Mọi việc còn lại | Cỡ M hoặc L, hoặc có điều kiện nâng mức | Một agent viết, một agent kiểm với ngữ cảnh sạch (mục 4.9) | Phiếu quyết định A24, spec ngắn, bàn giao A12, báo cáo kiểm thử A16 |
| 2 Tính năng, đủ đội | Đổi luồng thanh toán, đổi kiểu một cột đang dùng | Có điều kiện cần đủ đội bên dưới | Bảy bước (mục 4.1) | Bộ tài liệu đầy đủ theo vai |

Nâng lên mức 2 khi: đụng xác thực, phân quyền, thanh toán, dữ liệu cá nhân hoặc bí mật; đổi schema, migration, API, ABI hoặc định dạng lưu; đổi mặc định người dùng thấy hoặc cần stakeholder quyết; tiêu chí không viết được trong 1-3 câu; ước lượng vượt mức hoặc việc mức 0–1 FAIL lần hai.
Cần đủ đội khi (mục 4.8): đụng xác thực, phân quyền, thanh toán, dữ liệu cá nhân hoặc bí mật; đổi schema, API, ABI hoặc định dạng lưu theo cách phá tương thích hoặc khó đảo ngược; cần bằng chứng kiểm toán; dự án nhiều người, sống lâu, có quy ước nghiệp vụ riêng; điểm từ 9 trở lên (nếu dùng bảng điểm). Thay đổi chỉ thêm (cột cho phép rỗng, endpoint mới) đi đường mặc định. PM ghi lý do chọn đủ đội vào backlog.
Khi FAIL lặp lại (mục 4.5): lần hai thì nâng mức (mức 0–1) hoặc tách thành 2-3 việc rồi phân loại lại từng việc (mức 2); lần ba thì quay về tag `good/<ID>` gần nhất bằng nhánh mới và hỏi <người quyết>. PM gắn tag sau mỗi merge khi toàn bộ test xanh.
Đường nhanh (mức 0): <đường dẫn cho phép, số dòng và file tối đa, danh sách loại file cho phép>. Bảng điểm (mục 4.12): <có dùng / không dùng>.

## 3. Các bước và cổng
<!-- [Bắt buộc] Mỗi bước một dòng; mỗi cổng là điều kiện script hoặc người rà kiểm được. Điều chỉnh từ mục 4.1, 4.9 và E.1. -->
Đường mặc định (mục 4.9):
| # | Ai | Tạo ra | Cổng sang bước sau (kiểm được) |
|---|---|---|---|
| 1 | Agent viết | Phiếu quyết định, spec ngắn | Phiếu đã trả lời; spec `approved`, có tiêu chí chấp nhận |
| 2 | Agent kiểm, phiên 1 | Test chấp nhận trên nhánh tính năng | Test đỏ đúng chỗ, commit trước code |
| 3 | Agent viết | Code, unit test, báo cáo bàn giao | Test xanh cục bộ; giá trị kỳ vọng của test chấp nhận không đổi |
| 4 | Agent kiểm, phiên mới | Báo cáo kiểm thử | PASS: 0 blocker/major, báo cáo đã lưu |
| 5 | PM (phiên chính) | Merge, tag `good/<ID>` | CI xanh; toàn bộ test trên main xanh |

Đủ đội, bảy bước (mục 4.1):
| # | Vai | Tạo ra | Cổng sang bước sau (kiểm được) |
|---|---|---|---|
| 1 | BA | SRS, user story, RTM | SRS `approved`; mỗi REQ có tiêu chí chấp nhận |
| 4 | Tester | Báo cáo test | PASS: 0 blocker/major, báo cáo đã lưu |

Quy tắc: mọi thay đổi đi qua nhánh; chỉ PM merge; main luôn xanh; báo cáo ở `docs/<nhóm>/reports/` đặt tên `AAAA-MM-DD-<loại>-<chủ đề>.md`. Ngoại lệ quy tắc nhánh: <yêu cầu quyết định do stakeholder trả lời; cập nhật backlog do PM>.
Build (mục 4.13): mọi build và việc nặng chạy qua `tools/build-once.sh`, mỗi thời điểm một việc trên máy; Engineer `build` khi bàn giao, Tester `get`, PM `build` sau merge (dùng lại nếu mã không đổi). Lệnh build và đầu ra: `build-once.conf`. Thời gian chờ tối đa: <30 phút>.
Trần hằng tuần (mục 4.14): <80%> hạn mức tuần của tài khoản cho mọi dự án, do `usage-guard.py` thực thi; từ <75%> không giao việc cho agent mới hay agent cũ, trừ để kết thúc việc đang dở; từ <80%> agent đang chạy phải bàn giao rồi dừng. Việc bị chặn chuyển trạng thái Hoãn trong backlog. Chỉ <người quyết> được mở lại và duyệt thứ tự sau khi đặt lại hạn mức. Script tự đọc số thật; người đối chiếu với app: <ai, mỗi tuần>.

## 4. Bản đồ thư mục
<!-- [Bắt buộc] Mỗi loại tài liệu một chỗ cố định; ghi thư mục đã đổi tên hoặc thêm (ví dụ 07-<tùy chỉnh>). -->
| Thư mục | Tài liệu chính | Vai sở hữu | Mẫu |
|---|---|---|---|
| `docs/00-overview/` | context.md, process.md, thuật ngữ | PM | A30, A32 |
| `docs/04-planning/` | master-plan.md, backlog.md, sổ rủi ro | PM | A22, A23, A31 |

## 5. Tiền tố ID
<!-- [Bắt buộc] Giữ tiền tố của sách; không thêm tiền tố mới nếu chưa có quyết định ghi lại. -->
| Tiền tố | Ý nghĩa | Ví dụ |
|---|---|---|
| REQ- / RULE- / NFR- | Yêu cầu / quy tắc miền / yêu cầu phi chức năng | REQ-032 |
| CR- / CD- / ADR- | Yêu cầu thay đổi / quyết định của stakeholder / quyết định kiến trúc | CD-02 |
| DEF- / TC- / Q- / R / E1-05 | Lỗi / ca test / câu hỏi / rủi ro / task backlog | Q-03 |
| US- / SDP- / TM- / MIG- / RB- / DOC- | Story / đặc tả màn hình / mô hình đe dọa / migration / runbook / tài liệu khác | DOC-PROCESS |

## 6. Vai và RACI
<!-- [Bắt buộc] Chỉ các vai đang hoạt động; mỗi dòng có đúng một A. -->
| Hạng mục | PM | BA | Domain | Engineer | Tester |
|---|---|---|---|---|---|
| Yêu cầu thành spec | A | R | C | I | I |

## 7. Việc còn thiếu so với chuẩn
<!-- [Bắt buộc] Mỗi tài liệu chuẩn một dòng. "Hiện có" nêu file thật hoặc "Cần tạo" (đồng thời vào backlog). PM rà mỗi milestone. -->
| Tài liệu chuẩn | Hiện có | Khoảng trống | Hạng mục backlog |
|---|---|---|---|
| SRS (29148) | spec/requirements.md | Chưa đánh số; chưa có ID REQ | E0-03 |
| Ma trận truy vết | Cần tạo | Thiếu chiều REQ sang test | E0-04 |

## 8. Nhật ký vai đã thêm
<!-- [Bắt buộc nếu có thêm vai; nếu không ghi "không có"]. Mỗi vai một dòng, liên kết file A29. -->
| Ngày | Vai | Quyết định (ADR-) | File định nghĩa | Kết luận ở retro |
|---|---|---|---|---|
| AAAA-MM-DD | Compliance | ADR-012 | .claude/agents/compliance.md | giữ |

## Hình / sơ đồ
<!-- [Bắt buộc] Hai hình: luồng đường mặc định và bảy bước kèm cổng, và chọn mức/nâng mức. File nguồn trong repo (SVG hoặc Mermaid), đã render, có chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. Đường mặc định và bảy bước, vai và cổng](img/process-flow.svg)
- File nguồn: img/process-flow.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

![Hình 2. Chọn mức quy trình và đường nhanh](img/level-decision.svg)
- File nguồn: img/level-decision.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Mô hình vận hành, người đặt ưu tiên và quy tắc chen việc đã viết.
- [ ] Mức 0/1/2 có điều kiện và danh sách nâng mức đã chỉnh theo dự án.
- [ ] Mỗi cổng là điều kiện kiểm được, không phải ý kiến.
- [ ] Bản đồ thư mục và tiền tố ID khớp với những gì có trong repo.
- [ ] RACI có đúng một A mỗi dòng.
- [ ] Bảng khoảng trống nêu file thật hoặc "Cần tạo" kèm hạng mục backlog cho mọi tài liệu chuẩn.
- [ ] Vai đã thêm được ghi nhật ký, hoặc ghi "không có".
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4.
- [ ] Stakeholder đã duyệt (status approved); không còn "TBD".
