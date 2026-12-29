#!/usr/bin/env python3
"""Generate book figures (SVG + PNG) in Vietnamese and English."""
import os, subprocess
from xml.sax.saxutils import escape

INK = "#1d1d1f"; GRAY = "#55595f"; LINE = "#7a7f87"; BORDER = "#c9ccd1"
BLUE = "#2459C7"; BLUE_L = "#EEF3FD"; ORANGE = "#C2410C"; ORANGE_L = "#FDF1EA"
GREEN = "#1F7A4D"; GREEN_L = "#EAF6EF"; RED = "#B42318"; BG = "#ffffff"; SOFT = "#F4F5F7"
FONT = "Liberation Sans, Arial, sans-serif"
MONO = "Liberation Mono, Courier New, monospace"

class S:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, []
    def add(self, s): self.p.append(s)
    def text(self, x, y, s, size=12, weight=400, color=INK, anchor="start", font=FONT, italic=False):
        st = ' font-style="italic"' if italic else ''
        self.add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{st}>{escape(s)}</text>')
    def lines(self, x, y, items, size=12, lh=None, anchor="start", color=INK, first_bold=False, font=FONT, first_color=None):
        lh = lh or size * 1.35
        for i, s in enumerate(items):
            w = 700 if (first_bold and i == 0) else 400
            c = (first_color or color) if i == 0 else color
            self.text(x, y + i * lh, s, size, w, c, anchor, font)
    def rect(self, x, y, w, h, fill=BG, stroke=BORDER, sw=1.2, rx=8, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ''
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def box(self, x, y, w, h, items, fill=BG, stroke=BORDER, size=12, sw=1.2, dash=False, first_color=None, center=True, lh=None):
        self.rect(x, y, w, h, fill, stroke, sw, dash=dash)
        lh = lh or size * 1.35
        n = len(items); y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.35
        if center:
            self.lines(x + w / 2, y0, items, size, lh, "middle", first_bold=True, first_color=first_color)
        else:
            self.lines(x + 12, y0, items, size, lh, "start", first_bold=True, first_color=first_color)
    def arrow(self, x1, y1, x2, y2, color=LINE, dash=False, sw=1.5):
        d = ' stroke-dasharray="5 4"' if dash else ''
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" marker-end="url(#a{color[1:]})"{d}/>')
    def path(self, d, color=LINE, dash=False, sw=1.5, arrow=True):
        da = ' stroke-dasharray="5 4"' if dash else ''
        m = f' marker-end="url(#a{color[1:]})"' if arrow else ''
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{m}{da}/>')
    def circle(self, x, y, r, fill, stroke="none", sw=0):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def num(self, x, y, n, fill=BLUE, r=11, size=12):
        self.circle(x, y, r, fill); self.text(x, y + size * 0.36, str(n), size, 700, "#ffffff", "middle")
    def poly(self, pts, fill, stroke=BORDER, sw=1.2):
        self.add(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def chip(self, x, y, w, label, color, size=11, h=20):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{color}"/>')
        self.text(x + w / 2, y + h / 2 + size * 0.36, label, size, 700, "#ffffff", "middle")
    def svg(self):
        colors = {LINE, BLUE, ORANGE, GREEN, RED, GRAY}
        defs = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in colors)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w*2}" height="{self.h*2}">'
                f'<rect width="{self.w}" height="{self.h}" fill="{BG}"/><defs>{defs}</defs>' + "".join(self.p) + '</svg>')

def T(vi, en): return {"vi": vi, "en": en}

