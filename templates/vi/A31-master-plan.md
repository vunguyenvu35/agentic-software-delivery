---
id: DOC-MASTER-PLAN
status: draft             # draft / review / approved
date: AAAA-MM-DD
author-role: PM
sources: <DOC-CONTEXT, CR-, SRS, quyết định CD- của stakeholder, cơ sở ước lượng>
links: <DOC-CONTEXT, docs/04-planning/backlog.md, R1.., CD-, DOC-PROCESS>
version: 0.1
---

<!-- HƯỚNG DẪN MẪU (xóa khối này khi hoàn thành)
Mục đích: để stakeholder duyệt sẽ giao gì, khi nào, ai làm, tốn bao nhiêu, và để PM kiểm soát thay đổi phạm vi so với đường cơ sở đã ghi.
Người viết: PM. Người duyệt: stakeholder có quyền quyết định. Người góp ý (C): BA, TA, Tester, Engineer.
Lưu tại: docs/04-planning/master-plan.md (một file; tăng `version` mỗi lần thay đổi được duyệt).
Tạo khi: sau khi DOC-CONTEXT được duyệt và trước milestone đầu tiên. Cập nhật khi: phạm vi, ngày milestone, ngân sách hoặc thứ tự cắt đổi; luôn thêm một dòng ở mục 2 trước. Rà ở mỗi milestone.
Cổng: cần có trước khi hạng mục thành "Selected" (mục 3.2); tiêu chí xong của milestone được kiểm ở cổng 5 (PM vào main). Cần status approved.
Hình (bắt buộc): dòng thời gian milestone (Gantt) có đệm và điểm cắt + đồ thị phụ thuộc giữa milestone/gói công việc. Sơ đồ là file SVG hoặc Mermaid trong repo, được render và kiểm trước khi commit.
Chuẩn: PMBOK (quản lý lịch, phạm vi, nguồn lực, rủi ro).
Đầu vào: docs/00-overview/context.md, process.md, các CR, SRS nếu đã có, số liệu token và thời gian của các việc trước. Độ dài: 70-110 dòng; chi tiết task nằm ở backlog.md, không ở đây.
Lỗi hay gặp: (1) Ước lượng một điểm, không có đệm hay giả định. (2) Milestone ghi "xong khi sẵn sàng" thay vì tiêu chí đo được. (3) Đổi ngày mà không thêm dòng vào nhật ký thay đổi lịch. (4) Không có danh sách "không bao giờ cắt" hoặc không có mục Won't.
-->

# Kế hoạch tổng — <tên dự án>   version: 0.1

## 1. Tầm nhìn và chỉ số thành công đo được
<!-- [Bắt buộc] Chép mục tiêu thành một câu và liên kết các ID SC- từ DOC-CONTEXT; không tự đặt chỉ tiêu mới. -->

## 2. Nhật ký thay đổi lịch
<!-- [Bắt buộc] Dòng mới nhất ở trên cùng. Không đổi lịch nếu chưa có dòng ở đây. -->
| Ngày | Thay đổi | Lý do |
|---|---|---|
| AAAA-MM-DD | Tạo đường cơ sở | <tên> duyệt |

## 3. Phạm vi theo mức cam kết (MoSCoW)
<!-- [Bắt buộc] Mỗi mục trỏ tới REQ- hoặc CR-. Mục Won't cần lý do. -->
| Mức | Mục | REQ/CR | Lý do hoặc ghi chú |
|---|---|---|---|
| Must | Đặt lại mật khẩu qua email | REQ-032 | Không có thì không phát hành |
| Won't | Đặt lại qua SMS | CR-015 | Ngoài phạm vi bản 1.0; Q-03 |

## 4. Milestone và tiêu chí xong
<!-- [Bắt buộc] Mỗi milestone có khoảng ngày, tiêu chí "xong khi" đo được và cổng kiểm. -->
| MS | Tên | Ngày mục tiêu | Xong khi (đo được) | Phụ thuộc |
|---|---|---|---|---|
| M1 | Luồng lõi | AAAA-MM-DD | Mọi REQ Must nhóm A có báo cáo test PASS | không |

