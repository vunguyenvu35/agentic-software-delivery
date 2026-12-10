const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, Table, TableRow, TableCell,
  WidthType, ShadingType, BorderStyle, LevelFormat, PageBreak, ImageRun, Header, Footer,
  PageNumber, TableLayoutType, LineRuleType, Bookmark, InternalHyperlink,
} = require('docx');

const SRC = fs.readFileSync(__dirname + '/content_en.md', 'utf8').split('\n');
const FONT = 'Arial';
const MONO = 'Consolas';
const INK = '1D1D1F';
const ACCENT = '1F4E9A';
const PAGE_W = 11906, MARGIN = 1247;
const CONTENT_W = PAGE_W - 2 * MARGIN; // 9412

// ---- inline parsing: **bold**, `code`, *italic*
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|`[^`]+`|\*[^*\s][^*]*\*)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith('**')) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...base }));
    else if (t.startsWith('`')) out.push(new TextRun({ text: t.slice(1, -1), font: MONO, size: (base.size || 22) - 2, color: '8A2B0E' }));
    else out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

const children = [];
let listInstance = 0;
let firstH1 = true;

// ---- cover
children.push(
  new Paragraph({ spacing: { before: 3200 }, children: [] }),
  new Paragraph({ alignment: AlignmentType.LEFT, spacing: { after: 120 },
    children: [new TextRun({ text: 'A PRACTICAL HANDBOOK', font: FONT, size: 22, bold: true, color: ACCENT, characterSpacing: 40 })] }),
  new Paragraph({ spacing: { before: 120, after: 240, line: 240, lineRule: LineRuleType.AUTO },
    border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: ACCENT, space: 12 } },
    children: [new TextRun({ text: 'Building Software with an Agent Team', font: FONT, size: 56, bold: true, color: INK })] }),
  new Paragraph({ spacing: { after: 1600 },
    children: [new TextRun({ text: 'How to run software projects with AI agents: from idea to product, SaaS and large systems', font: FONT, size: 28, color: '55595F' })] }),
  new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'VŨ NGUYỄN VŨ (John Vu)', font: FONT, size: 24, bold: true, color: INK })] }),
  new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'vunguyenvu35@gmail.com', font: FONT, size: 20, color: '55595F' })] }),
  new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'Version 1.0 · December 2026', font: FONT, size: 20, color: '55595F' })] }),
  new Paragraph({ children: [new PageBreak()] }),
  new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: false, children: [new TextRun('Contents')] }),
  ...(() => { let inC = false; return SRC.filter(l => { if (l.startsWith('```')) { inC = !inC; return false; } return !inC && l.startsWith('# '); }); })().map((l, k) => {
    const t = l.slice(2).trim();
    const part = t.startsWith('PART');
    return new Paragraph({ spacing: { before: part ? 200 : 40, after: 40 }, indent: { left: part ? 0 : 360 },
      children: [new InternalHyperlink({ anchor: 'h' + k, children: [new TextRun({ text: t, font: FONT, size: part ? 22 : 21, bold: part, color: part ? ACCENT : INK })] })] });
  }),
);
let h1idx = 0;