# ---------------------------------------------------------------- F1 team
def fig_team(L):
    s = S(760, 452)
    s.box(220, 16, 320, 58, [T("Stakeholder", "Stakeholder")[L], T("Yêu cầu · quyết nghiệp vụ · nghiệm thu", "Requests · business decisions · acceptance")[L]], fill=SOFT, size=12)
    s.box(210, 126, 340, 62, [T("Phiên chính (điều phối)", "Main session (coordinator)")[L], T("Giao việc · kiểm cổng · không làm thay", "Delegates · checks gates · never does the work")[L]], fill=BLUE_L, stroke=BLUE, sw=1.8, size=12, first_color=BLUE)
    s.arrow(370, 74, 370, 124, BLUE); s.arrow(390, 126, 390, 76, GRAY, dash=True)
    s.text(362, 104, T("CR, quyết định", "CRs, decisions")[L], 10.5, 400, GRAY, "end")
    s.text(398, 104, T("phiếu CD, báo cáo", "decision requests, reports")[L], 10.5, 400, GRAY)
    roles = [
        ("PM", T("Kế hoạch, backlog", "Plan, backlog"), T("Không: chốt phạm vi", "Not: settle scope")),
        ("BA", T("SRS, user story", "SRS, user stories"), T("Không: viết code", "Not: write code")),
        (T("Chuyên gia", "Domain")[L], T("Quy tắc có ID", "Rules with IDs"), T("Không: quyết thay", "Not: decide for you")),
        ("TA", T("SAD, ADR", "SAD, ADRs"), T("Không: đổi API ngầm", "Not: skip ADRs")),
        ("Engineer", T("Mã, bàn giao", "Code, handoff"), T("Không: tự báo xong", "Not: declare done")),
        ("Tester", T("Test, báo cáo", "Tests, reports"), T("Không: sửa code", "Not: edit code")),
        ("Designer", T("Mockup, token", "Mockups, tokens"), T("Không: chép UI", "Not: copy UIs")),
    ]
    bw, gap, x0, y0 = 98, 5.33, 20, 250
    for i, (r, o, n) in enumerate(roles):
        x = x0 + i * (bw + gap)
        hl = r == "Tester"
        s.rect(x, y0, bw, 86, BLUE_L if hl else BG, BLUE if hl else BORDER, 1.8 if hl else 1.2)
        s.text(x + bw / 2, y0 + 24, r, 12.5, 700, BLUE if hl else INK, "middle")
        s.text(x + bw / 2, y0 + 46, o[L], 10.5, 400, INK, "middle")
        s.text(x + bw / 2, y0 + 68, n[L], 9.8, 400, ORANGE, "middle")
        s.arrow(380, 188, x + bw / 2, y0 - 2, LINE)
        s.path(f"M{x+bw/2-10} {y0+88} L{x+bw/2-10} {y0+128}", LINE)
        s.path(f"M{x+bw/2+10} {y0+128} L{x+bw/2+10} {y0+88}", LINE)
    s.rect(20, 380, 720, 52, SOFT, BORDER)
    s.text(380, 402, T("Repo = bộ nhớ chung:  docs/  ·  spec/  ·  src/", "The repository is the shared memory:  docs/  ·  spec/  ·  src/")[L], 13, 700, INK, "middle")
    s.text(380, 421, T("Mọi vai đọc và ghi file; agent mới đọc file là hiểu dự án, không cần lịch sử chat", "Every role reads and writes files; a new agent understands the project from files, not chat history")[L], 11, 400, GRAY, "middle")
    return s

# ---------------------------------------------------------------- F2 docs tree
def fig_docs(L):
    rows = [
        ("00-overview/", T("tóm tắt dự án, quy trình, thuật ngữ", "project summary, process, glossary"), [("PM", BLUE)]),
        ("01-business-analysis/", T("CR, SRS, user story, truy vết", "CRs, SRS, user stories, traceability"), [("BA", "#0F766E"), (T("Chuyên gia", "Domain")[L], "#0F766E")]),
        ("02-architecture/", T("SAD, ADR, giao diện, sơ đồ", "SAD, ADRs, interfaces, diagrams"), [("TA", "#6D28D9")]),
        ("03-design/", T("token, mockup, đặc tả màn hình", "tokens, mockups, screen specs"), [("Designer", "#BE185D")]),
        ("04-planning/", T("kế hoạch tổng, backlog, WBS, rủi ro", "master plan, backlog, WBS, risks"), [("PM", BLUE)]),
        ("05-quality/", T("kế hoạch test, ca test, reports/", "test plans, test cases, reports/"), [("Tester", ORANGE)]),
        ("06-governance/", T("phiếu quyết định, retro, phát hành", "decision requests, retros, releases"), [("PM", BLUE), ("Stakeholder", GRAY)]),
        ("07-<…>/", T("thư mục riêng của dự án", "project-specific folder"), [(T("Dự án", "Project")[L], "#8A8F98")]),
        ("08-implementation/", T("kế hoạch cài đặt, reports/ bàn giao", "implementation plans, handoff reports/"), [("Engineer", GREEN), ("Reviewer", GREEN)]),
        ("09-user-guide/", T("hướng dẫn sử dụng", "user guide"), [("BA", "#0F766E"), ("Designer", "#BE185D")]),
        ("10-operations/", T("runbook, postmortem, SLO", "runbooks, postmortems, SLOs"), [("SRE", "#334155")]),
        ("templates/", T("mẫu tài liệu (Phụ lục A)", "document templates (Appendix A)"), [(T("Dùng chung", "Shared")[L], "#8A8F98")]),
        ("dist/", T("bản xuất PDF, docx, slide", "exported PDF, docx, slides"), [(T("Bản xuất", "Exports")[L], "#8A8F98")]),
    ]
    rh = 27; top = 52
    s = S(760, top + len(rows) * rh + 34)
    s.text(20, 26, "docs/", 15, 700, INK, font=MONO)
    s.text(740, 26, T("Thư mục → tài liệu → vai sở hữu", "Folder → documents → owning role")[L], 11.5, 400, GRAY, "end")
    s.add(f'<line x1="30" y1="36" x2="30" y2="{top + (len(rows)-1)*rh + 8}" stroke="{BORDER}" stroke-width="1.4"/>')
    for i, (f, d, chips) in enumerate(rows):
        y = top + i * rh
        if i % 2 == 0: s.rect(40, y - 9, 700, rh, SOFT, "none", 0, rx=4)
        s.add(f'<line x1="30" y1="{y+4}" x2="44" y2="{y+4}" stroke="{BORDER}" stroke-width="1.4"/>')
        s.text(50, y + 9, f, 12.5, 700, INK if f[0].isdigit() else GRAY, font=MONO)
        s.text(245, y + 9, d[L], 11.5, 400, GRAY)
        cx = 740
        for lab, col in reversed(chips):
            w = 14 + len(lab) * 6.6; cx -= w
            s.chip(cx, y - 5, w, lab, col, 10.5, 19); cx -= 6
    s.text(20, s.h - 12, T("Cấu trúc tham khảo: dự án được thêm, bỏ hoặc đổi tên thư mục, miễn mỗi loại tài liệu có một chỗ cố định.", "Reference structure: a project may add, drop or rename folders, as long as each kind of document has one fixed place.")[L], 11, 400, GRAY, italic=True)
    return s

