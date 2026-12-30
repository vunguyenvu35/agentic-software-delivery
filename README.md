# Agentic Software Delivery

**An operating handbook for building software with a team of AI agents.**
**Cẩm nang vận hành: phát triển phần mềm với đội AI Agent.**

[English](#english) · [Tiếng Việt](#tiếng-việt)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25007432.svg)](https://doi.org/10.5281/zenodo.25007432)

---

## English

### Why this book

Most people use AI agents as one long chat that analyses, codes, tests and declares itself done. That works until the agent guesses a business rule nobody confirmed, grades its own work, or forgets why a decision was made.

This handbook shows how to run a software project with AI agents organised like a real software team, so that work is checkable, decisions are traceable and you stay in control.

### Core ideas

- **One agent, one role.** PM, BA, domain expert, TA, Engineer, Tester, Designer. Each role has its own inputs, outputs, limits, and things it must not do.
- **Default: one writer, one clean-context checker.** Most work goes through one agent that writes and one that checks without sharing its context, with decisions recorded. The full seven-step team is kept for work that touches payments, security or personal data, breaks a schema or API, or needs audit evidence.
- **The repository is the memory.** Specs, decisions, test plans and reports are files. A new agent reads them and understands the project without any chat history.
- **Gates checked by files.** Work moves on only when its output file passes the gate. Only the Tester declares PASS; only the PM merges.
- **You are the stakeholder.** Agents never settle scope, pricing, defaults or irreversible actions for you. Business questions come to you as decision requests; technical questions stay with the team.
- **Size the process to the work.** Levels 0/1/2, a fast lane for small work a machine can check, token budgets, and a reference scoring table for choosing 1 agent, 2 agents or a full team.
- **One build at a time, reused across roles.** A machine-wide lock stops agents from building at once; the Tester and PM reuse the Engineer's build.

### What's inside

| Part | Chapters |
|---|---|
| I. Foundations | 1. The core mindset · 2. Building the team, adding specialist roles |
| II. Operating the team | 3. Getting started · 4. The delegation process, quality gates, fast lane, scoring · 5. Documents as shared memory · 6. ADRs and spikes · 7. Tests before code · 8. Planning and scope · 9. Interface design · 10. A complete example |
| III. Discipline and improvement | 11. Boundaries · 12. Operating cadence · 13. Common mistakes |
| IV. Scaling to SaaS and large systems | 14. Expanding the team · 15. Observability, SLOs, incidents · 16. Security by design · 17. Data and migrations · 18. Architecture · 19. Safe releases · 20. Working safely with agents · 21. Measuring the process |
| Appendices | A. Document register and 40 templates by role · B. Sample delegation instructions · C. Agent definitions · D. Day-one checklist · E. Gates and golden rules · F. Glossary · G. References and related work · H. Validation results |

### Validation

The method was tested on a small sample project: one job, three ways of working, graded by 80 hidden tests written before the runs.

| Metric | Agent team (by the book) | One agent, may ask | One agent, may not ask |
|---|---|---|---|
| Hidden tests passed | 80/80 | 80/80 | 77/80 |
| Tokens used (thousands) | 1,737 | 328 | 203 |
| Newcomer understanding | 5/5 | 4.5/5 | 3/5 |

The agent team did not produce more correct code than a single agent allowed to ask questions. Its value was traceable decisions and stopping agents from guessing, at about 5× the token cost. That result shaped the fast lane, the scoring table and the default path. The default path adds a checking agent, a pair this run did not measure. A second, larger validation (several runs, seeded defects, reviewer minutes, Spec Kit as a baseline) is designed in Appendix H but not yet run. Limits: one small problem, one run, one model family. Details in Appendix H.

### Download

| | PDF | Word |
|---|---|---|
| Book, English edition | [Agentic-Software-Delivery-EN.pdf](dist/Agentic-Software-Delivery-EN.pdf) | [.docx](dist/Agentic-Software-Delivery-EN.docx) |
| Book, Vietnamese edition | [Doi-AI-Agent-VI.pdf](dist/Doi-AI-Agent-VI.pdf) | [.docx](dist/Doi-AI-Agent-VI.docx) |
| Slides, English | [slides-EN.pdf](slides/slides-EN.pdf) | |
| Slides, Vietnamese | [slides-VI.pdf](slides/slides-VI.pdf) | |

Tagged versions are also archived under [Releases](../../releases).

### Build from source

```bash
cd book
npm install docx
node build_en.js   # English edition -> book/out/
node build.js      # Vietnamese edition -> book/out/
python3 figs.py    # regenerate figures in book/img/ (needs rsvg-convert)
python3 audit.py   # check cross-references
python3 audit2.py  # check the two editions match in structure
```

### Repository layout

```
book/
  content_en.md     English source (Markdown)
  content.md        Vietnamese source (Markdown)
  build_en.js       English .docx builder
  build.js          Vietnamese .docx builder
  flow_en.svg       Process diagram (English)
  flow.svg          Process diagram (Vietnamese)
  figs.py           Figure generator (SVG + PNG, both languages)
  img/en/, img/vi/  Figures used in the book
  audit.py          Cross-reference check
  audit2.py         Edition parity check
  sim/              Reasoned (not measured) token-impact estimate, see book/sim/README.md
templates/          40 full document templates, one file each (vi/, en/)
  en/agents/, vi/agents/  Two small-model agents: scribe, test-runner
  scripts/          build-once.sh: one build at a time, reused across roles
                    usage-guard.py: a weekly token ceiling for all projects
slides/             Slide decks (PDF)
dist/               The book as PDF and Word, both editions
QUICKSTART.md       Fewest files, in order, to apply the process to a real repo
```

### Contributing

Corrections, translations and real-world experience reports are welcome. Open an issue or a pull request. If you apply the method on a real project, numbers (tokens per level, escaped defects) are especially useful.

---

## Tiếng Việt

### Vì sao có cuốn sách này

Phần lớn chúng ta dùng AI agent theo kiểu một cuộc chat dài: agent tự phân tích, tự code, tự test rồi tự báo xong. Cách này chạy được, cho tới khi agent tự đoán một quy tắc nghiệp vụ chưa ai xác nhận, tự chấm bài của mình, hoặc quên vì sao một quyết định được đưa ra.

Cuốn cẩm nang này hướng dẫn vận hành dự án phần mềm với đội AI agent được tổ chức như một đội phần mềm thật: việc kiểm được, quyết định có dấu vết, và bạn vẫn nắm quyền điều khiển.

### Ý chính

- **Mỗi agent một vai.** PM, BA, chuyên gia miền, TA, Engineer, Tester, Designer. Mỗi vai có đầu vào, đầu ra, giới hạn và những việc không được làm.
- **Mặc định: một người viết, một người kiểm với ngữ cảnh sạch.** Phần lớn việc đi qua một agent viết và một agent kiểm không chia sẻ ngữ cảnh, có ghi quyết định. Đủ đội bảy bước dành cho việc chạm thanh toán, bảo mật, dữ liệu cá nhân, phá tương thích schema hay API, hoặc cần bằng chứng kiểm toán.
- **Repo là bộ nhớ.** Spec, quyết định, kế hoạch test, báo cáo đều là file. Agent mới đọc file là hiểu dự án.
- **Cổng kiểm bằng file.** Chỉ sang bước sau khi file đầu ra đạt cổng. Chỉ Tester xác nhận PASS, chỉ PM merge.
- **Bạn là stakeholder.** Agent không tự chốt phạm vi, giá, hành vi mặc định hay thao tác khó đảo ngược. Câu hỏi nghiệp vụ đến với bạn qua phiếu quyết định; câu hỏi kỹ thuật do đội tự quyết.
- **Quy trình theo cỡ việc.** Mức 0/1/2, đường nhanh cho việc nhỏ máy kiểm được, ngân sách token, và bảng chấm điểm tham khảo để chọn 1 agent, 2 agent hay cả đội.
- **Mỗi thời điểm một build, các vai dùng chung.** Khóa toàn máy không cho nhiều agent build cùng lúc; Tester và PM dùng lại bản build của Engineer.

### Kiểm chứng

Phương pháp được thử trên một dự án mẫu nhỏ: cùng một bài, ba cách làm, chấm bằng 80 ca test ẩn viết trước khi chạy. Đội agent theo sách và một agent được phép hỏi đều đạt 80/80; agent không được hỏi đạt 77/80, sai đúng ở những chỗ tự đoán. Đội agent giúp quyết định có dấu vết (người mới hiểu dự án 5/5 so với 3/5) nhưng tốn khoảng 5 lần token. Đường mặc định có thêm một agent kiểm; cặp này chưa được đo. Chi tiết và giới hạn ở Phụ lục H, kèm thiết kế một lần kiểm chứng lớn hơn (chạy nhiều lần, có lỗi cài sẵn, đo phút người duyệt, so với Spec Kit) chưa chạy.

### Tải về

- Sách tiếng Việt: [PDF](dist/Doi-AI-Agent-VI.pdf) · [Word](dist/Doi-AI-Agent-VI.docx)
- Sách tiếng Anh: [PDF](dist/Agentic-Software-Delivery-EN.pdf) · [Word](dist/Agentic-Software-Delivery-EN.docx)
- Slide: [tiếng Việt](slides/slides-VI.pdf) · [tiếng Anh](slides/slides-EN.pdf)

### Đóng góp

Rất hoan nghênh góp ý, sửa lỗi và chia sẻ kinh nghiệm áp dụng thực tế qua issue hoặc pull request. Nếu bạn áp dụng vào dự án thật, số liệu về token theo mức và số lỗi lọt là phần đóng góp giá trị nhất.

---

## License

- Book content (text, templates, diagrams, slides): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt it, including commercially, as long as you give credit.
- Scripts (`*.js`, `*.py`, `*.sh`): MIT License.

## Citation

If you use or reference this work:

```
Vũ Nguyễn Vũ (John Vu). Agentic Software Delivery: An operating handbook for
building software with a team of AI agents. Version 1.0.0, December 2026.
Zenodo. https://doi.org/10.5281/zenodo.25007432
```

## Author

**Vũ Nguyễn Vũ (John Vu)** · vunguyenvu35@gmail.com · [github.com/vunguyenvu35](https://github.com/vunguyenvu35)
