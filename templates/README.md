# Templates / Mẫu tài liệu

Full, copy-ready templates for the documents in Appendix A. `vi/` is Vietnamese, `en/` is English; same file names and structure.
Bản mẫu đầy đủ cho các tài liệu ở Phụ lục A. `vi/` tiếng Việt, `en/` tiếng Anh; cùng tên file, cùng cấu trúc.

**Use / Cách dùng:** copy the folder into `docs/templates/`; for a new document copy one file to its path (see the register in Appendix A.0 and the `Save at` line in each file), fill it in, delete the `TEMPLATE GUIDE` comment block. / Sao thư mục vào `docs/templates/`; tạo tài liệu mới bằng cách sao một file tới đúng đường dẫn (xem sổ đăng ký ở Phụ lục A.0 và dòng `Lưu tại` trong từng file), điền nội dung, xóa khối `TEMPLATE GUIDE`.

Every file has: front matter (id, status, date, author-role, sources, links), a guide block, numbered sections with guidance, a `Figures` section (required figures are listed in the guide), and a Definition of Done.

Figures rule / Quy tắc hình: a figure is a file in the repo (SVG/PNG, or Mermaid source plus render), has a caption, is referred to in the text, is readable at A4, and holds no sensitive data. See book section 5.9.

`scripts/build-once.sh` + `build-once.conf`: one build at a time on a machine, reused from Engineer to Tester to PM (book section 4.13); check it with `scripts/test-build-once.sh`. / Mỗi thời điểm một build trên máy, dùng lại từ Engineer sang Tester rồi PM (mục 4.13); kiểm bằng `scripts/test-build-once.sh`.

`en/agents/`, `vi/agents/`: two agent definitions on a small model, `scribe` (decided records) and `test-runner` (chosen test commands); copy them into `.claude/agents/` (book section 4.11). / Hai định nghĩa agent dùng model nhỏ, `scribe` (ghi điều đã chốt) và `test-runner` (chạy lệnh test đã chọn); chép vào `.claude/agents/` (mục 4.11).

`scripts/usage-guard.py`: a weekly usage ceiling for every project on a machine, with a Claude Code hook that stops handing out work (book section 4.14); check it with `scripts/test-usage-guard.py`. / Trần sử dụng hằng tuần cho mọi dự án trên máy, kèm hook Claude Code chặn giao việc (mục 4.14); kiểm bằng `scripts/test-usage-guard.py`.

A01 (common front matter) is in Appendix A.1 of the book. / A01 (front-matter chung) nằm ở Phụ lục A.1 của sách.