# ---------------------------------------------------------------- F3 branch timeline
def fig_branch(L):
    s = S(760, 290)
    my, by = 186, 92
    s.add(f'<line x1="30" y1="{my}" x2="736" y2="{my}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>')
    s.text(30, my + 34, "main", 13, 700, GREEN, font=MONO)
    s.text(30, my + 52, T("luôn xanh", "always green")[L], 11, 400, GREEN)
    s.path(f"M110 {my} C130 {my} 130 {by} 160 {by} L540 {by} C570 {by} 570 {my} 600 {my}", BLUE, sw=3, arrow=False)
    s.text(170, by - 34, "feat/E3-07-reset-password", 12, 700, BLUE, font=MONO)
    pts = [
        (200, RED, 1, T(["Tester commit", "test trước (đỏ)"], ["Tester commits", "tests first (red)"])),
        (310, GREEN, 2, T(["Engineer code", "đến khi xanh"], ["Engineer codes", "until green"])),
        (420, BLUE, 3, T(["Reviewer, Tester", "kiểm độc lập: PASS"], ["Reviewer, Tester", "check: PASS"])),
    ]
    for x, c, n, lab in pts:
        s.circle(x, by, 13, BG, c, 3); s.text(x, by + 4.5, str(n), 12, 700, c, "middle")
        s.lines(x, by + 34, lab[L], 11, 14, "middle", GRAY)
    s.circle(600, my, 13, BG, GREEN, 3); s.text(600, my + 4.5, "4", 12, 700, GREEN, "middle")
    s.lines(600, my + 34, T(["PM merge", "(chỉ PM)"], ["PM merges", "(only the PM)"])[L], 11, 14, "middle", GRAY)
    s.circle(690, my, 13, BG, GREEN, 3); s.text(690, my + 4.5, "5", 12, 700, GREEN, "middle")
    s.lines(690, my + 34, T(["CI chạy lại", "toàn bộ test;", "đỏ thì dừng merge"], ["CI reruns the", "full suite; red", "stops all merges"])[L], 11, 14, "middle", GRAY)
    s.text(380, 280, T("Test đỏ chỉ tồn tại trên nhánh tính năng; nhánh chính không bao giờ chứa test đỏ chờ code.", "Red tests live only on the feature branch; main never holds red tests waiting for code.")[L], 11.5, 400, INK, "middle", italic=True)
    return s