// ---- table builder
function buildTable(rows) {
  const parsed = rows.map(r => r.trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim()));
  const head = parsed[0];
  const body = parsed.slice(2);
  const n = head.length;
  const all = [head, ...body];
  const lens = [];
  for (let c = 0; c < n; c++) {
    const avg = all.reduce((s, r) => s + Math.min((r[c] || '').length, 80), 0) / all.length;
    lens.push(Math.max(avg, 6));
  }
  const total = lens.reduce((a, b) => a + b, 0);
  let widths = lens.map(l => Math.max(Math.round(CONTENT_W * l / total), 1150));
  const sum = widths.reduce((a, b) => a + b, 0);
  widths = widths.map(w => Math.round(w * CONTENT_W / sum));
  widths[n - 1] += CONTENT_W - widths.reduce((a, b) => a + b, 0);
  const border = { style: BorderStyle.SINGLE, size: 4, color: 'C9CDD3' };
  const borders = { top: border, bottom: border, left: border, right: border };
  const mk = (cells, isHead) => new TableRow({
    tableHeader: isHead,
    cantSplit: true,
    children: cells.map((txt, i) => new TableCell({
      width: { size: widths[i], type: WidthType.DXA },
      borders,
      shading: isHead ? { type: ShadingType.CLEAR, color: 'auto', fill: 'E8EEF8' } : undefined,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: [new Paragraph({ spacing: { after: 0, line: 260 },
        children: runs(txt || '', { size: 19, font: FONT, bold: isHead || undefined, color: INK }) })],
    })),
  });
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    rows: [mk(head, true), ...body.map(r => mk(Array.from({ length: n }, (_, i) => r[i] || ''), false))],
  });
}

// ---- main parse
let i = 0;
while (i < SRC.length) {
  const line = SRC[i];
  if (!line.trim()) { i++; continue; }

  if (line.startsWith('```')) {
    const code = [];
    i++;
    while (i < SRC.length && !SRC[i].startsWith('```')) code.push(SRC[i++]);
    i++;
    const cb = { style: BorderStyle.SINGLE, size: 4, color: 'D5D9DF' };
    code.forEach((c, k) => children.push(new Paragraph({
      shading: { type: ShadingType.CLEAR, color: 'auto', fill: 'F4F5F7' },
      border: { left: cb, right: cb, top: k === 0 ? cb : undefined, bottom: k === code.length - 1 ? cb : undefined },
      spacing: { before: k === 0 ? 80 : 0, after: k === code.length - 1 ? 160 : 0, line: 252, lineRule: LineRuleType.AUTO },
      indent: { left: 120, right: 120 },
      keepLines: true, keepNext: k < code.length - 1,
      children: [new TextRun({ text: c.length ? c : ' ', font: MONO, size: 17, color: '2B2F36' })],
    })));
    continue;
  }

  if (line.startsWith('|')) {
    const rows = [];
    while (i < SRC.length && SRC[i].startsWith('|')) rows.push(SRC[i++]);
    children.push(buildTable(rows));
    children.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
    continue;
  }

  if (line.startsWith('![')) {
    const m = line.match(/^!\[(.*)\]\((.*)\)/);
    const alt = m ? m[1] : '';
    const src = m && m[2] !== 'FLOW' ? m[2] : 'flow_en.png';
    const buf = fs.readFileSync(__dirname + '/' + src);
    const pw = buf.readUInt32BE(16), ph = buf.readUInt32BE(20);
    const W = 620;
    children.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 160, after: 60, line: 240, lineRule: LineRuleType.AUTO },
      children: [new ImageRun({ type: 'png', data: buf, altText: { title: alt, description: alt, name: src },
        transformation: { width: W, height: Math.round(W * ph / pw) } })] }));
    if (alt) children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 240 },
      children: [new TextRun({ text: alt, italics: true, size: 18, color: '55595F' })] }));
    i++; continue;
  }

  if (line.startsWith('# ')) {
    const t = line.slice(2).trim();
    if (t.startsWith('PART')) {
      const [label, ...rest] = t.split('. ');
      children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, spacing: { before: 3000, after: 400 },
        border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ACCENT, space: 8 } },
        children: [new Bookmark({ id: 'h' + (h1idx++), children: [new TextRun({ text: label + '. ' + rest.join('. '), size: 44 })] })] }));
      children.push(new Paragraph({ children: [new PageBreak()] }));
    } else {
      children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new Bookmark({ id: 'h' + (h1idx++), children: [new TextRun(t)] })] }));
    }
    firstH1 = false;
    i++; continue;
  }
  if (line.startsWith('## ')) { children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(line.slice(3).trim().replace(/`/g, ''))] })); i++; continue; }
  if (line.startsWith('### ')) { children.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun(line.slice(4).trim().replace(/`/g, ''))] })); i++; continue; }

  if (line.startsWith('> ')) {
    children.push(new Paragraph({
      shading: { type: ShadingType.CLEAR, color: 'auto', fill: 'EEF3FB' },
      border: { left: { style: BorderStyle.SINGLE, size: 18, color: ACCENT, space: 8 } },
      indent: { left: 160, right: 160 }, spacing: { before: 120, after: 200 },
      children: runs(line.slice(2), { font: FONT, size: 21, color: INK }),
    }));
    i++; continue;
  }

  if (/^- /.test(line)) {
    while (i < SRC.length && /^- /.test(SRC[i])) {
      let t = SRC[i].slice(2);
      const box = t.startsWith('[ ] ');
      if (box) t = t.slice(4);
      children.push(new Paragraph({
        numbering: { reference: box ? 'check' : 'bullet', level: 0 },
        spacing: { after: 60 },
        children: runs(t, { font: FONT, size: 22, color: INK }),
      }));
      i++;
    }
    children.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
    continue;
  }

  if (/^\d+\. /.test(line)) {
    listInstance++;
    while (i < SRC.length && /^\d+\. /.test(SRC[i])) {
      children.push(new Paragraph({
        numbering: { reference: 'num', level: 0, instance: listInstance },
        spacing: { after: 60 },
        children: runs(SRC[i].replace(/^\d+\. /, ''), { font: FONT, size: 22, color: INK }),
      }));
      i++;
    }
    children.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
    continue;
  }

  // paragraph; a line that is only **bold** acts as a small lead-in heading
  const solo = /^\*\*[^*]+\*\*$/.test(line.trim());
  children.push(new Paragraph({
    spacing: { after: 140 }, keepNext: solo,
    children: runs(line, { font: FONT, size: 22, color: solo ? ACCENT : INK }),
  }));
  i++;
}

