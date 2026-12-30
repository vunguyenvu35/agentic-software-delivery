# Áp dụng nhanh nhất vào một repo thật

Phụ lục D (Day-one checklist) liệt kê đầy đủ mọi việc cần làm. File này chỉ trả lời một câu: **ít file nhất để bắt đầu là bao nhiêu, và theo thứ tự nào** — dùng đúng 40 mẫu đã có sẵn trong `templates/vi/` (hoặc `templates/en/`), không viết lại gì mới.

## Tầng 0 — trước khi có việc đầu tiên (6 file)

```bash
mkdir -p docs/00-overview docs/04-planning docs/templates
cp templates/vi/A32-process.md    docs/00-overview/process.md
cp templates/vi/A30-project-context.md docs/00-overview/context.md
cp templates/vi/A22-backlog.md    docs/04-planning/backlog.md
cp templates/vi/A28-small-work.md docs/templates/
cp templates/vi/A24-decision-request.md docs/templates/
```

Rồi tự viết `AGENTS.md` ở gốc repo theo khung ở Phụ lục C.1 (sách, `book/content.md`) — đây là file duy nhất không có sẵn mẫu `.md` vì nó phụ thuộc công cụ agent bạn dùng.

Điền `process.md` và `context.md` (xóa khối hướng dẫn trong mỗi file sau khi điền — đã có sẵn trong mẫu). Sáu file này đủ cho "Năm điều không bỏ, kể cả ở mức 0" (mục 4.8), chỗ để backlog sống, và phiếu quyết định mà đường mặc định cần (mục 4.9).

**Dừng ở đây nếu**: dự án nhỏ, một người, hoặc đang thử nghiệm — xem đường mặc định (mục 4.9; cũng là đường cho phần lớn tính năng): sáu file trên là đủ chạy với một agent viết và một agent kiểm, không cần cả bộ vai. Câu giao việc mẫu ở B.17.

## Tầng 1 — việc đầu tiên

**Nếu là việc mức 0/1 (sửa nhỏ)**: không cần thêm gì — `A28-small-work.md` đã gộp đủ yêu cầu, tiêu chí, bàn giao, kết quả kiểm trong một file.

**Nếu là việc mức 2 (tính năng)**: thêm đúng các mẫu việc đó cần chạm tới, không copy cả 40 file:

```bash
mkdir -p docs/01-business-analysis docs/05-quality docs/08-implementation
cp templates/vi/A03-srs.md            docs/01-business-analysis/   # đường mặc định: chỉ điền phần cần, làm spec ngắn
cp templates/vi/A12-handoff-report.md docs/08-implementation/
cp templates/vi/A16-test-report.md    docs/05-quality/
cp templates/vi/A17-defect-report.md  docs/05-quality/
```

Chỉ thêm `A07-sad.md` + `A08-adr.md` nếu việc đổi kiến trúc (mục 4.2 — không thì bỏ qua bước TA). Việc đi đường mặc định hay đủ đội: xem "Khi nào cần đủ đội" (mục 4.8).

**Nếu nhiều vai chạy trên cùng một máy**: thêm khóa build để máy không quá tải, và để Tester, PM dùng lại bản build của Engineer (mục 4.13):

```bash
mkdir -p tools
cp templates/scripts/build-once.sh   tools/
cp templates/scripts/build-once.conf .     # sửa lệnh build và thư mục đầu ra
```

**Nếu nhiều dự án dùng chung một tài khoản**: đặt trần hằng tuần, cài một lần cho mỗi máy (mục 4.14):

```bash
mkdir -p ~/.claude/usage-guard
cp templates/scripts/usage-guard.py ~/.claude/usage-guard/
~/.claude/usage-guard/usage-guard.py status   # tự đọc số Weekly; phải khớp với app
```

Rồi khai báo hook trong `~/.claude/settings.json` theo Phụ lục C.3 (bản dựng cho Claude Code; nguyên tắc ở mục 4.14).

## Tầng 2 — mở cổng CI (ít tốn công nhất)

Quy tắc test theo scope (mục 4.7, 4.11) cần một dòng CI, không cần hạ tầng riêng. Ý tưởng tối thiểu:

```yaml
# .github/workflows/ci.yml (rút gọn)
on: [push, pull_request]
jobs:
  scoped:        # mọi push: chỉ test phần đã đổi
    run: <lệnh test của bạn> --changed-only  # hoặc lọc theo đường dẫn diff
  full-before-merge:   # chỉ chạy khi PR sẵn sàng merge
    if: github.event.pull_request.merged == false && github.base_ref == 'main'
    run: <lệnh test của bạn>   # toàn bộ suite, đây là cổng thật
```

Công cụ test nào có chế độ "chỉ chạy test liên quan đến file đã đổi" (watch/affected mode) thì dùng luôn, không cần tự viết logic lọc.

## Những gì KHÔNG cần ngày đầu

31 mẫu còn lại trong `templates/vi/` (threat-model, migration, SLO, capacity-plan, runbook, retro...) là cho Chương 14–21 (mở rộng lên SaaS, vận hành, bảo mật) — copy khi tới lúc cần, không phải trước. Copy cả thư mục `templates/` vào `docs/templates/` chỉ khi dự án đã đủ lớn để cần tra cứu nhanh; trước đó 6 file ở Tầng 0 là đủ để chạy việc đầu tiên.

## Đo xem có đáng không

Sau khi chạy vài việc, điền cột "Token" trong `backlog.md` (đã có sẵn cột này) và dùng `book/sim/token_simulation.py` để so với số ước lượng — xem `book/sim/README.md`.