# ---------------------------------------------------------------- F4 routing
def fig_route(L):
    s = S(760, 440)
    s.box(250, 14, 260, 44, [T("Yêu cầu mới", "New request")[L], T("PM tiếp nhận, ghi backlog", "PM takes it in, logs it")[L]], fill=SOFT, size=12)
    s.arrow(380, 58, 380, 84)
    s.poly([(380, 86), (560, 150), (380, 214), (200, 150)], ORANGE_L, ORANGE, 1.5)
    s.lines(380, 132, T(["Chạm lớp phủ quyết?", "thanh toán · bảo mật · dữ liệu cá nhân", "schema · API · cần stakeholder quyết"], ["Hits the veto layer?", "payments · security · personal data", "schemas · APIs · stakeholder decision"])[L], 11, 15, "middle", INK, first_bold=True)
    s.arrow(560, 150, 604, 150, ORANGE)
    s.text(582, 142, T("Có", "Yes")[L], 11, 700, ORANGE, "middle")
    s.box(606, 116, 140, 68, [T("Người kiểm", "Independent")[L], T("độc lập; đủ đội", "checker; full team")[L], T("khi chạm mục 4.8", "per section 4.8")[L]], fill=ORANGE_L, stroke=ORANGE, size=11)
    s.arrow(380, 214, 380, 240)
    s.text(390, 232, T("Không", "No")[L], 11, 700, GREEN)
    s.box(210, 242, 340, 48, [T("Chấm 6 tiêu chí, mỗi tiêu chí 0–2", "Score 6 criteria, 0–2 each")[L], T("tổng làm tròn lên bậc Fibonacci", "round the total up to a Fibonacci step")[L]], fill=BLUE_L, stroke=BLUE, size=12)
    steps = [("1–2", T(["1 agent", "CI kiểm", "đường nhanh"], ["1 agent", "CI checks", "fast lane"]), "#9DB8EE"),
             ("3–5", T(["1 agent làm", "1 agent kiểm"], ["1 agent does", "1 agent checks"]), "#7A9FE6"),
             ("8", T(["Mặc định", "1 viết, 1 kiểm", "+ phiếu quyết định"], ["Default path", "1 writes, 1 checks", "+ decision requests"]), "#5B86DD"),
             ("13", T(["Đủ đội", "bảy bước"], ["Full team", "seven steps"]), BLUE),
             ("21+", T(["Tách nhỏ", "rồi chấm lại"], ["Split first,", "then rescore"]), "#14213D")]
    bw, gap, x0, y0 = 132, 12, 22, 330
    for i, (k, lab, c) in enumerate(steps):
        x = x0 + i * (bw + gap)
        s.path(f"M380 290 L380 306 L{x+bw/2} 306 L{x+bw/2} {y0-2}", LINE)
        s.rect(x, y0, bw, 84, BG, c, 2)
        s.add(f'<rect x="{x}" y="{y0}" width="{bw}" height="6" fill="{c}"/>')
        s.text(x + bw / 2, y0 + 30, k, 18, 700, c, "middle")
        s.lines(x + bw / 2, y0 + 50, lab[L], 10.5, 13, "middle", INK)
    s.text(380, 434, T("Tiêu chí tham khảo; mỗi dự án tự chọn tiêu chí và ngưỡng. Stakeholder vẫn có quyền chọn một agent.", "Reference criteria; each project picks its own criteria and thresholds. The stakeholder may still choose one agent.")[L], 10.5, 400, GRAY, "middle", italic=True)
    return s

# ---------------------------------------------------------------- F5 fast lane
def fig_fast(L):
    s = S(760, 270)
    conds = T(["không chạm thư mục cấm", "diff dưới ngưỡng", "chỉ loại file cho phép", "test + lint xanh"], ["no forbidden paths", "diff under limits", "allowed file types only", "tests + lint green"])[L]
    s.text(20, 24, T("Điều kiện do máy kiểm:", "Conditions checked by a machine:")[L], 11.5, 700, INK)
    cx = 186 if L == "vi" else 232
    for c in conds:
        w = 16 + len(c) * 5.7
        s.rect(cx, 10, w, 22, GREEN_L, GREEN, 1, rx=11); s.text(cx + w / 2, 25, c, 10, 400, GREEN, "middle"); cx += w + 8
    boxes = [
        (T(["Một agent làm trọn", "trên nhánh riêng,", "chỉ đọc file cần thiết"], ["One agent does it all", "on its own branch,", "reads only needed files"]), BG, BORDER),
        (T(["CI là người kiểm", "toàn bộ test, lint,", "script điều kiện"], ["CI is the checker", "full suite, lint,", "condition script"]), GREEN_L, GREEN),
        (T(["Merge một thao tác", "PM hoặc stakeholder;", "người viết không tự merge"], ["One-click merge", "PM or stakeholder;", "the author never merges"]), BG, BORDER),
        (T(["Rà mẫu theo lô", "Tester đọc diff các PR", "đường nhanh, mỗi tuần"], ["Batch sampling", "the Tester reads fast-lane", "diffs once a week"]), BLUE_L, BLUE),
    ]
    bw, gap, y = 166, 22, 58
    for i, (lab, f, st) in enumerate(boxes):
        x = 20 + i * (bw + gap)
        s.rect(x, y, bw, 92, f, st, 1.6)
        s.num(x + 18, y + 18, i + 1, BLUE if i != 1 else GREEN)
        s.lines(x + bw / 2 + 10, y + 26, lab[L], 11, 18, "middle", INK, first_bold=True)
        if i < 3: s.arrow(x + bw, y + 46, x + bw + gap - 2, y + 46, GREEN if i == 0 else LINE)
    s.arrow(291, 150, 291, 192, ORANGE)
    s.text(300, 176, T("trượt một điều kiện", "any condition fails")[L], 10.5, 700, ORANGE)
    s.box(196, 194, 300, 48, [T("Về đường thường", "Back to the normal lane")[L], T("mức 0 có Tester, hoặc nâng mức", "level 0 with a Tester, or escalate")[L]], fill=ORANGE_L, stroke=ORANGE, size=11.5)
    s.text(740, 262, T("Không gọi thêm agent: tiết kiệm token đọc lại ngữ cảnh", "No extra agents: saves the tokens of rereading context")[L], 10.5, 400, GRAY, "end", italic=True)
    return s