const hdr = (size, before, after, color, extra = {}) => ({
  run: { font: FONT, size, bold: true, color },
  paragraph: { spacing: { before, after }, keepNext: true, keepLines: true, ...extra },
});

const doc = new Document({
  creator: 'VŨ NGUYỄN VŨ (John Vu)',
  title: 'Building Software with an Agent Team',
  description: 'A handbook for running software projects with AI agents',
  styles: {
    default: { document: { run: { font: FONT, size: 22, color: INK }, paragraph: { spacing: { line: 300, lineRule: LineRuleType.AUTO } } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...hdr(36, 0, 280, ACCENT, { outlineLevel: 0 }) },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...hdr(27, 320, 140, INK, { outlineLevel: 1 }) },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...hdr(23, 240, 100, INK, { outlineLevel: 2 }) },
    ],
  },
  numbering: {
    config: [
      { reference: 'bullet', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] },
      { reference: 'check', levels: [{ level: 0, format: LevelFormat.BULLET, text: '☐', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 320 } }, run: { font: 'Segoe UI Symbol' } } }] },
      { reference: 'num', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 340 } } } }] },
    ],
  },
  sections: [{
    properties: {
      page: { size: { width: PAGE_W, height: 16838 }, margin: { top: 1300, bottom: 1300, left: MARGIN, right: MARGIN } },
      titlePage: true,
    },
    headers: {
      default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
        children: [new TextRun({ text: 'Building Software with an Agent Team', font: FONT, size: 16, color: '8A8F96' })] })] }),
      first: new Header({ children: [new Paragraph({ children: [] })] }),
    },
    footers: {
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: '8A8F96' })] })] }),
      first: new Footer({ children: [new Paragraph({ children: [] })] }),
    },
    children,
  }],
});

Packer.toBuffer(doc).then(b => {
  fs.mkdirSync(__dirname + '/out', { recursive: true }); fs.writeFileSync(__dirname + '/out/Building Software with an Agent Team.docx', b);
  console.log('ok', b.length);
});