## 5. Cấu trúc phân rã công việc (WBS) và phụ thuộc
<!-- [Bắt buộc] Từ epic xuống gói công việc, mỗi gói có vai phụ trách. Dòng task chi tiết ở backlog.md (dạng E1-05). -->
| WBS | Gói công việc | Vai | Milestone | Phụ thuộc |
|---|---|---|---|---|
| 1.1 | Phân tích luồng đặt lại (SRS mục 3) | BA | M1 | CD-02 |

## 6. Ước lượng và đệm
<!-- [Bắt buộc] Ba điểm cho mỗi milestone; cam kết = cơ sở + đệm. Nêu giả định. -->
| MS | Lạc quan | Cơ sở | Bi quan | Đệm | Rủi ro ước lượng |
|---|---|---|---|---|---|
| M1 | 3 tuần | 4 | 6 | 1 | Trường hợp đặc biệt chưa rõ |

Giả định: <Ví dụ: 1 lập trình viên khoảng 30 giờ/tuần; agent soạn spec và test, lập trình viên rà.>

## 7. Kế hoạch nguồn lực và vai trò
<!-- [Bắt buộc] Vai nào hoạt động, ai giám sát, từ milestone nào. Liên kết RACI trong process.md. -->
| Vai | Agent/người | Hoạt động từ | Tải | Ghi chú |
|---|---|---|---|---|
| Engineer | agent + người rà <tên> | M1 | cao | Một nhánh mỗi hạng mục |

## 8. Ngân sách token và thời gian
<!-- [Bắt buộc] Ngân sách theo mức (mục 4.11): khoảng gấp đôi trung vị của các việc trước; khi chưa có dữ liệu thì ghi "giả thuyết" kèm ID Q-. -->
| Hạng mục | Ngân sách | Cơ sở | Thực tế (cập nhật hằng tuần) |
|---|---|---|---|
| Việc mức 0, token | <số> | giả thuyết, Q-05 | |
| Tính năng mức 2, token | <số> | | |
| Giờ người rà mỗi milestone | <giờ> | | |

## 9. Chiến lược chất lượng, NFR và cổng phát hành
<!-- [Bắt buộc] Liên kết các ID NFR-, DoR và DoD (mục 7.4), và cổng phát hành áp dụng. -->

## 10. Thứ tự cắt và danh sách không bao giờ cắt
<!-- [Bắt buộc] Thỏa thuận từ bây giờ, không phải lúc bị ép. -->
1. Mục Should chuyển sang bản sau. 2. <lần cắt kế>. Không bao giờ cắt: test, bảo mật, bước pháp lý bắt buộc.

## 11. Rủi ro
<!-- [Bắt buộc] Chỉ trỏ tới: docs/04-planning/risk-register.md (R1, R2...). Nêu 3 rủi ro hàng đầu theo ID. -->

## 12. Câu hỏi mở và việc cần stakeholder quyết
<!-- [Bắt buộc] ID Q- và CD- kèm hạn và milestone bị chặn. -->

## Hình / sơ đồ
<!-- [Bắt buộc] File nguồn trong repo (SVG hoặc Mermaid), ảnh đã render, chú thích, được nhắc trong văn bản, đọc được ở khổ A4. -->
![Hình 1. dòng thời gian milestone có đệm, và đồ thị phụ thuộc](img/milestone-timeline.svg)
- File nguồn: img/milestone-timeline.mmd (hoặc .svg)
- Văn bản thay thế: <một câu mô tả hình thể hiện gì>

## Điều kiện hoàn thành
- [ ] Mỗi mục Must trỏ tới ID REQ- hoặc CR-; mục Won't có lý do.
- [ ] Mỗi milestone có tiêu chí "xong khi" đo được và ngày mục tiêu.
- [ ] Ước lượng ba điểm, có đệm và giả định viết rõ.
- [ ] Phụ thuộc được liệt kê và không có vòng lặp.
- [ ] Có ngân sách token và thời gian; giá trị chưa đo là giả thuyết kèm ID Q-.
- [ ] Đã viết thứ tự cắt và danh sách không bao giờ cắt.
- [ ] Đã liên kết sổ rủi ro và nhật ký thay đổi lịch có dòng đường cơ sở.
- [ ] Stakeholder đã duyệt (status approved); không còn "TBD".
- [ ] Hình tồn tại dưới dạng file (nguồn SVG hoặc Mermaid + bản render), có chú thích, được nhắc trong văn bản, đọc được ở khổ A4.