# ---------------------------------------------------------------- F6 delegation anatomy
def fig_deleg(L):
    parts = [
        (T("Vai", "Role"), T("Ai làm?", "Who?"), "Engineer"),
        (T("Việc và ID", "Task and ID"), T("Làm gì, gắn mục nào?", "What, which item?"), "E3-07 (REQ-031…034), feat/E3-07-reset-password"),
        (T("Đọc trước", "Read first"), T("Căn cứ ở đâu?", "Where are the sources?"), T("docs/01-business-analysis/srs.md mục 4.3; ADR-012", "docs/01-business-analysis/srs.md section 4.3; ADR-012")),
        (T("Đầu ra", "Outputs"), T("File gì, mẫu nào?", "Which files, templates?"), T("kế hoạch cài đặt (A.11), mã, bàn giao (A.12)", "implementation plan (A.11), code, handoff (A.12)")),
        (T("Giới hạn", "Limits"), T("Không được làm gì?", "What is forbidden?"), T("không sửa expected test, SRS, ADR; không merge", "no edits to test expectations, SRS, ADRs; no merge")),
        (T("Tiêu chí xong", "Done criteria"), T("Người khác kiểm sao?", "How is it checked?"), T("toàn bộ test xanh, lint sạch, dán lệnh và kết quả", "full suite green, lint clean, commands and results pasted")),
        (T("Khi nào dừng", "When to stop"), T("Gặp gì thì báo?", "What makes it report?"), T("spec mâu thuẫn; phải đổi API, schema, hành vi", "spec contradictions; API, schema or behaviour changes")),
    ]
    cols = ["#2459C7", "#0F766E", "#6D28D9", "#BE185D", ORANGE, GREEN, "#334155"]
    rh = 44; top = 46
    s = S(760, top + len(parts) * rh + 16)
    s.text(20, 26, T("Câu giao việc = phiếu giao việc cho người giỏi nhưng chưa biết gì về dự án", "A delegation instruction = a work order for a capable worker who knows nothing yet")[L], 13, 700, INK)
    for i, (p, q, ex) in enumerate(parts):
        y = top + i * rh; c = cols[i]
        s.rect(20, y, 720, rh - 6, SOFT, "none", 0, rx=6)
        s.add(f'<rect x="20" y="{y}" width="6" height="{rh-6}" rx="3" fill="{c}"/>')
        s.num(48, y + (rh - 6) / 2, i + 1, c)
        s.text(70, y + 16, p[L], 12.5, 700, c)
        s.text(70, y + 31, q[L], 10.5, 400, GRAY)
        exs = ex if isinstance(ex, str) else ex[L]
        s.text(232, y + 24, exs, 11.5, 400, INK, font=MONO)
    return s

# ---------------------------------------------------------------- F7 decision lifecycle
def fig_decide(L):
    s = S(760, 300)
    s.box(16, 120, 128, 60, [T("Agent gặp", "Agent hits a")[L], T("câu hỏi chưa rõ", "open question")[L]], fill=SOFT, size=11.5)
    s.arrow(144, 150, 172, 150)
    s.poly([(244, 104), (316, 150), (244, 196), (172, 150)], BG, LINE, 1.4)
    s.lines(244, 146, T(["Nghiệp vụ hay", "kỹ thuật?"], ["Business or", "technical?"])[L], 11, 14, "middle", INK, first_bold=True)
    s.path("M244 104 L244 56 L336 56", "#6D28D9")
    s.text(252, 82, T("kỹ thuật", "technical")[L], 10.5, 700, "#6D28D9")
    s.box(338, 30, 240, 52, [T("TA / Engineer quyết", "TA / Engineer decide")[L], T("ghi ADR; không hỏi stakeholder", "record an ADR; do not ask the stakeholder")[L]], fill="#F3EEFE", stroke="#6D28D9", size=11.5)
    s.path("M244 196 L244 238 L264 238", BLUE)
    s.text(236, 226, T("nghiệp vụ", "business")[L], 10.5, 700, BLUE, "end")
    steps = [
        T(["Lập phiếu CD", "≤ 5 câu, phương án,", "khuyến nghị có căn cứ"], ["Write a CD ticket", "≤ 5 questions, options,", "evidence-based advice"]),
        T(["Stakeholder chọn", "trước hạn ghi", "trên phiếu"], ["Stakeholder chooses", "by the deadline", "on the ticket"]),
        T(["Ghi vào phiếu", "người quyết, ngày;", "nối REQ liên quan"], ["Recorded on ticket", "who decided, when;", "linked to REQs"]),
        T(["Mở việc bị chặn", "BA cập nhật SRS,", "Tester thêm ca test"], ["Work unblocked", "BA updates the SRS,", "Tester adds cases"]),
    ]
    bw, gap, y = 112, 10, 206
    for i, st in enumerate(steps):
        x = 266 + i * (bw + gap)
        s.rect(x, y, bw, 66, BLUE_L if i in (0, 2) else BG, BLUE, 1.4)
        s.lines(x + bw / 2, y + 20, st[L], 10, 13.5, "middle", INK, first_bold=True)
        if i < 3: s.arrow(x + bw, y + 33, x + bw + gap - 1, y + 33, BLUE)
    s.text(20, 290, T("Không có căn cứ thì khuyến nghị ghi rõ “ý kiến, chưa có căn cứ”.", "Advice without evidence is marked “opinion, no evidence”.")[L], 10.5, 400, GRAY, italic=True)
    return s

# ---------------------------------------------------------------- F8 swimlane (Chapter 10)
def fig_swim(L):
    lanes = [T("Product owner", "Product owner"), T("PM", "PM"), T("BA, Security, Designer", "BA, Security, Designer"),
             T("TA, Data", "TA, Data"), T("Tester", "Tester"), T("Engineer, Reviewer", "Engineer, Reviewer"), T("SRE", "SRE")]
    steps = T(["0 Yêu cầu", "1 Phân tích", "2 Kiến trúc", "3 Cài đặt", "4 Kiểm thử", "5 Tổng duyệt", "6 Nghiệm thu"],
              ["0 Request", "1 Analysis", "2 Architecture", "3 Build", "4 Test", "5 Review", "6 Acceptance"])[L]
    lw, top, lh, cw = 128, 40, 52, 88
    s = S(760, top + len(lanes) * lh + 30)
    for j, st in enumerate(steps):
        s.text(lw + 8 + j * cw + cw / 2, 26, st, 10.5, 700, GRAY, "middle")
    for i, ln in enumerate(lanes):
        y = top + i * lh
        s.rect(8, y, 744, lh - 4, SOFT if i % 2 == 0 else BG, BORDER, 0.8, rx=4)
        s.text(16, y + lh / 2 + 2, ln[L], 11, 700, INK)
    chips = [  # (lane, col, lines, color)
        (0, 0, ["CR-014"], GRAY), (0, 1, [T("CD-07: chọn", "CD-07: picks")[L], T("30 phút", "30 minutes")[L]], ORANGE), (0, 6, [T("Nghiệm thu", "Accepts")[L], T("luồng đóng", "flow closed")[L]], GREEN),
        (1, 0, [T("E3-07", "E3-07")[L], T("vào backlog", "into backlog")[L]], BLUE), (1, 5, [T("merge, RTM,", "merge, RTM,")[L], "changelog"], BLUE),
        (2, 1, ["REQ-031…035", "TM-005"], "#0F766E"),
        (3, 2, ["ADR-012", "MIG-009"], "#6D28D9"),
        (4, 2, [T("test trước", "tests first")[L], T("(trên nhánh)", "(on branch)")[L]], RED), (4, 4, ["r1 FAIL, DEF-051", "r2 PASS"], ORANGE),
        (5, 3, ["SDP-021", T("bàn giao r1", "handoff r1")[L]], GREEN), (5, 4, [T("review: 1 lỗi", "review: 1 block")[L], T("chặn → sửa", "→ fixed")[L]], GREEN),
        (6, 5, [T("flag 10% →", "flag 10% →")[L], "100%, RB-011"], "#334155"),
    ]
    for ln, col, ls, c in chips:
        x = lw + 8 + col * cw + 3; y = top + ln * lh + 6
        w = cw - 6 if col != 4 or ln != 4 else cw * 1.0 - 6
        s.rect(x, y, w, lh - 16, BG, c, 1.6, rx=6)
        s.lines(x + w / 2, y + (16 if len(ls) > 1 else 22), ls, 9.6, 12.5, "middle", INK, first_bold=True)
    s.text(380, s.h - 10, T("Một tính năng = một ID (E3-07), một nhánh, một bộ tài liệu; mọi file mang ID đó.", "One feature = one ID (E3-07), one branch, one document set; every file carries the ID.")[L], 11, 400, GRAY, "middle", italic=True)
    return s

# ---------------------------------------------------------------- F10 one build, inherited
def fig_build(L):
    s = S(760, 330)
    s.rect(20, 14, 720, 40, ORANGE_L, ORANGE, 1.4)
    s.text(380, 39, T("Khóa build của máy: mỗi thời điểm chỉ một việc nặng được chạy, ai đến sau thì chờ", "Machine build lock: one heavy job at a time, everyone else waits")[L], 12, 700, ORANGE, "middle")
    cols = [
        ("Engineer", "build", T(["Commit xong thì build", "một lần, cất vào kho,", "ghi khóa vào bàn giao"], ["Commits, builds once,", "stores the build, writes", "the key in the handoff"]), BLUE, BLUE_L),
        ("Tester", "get", T(["Lấy đúng bản đó để kiểm;", "không có thì trả lại,", "không tự build"], ["Tests that exact build;", "if missing, sends it back,", "never builds"]), GREEN, GREEN_L),
        ("PM", "build", T(["Sau merge: mã không đổi", "thì dùng lại; có đổi", "thì build đúng một lần"], ["After merge: same source,", "reuse; changed source,", "exactly one new build"]), BLUE, BLUE_L),
    ]
    bw, gap, y = 220, 30, 76
    for i, (role, cmd, lab, c, f) in enumerate(cols):
        x = 20 + i * (bw + gap); m = x + bw / 2
        s.rect(x, y, bw, 112, f, c, 1.6)
        s.num(x + 20, y + 20, i + 1, c)
        s.text(x + 38, y + 25, role, 13, 700, INK)
        s.text(x + bw - 12, y + 25, "build-once " + cmd, 10.5, 700, c, "end", font=MONO)
        s.lines(m, y + 54, lab[L], 11.5, 18, "middle", INK)
        if i < 2: s.arrow(x + bw, y + 56, x + bw + gap - 2, y + 56)
        if i == 0: s.arrow(m, y + 112, m, 238, c)
        else: s.arrow(m, 238, m, y + 114, c)
        s.text(m + 10, 218, [T("cất", "store"), T("lấy lại", "reuse"), T("lấy lại", "reuse")][i][L], 11, 700, c)
    s.rect(20, 240, 720, 52, SOFT, LINE, 1.4)
    s.text(380, 262, T("Kho bản build dùng chung cho mọi worktree trên máy", "Build store shared by every worktree on the machine")[L], 12.5, 700, INK, "middle")
    s.text(380, 280, T("khóa = nội dung mã nguồn + lệnh build + phiên bản công cụ", "key = source contents + build command + tool versions")[L], 11, 400, GRAY, "middle")
    s.text(380, 316, T("Mã không đổi thì khóa không đổi: ba vai, một lần build.", "Same source, same key: three roles, one build.")[L], 11.5, 400, INK, "middle", italic=True)
    return s

def fig_usage(L):
    s = S(760, 330)
    x0, w = 40, 680; at = lambda p: x0 + w * p / 100
    s.text(x0, 28, T("Mức dùng hạn mức tuần, cộng mọi dự án", "Weekly limit used, all projects together")[L], 12.5, 700, INK)
    zones = [(0, 75, GREEN_L, GREEN, T(["Được giao việc cho agent", "Vượt nhịp đều (11% mỗi ngày) thì cảnh báo"], ["Agents may get work", "A warning when ahead of the even pace (11% a day)"])),
             (75, 80, ORANGE_L, ORANGE, None), (80, 100, "#FBE3E4", RED, T(["Chặn tất cả", "20% dự phòng"], ["All blocked", "20% reserve"]))]
    for a, b, f, c, lab in zones:
        s.rect(at(a), 42, at(b) - at(a), 56, f, c, 1.4, rx=3)
        if lab: s.lines((at(a) + at(b)) / 2, 66, lab[L], 11.5, 18, "middle", INK, first_bold=True, first_color=c)
    for p, c in ((75, ORANGE), (80, RED)): s.text(at(p) + (-4 if p == 75 else 4), 114, f"{p}%", 12, 700, c, "end" if p == 75 else "start")
    s.arrow(at(77.5), 130, at(77.5), 101, ORANGE)
    s.text(at(77.5), 146, T("chỉ làm nốt việc đang dở", "only finish running work")[L], 11, 700, ORANGE, "middle")
    cols = [(T(["Việc bị chặn", "ghi trạng thái Hoãn", "trong backlog"], ["Blocked work", "becomes Deferred", "in the backlog"]), ORANGE, ORANGE_L),
            (T(["Hạn mức đặt lại", "Cost Controller gom", "thành một kế hoạch tuần"], ["The limit resets", "Cost Controller drafts", "one weekly plan"]), BLUE, BLUE_L),
            (T(["Stakeholder duyệt", "thứ tự giữa", "các dự án"], ["Stakeholder approves", "the order across", "projects"]), BLUE, BLUE_L),
            (T(["Việc mở dần", "theo ngân sách ngày,", "không thả cùng lúc"], ["Work starts gradually", "within the daily budget,", "never all at once"]), GREEN, GREEN_L)]
    bw, gap, y = 152, 24, 178
    for i, (lab, c, f) in enumerate(cols):
        x = x0 + i * (bw + gap)
        s.box(x, y, bw, 86, lab[L], f, c, 11.5, 1.5, first_color=c, lh=18)
        s.num(x, y, i + 1, c)
        if i < 3: s.arrow(x + bw, y + 43, x + bw + gap - 2, y + 43)
    s.text(380, 300, T("Máy đo và chặn, không tốn token. Vai Cost Controller chỉ vào khi cần phán đoán.", "A script measures and blocks at no token cost. The Cost Controller only steps in for judgement.")[L], 11.5, 400, INK, "middle", italic=True)
    return s

# ---------------------------------------------------------------- F9 results chart
def fig_results(L):
    s = S(760, 300)
    groups = [(T("Ca test ẩn đạt (trên 80)", "Hidden tests passed (of 80)"), [80, 80, 77], 80, "{:g}"),
              (T("Token đã dùng (nghìn)", "Tokens used (thousands)"), [1737, 328, 203], 1800, "{:,}"),
              (T("Người mới hiểu dự án (trên 5)", "Newcomer understanding (of 5)"), [5, 4.5, 3], 5, "{:g}")]
    cols = [BLUE, "#7FA3E8", "#B8C2D3"]; names = T(["A · Theo sách", "B · Một agent, được hỏi", "C · Một agent, không được hỏi"], ["A · By the book", "B · One agent, may ask", "C · One agent, may not ask"])[L]
    pw, x0, base, hmax = 232, 24, 230, 150
    for g, (title, vals, mx, fmt) in enumerate(groups):
        gx = x0 + g * (pw + 12)
        s.text(gx + pw / 2, 26, title[L], 12, 700, INK, "middle")
        s.add(f'<line x1="{gx+10}" y1="{base}" x2="{gx+pw-10}" y2="{base}" stroke="{BORDER}" stroke-width="1"/>')
        for k, v in enumerate(vals):
            bh = max(3, hmax * v / mx); bx = gx + 30 + k * 62
            s.rect(bx, base - bh, 44, bh, cols[k], "none", 0, rx=3)
            vs = fmt.format(v).replace(",", "." if L == "vi" else ",")
            if L == "vi": vs = vs.replace("4.5", "4,5")
            s.text(bx + 22, base - bh - 6, vs, 11.5, 700, INK, "middle")
            s.text(bx + 22, base + 16, "ABC"[k], 11.5, 700, GRAY, "middle")
    lx = 24
    for k, n in enumerate(names):
        s.rect(lx, 262, 14, 14, cols[k], "none", 0, rx=3); s.text(lx + 20, 274, n, 11, 400, INK); lx += 34 + len(n) * 6.2
    s.text(736, 292, T("Một bài nhỏ, chạy một lần (04/12/2026)", "One small problem, one run (4 Dec 2026)")[L], 10, 400, GRAY, "end", italic=True)
    return s

FIGS = {"team": fig_team, "docs": fig_docs, "branch": fig_branch, "route": fig_route, "fast": fig_fast,
        "deleg": fig_deleg, "decide": fig_decide, "swim": fig_swim, "results": fig_results, "build": fig_build, "usage": fig_usage}

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    for L in ("vi", "en"):
        d = os.path.join(base, "img", L); os.makedirs(d, exist_ok=True)
        for name, fn in FIGS.items():
            svg = fn(L).svg(); p = os.path.join(d, name + ".svg")
            open(p, "w").write(svg)
            subprocess.run(["rsvg-convert", p, "-o", p[:-4] + ".png"], check=True)
    print("ok")
