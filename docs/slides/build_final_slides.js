const pptxgen = require("pptxgenjs");
const path = require("path");
const ROOT = path.resolve(__dirname, "../..");
const OUT = path.join(ROOT, "docs/slides/FA26SE115_Final.pptx");
const A = (f) => path.join(ROOT, "docs/slides/assets", f);
const I = (f) => path.join(ROOT, "docs/slides/assets/icons", f + ".png");
const TI = (f) => path.join(ROOT, "docs/slides/assets/tech", f + ".png");
const D = (p) => path.join(ROOT, p);

/* Design tokens lifted from Review 1 - Capstone.pptx */
const T = {
  ink: "111827", ink2: "1F2937", body: "475467", muted: "667085", faint: "98A2B3",
  line: "E4E4E0", line2: "EDEDEA", surf: "F7F7F5", peach: "FDEBD3", peachSoft: "FFF4E6",
  amber: "8A4B08", orange: "E38B29", white: "FFFFFF",
  /* nền sáng thay cho khối tối: xanh xám nhạt cho phần do code xử lý */
  soft: "EEF2F6", softLine: "C9D2DE",
};
const HEAD = "Be Vietnam Pro";
const BODY = "Be Vietnam Pro";

/* 20" x 11.25" canvas, same as Review 1 */
const W = 20, H = 11.25, MX = 1.33, CW = 17.85;

const pres = new pptxgen();
pres.defineLayout({ name: "R1", width: W, height: H });
pres.layout = "R1";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
pres.author = "GFA26SE78";
pres.title = "BeyondAI-Scientist - Final Demo";

/* ---------- chrome ---------- */
function chrome(s, opts = {}) {
  s.addImage({ path: A("corner-swirl.png"), x: 13.9, y: -1.25, w: 7.2, h: 6.72, transparency: 45, objectName: "deco-tr" });
  s.addImage({ path: A("wave-a.png"), x: -0.95, y: -0.5, w: 5.0, h: 2.09, transparency: 45, objectName: "deco-tl" });
  s.addImage({ path: A("corner-swirl.png"), x: -1.6, y: 7.4, w: 5.6, h: 5.22, transparency: 50, objectName: "deco-bl" });
  s.addImage({ path: A("fpt-university.png"), x: 17.4, y: 0.38, w: 1.78, h: 0.7, objectName: "logo-fpt" });
  /* Lockup sản phẩm: mark cộng tên hệ thống, đặt sát mép trái */
  s.addImage({ path: A("product-mark.png"), x: MX, y: 0.3, w: 0.86, h: 0.86, objectName: "logo-mark" });
  s.addText("BeyondAI-Scientist", { x: MX + 1.02, y: 0.3, w: 5.2, h: 0.86, isTextBox: true, margin: 0, valign: "middle", fontSize: 21, bold: true, color: T.ink, fontFace: HEAD });
  if (!opts.noNumber) s.addText(String(opts.n), { x: 18.2, y: 10.15, w: 0.98, h: 0.4, isTextBox: true, margin: 0, align: "right", fontSize: 18, color: T.muted, fontFace: BODY });
}

let N = 0;
function slide(sectionTitle, eyebrow, title, opts = {}) {
  N += 1;
  const s = pres.addSlide({ sectionTitle });
  s.background = { color: T.white };
  chrome(s, { n: N });
  /* Eyebrow là title chính, title dài cũ chỉ còn trong tham số và không vẽ ra */
  if (eyebrow)
    s.addText(eyebrow.toUpperCase(), { x: MX, y: 1.45, w: CW, h: 0.9, isTextBox: true, margin: 0, fontSize: opts.titleSize || 40, bold: true, charSpacing: 2, color: T.ink, fontFace: HEAD, valign: "middle" });
  return s;
}
/* small uppercase column label, as on Review 1 slide 5 */
function colLabel(s, text, x, y, w, color) {
  s.addText(text.toUpperCase(), { x, y, w, h: 0.34, isTextBox: true, margin: 0, fontSize: 16, bold: true, charSpacing: 1.8, color: color || T.ink2, fontFace: HEAD });
}
/* card: rounded surface with optional heading + body */
function card(s, o) {
  const fill = o.fill || T.white;
  s.addShape(pres.ShapeType.roundRect, {
    x: o.x, y: o.y, w: o.w, h: o.h, fill: { color: fill }, rectRadius: 0.12,
    line: { color: o.border || (fill === T.white ? T.line : fill), width: 1 }, objectName: o.name || "card",
  });
  const runs = [];
  if (o.n) runs.push({ text: o.n + "   ", options: { fontSize: o.nSize || 22, bold: true, color: T.faint, fontFace: HEAD } });
  if (o.h1) runs.push({ text: o.h1, options: { fontSize: o.h1Size || 20, bold: true, color: o.h1Color || T.ink, fontFace: HEAD, breakLine: !!o.b } });
  if (o.b) runs.push({ text: o.b, options: { fontSize: o.bSize || 16.5, color: o.bColor || T.body, fontFace: BODY } });
  s.addText(runs, { x: o.x + 0.3, y: o.y + 0.18, w: o.w - 0.6, h: o.h - 0.36, isTextBox: true, margin: 0, valign: o.valign || "top", lineSpacingMultiple: 1.12 });
}
function cardGrid(s, items, o) {
  const { x = MX, y, w = CW, h, cols = 3, gapX = 0.35, gapY = 0.3 } = o;
  const cw = (w - gapX * (cols - 1)) / cols;
  items.forEach((it, i) => {
    card(s, Object.assign({}, it, {
      x: x + (i % cols) * (cw + gapX), y: y + Math.floor(i / cols) * (h + gapY), w: cw, h, name: `card-${i}`,
    }));
  });
}
/* danh sách đánh số: trang chỉ cần vài ý, không cần card */
function numbered(s, items, o = {}) {
  const y0 = o.y || 3.3, step = o.step || 2.05, size = o.size || 24;
  items.forEach((t, i) => {
    const y = y0 + i * step;
    s.addText(String(i + 1), { x: MX, y, w: 0.75, h: 0.6, isTextBox: true, margin: 0, fontSize: size + 2, bold: true, color: T.orange, fontFace: HEAD });
    s.addText(t, { x: MX + 0.85, y, w: CW - 1.6, h: step - 0.2, isTextBox: true, margin: 0, fontSize: size, color: T.ink, fontFace: BODY, lineSpacingMultiple: 1.25, valign: "top" });
  });
}
/* bottom callout bar, like Review 1 slide 5 */
function callout(s, text, y, tone) {
  const fill = tone === "peach" ? T.peachSoft : T.surf;
  s.addShape(pres.ShapeType.roundRect, { x: MX, y, w: CW, h: 1.0, fill: { color: fill }, rectRadius: 0.12, line: { color: fill }, objectName: "callout" });
  s.addText(text, { x: MX + 0.45, y: y + 0.05, w: CW - 0.9, h: 0.9, isTextBox: true, margin: 0, fontSize: 23, color: tone === "peach" ? T.amber : T.ink2, fontFace: BODY, valign: "middle" });
}
/* light table in the Review 1 palette */
function table(s, rows, o) {
  if (o && o.fillTo) { o = Object.assign({}, o); o.rowH = (o.fillTo - o.y) / rows.length; delete o.fillTo; }
  const opts = Object.assign({ x: MX, w: CW, fontSize: 15, color: T.body, fontFace: BODY, valign: "middle", autoPage: false,
    border: { type: "solid", color: T.line, pt: 0.75 } }, o);
  const head = rows[0].map((t) => ({ text: t, options: { bold: true, color: T.ink2, fill: { color: T.surf }, fontSize: opts.fontSize, fontFace: HEAD } }));
  const body = rows.slice(1).map((r) =>
    r.map((t, ci) => ({ text: t, options: { color: ci === 0 ? T.ink : T.body, bold: ci === 0, fill: { color: T.white } } }))
  );
  s.addTable([head, ...body], opts);
}
function note(s, text, y, color) {
  s.addText(text, { x: MX, y: y || 10.15, w: 15.5, h: 0.46, isTextBox: true, margin: 0, fontSize: 18, color: color || T.muted, fontFace: BODY, valign: "top" });
}

/* box có chữ căn giữa, dùng cho sơ đồ vẽ bằng shape gốc */
function box(s, x, y, w, h, text, o = {}) {
  s.addShape(pres.ShapeType.roundRect, { x, y, w, h, fill: { color: o.fill || T.white }, rectRadius: o.r || 0.1, line: { color: o.border || o.fill || T.line, width: 1 }, objectName: o.name || "box" });
  s.addText(text, { x: x + 0.1, y, w: w - 0.2, h, isTextBox: true, margin: 0, align: o.align || "center", valign: "middle", fontSize: o.size || 17, bold: o.bold !== false, color: o.color || T.ink, fontFace: o.bold === false ? BODY : HEAD, lineSpacingMultiple: 1.05 });
}
function arrow(s, x, y, w, h, color) {
  /* line plus a drawn triangle head: works in every viewer (no flip, no line-end markers) */
  const c = color || T.faint, z = 0.16, ex = x + w, ey = y + h;
  const hz = h === 0, sgn = hz ? Math.sign(w) : Math.sign(h);
  const lx = hz ? Math.min(x, ex - sgn * z) : x, ly = hz ? y : Math.min(y, ey - sgn * z);
  const lw = hz ? Math.abs(w) - z : 0, lh = hz ? 0 : Math.abs(h) - z;
  s.addShape(pres.ShapeType.line, { x: lx, y: ly, w: lw, h: lh, line: { color: c, width: 1.75 }, objectName: "arrow" });
  const rot = hz ? (sgn > 0 ? 90 : 270) : (sgn > 0 ? 180 : 0);
  s.addShape(pres.ShapeType.triangle, { x: hz ? (sgn > 0 ? ex - z : ex) : ex - z / 2, y: hz ? ey - z / 2 : (sgn > 0 ? ey - z : ey), w: z, h: z, rotate: rot, fill: { color: c }, line: { color: c, width: 0.5 }, objectName: "arrow-head" });
}
/* ảnh giữ đúng tỉ lệ, căn giữa trong khung */
function fitImage(s, p, pxW, pxH, bx, by, bw, bh) {
  const r = Math.min(bw / pxW, bh / pxH), w = pxW * r, h = pxH * r;
  s.addImage({ path: p, x: bx + (bw - w) / 2, y: by + (bh - h) / 2, w, h });
}

/* ---------- final-demo helpers ---------- */
const SUB = (s, t, y) => s.addText(t, { x: MX, y: y || 2.3, w: CW, h: 0.65, isTextBox: true, margin: 0, fontSize: 26, color: T.amber, fontFace: BODY });
const ACT = { R: ["Researcher", "actor-researcher", T.orange], P: ["Project Manager", "actor-pm", "1F3A5F"], A: ["Admin", "actor-admin", "5B6573"], S: ["BeyondAI-Scientist", null, "2B6CB0"] };

/* swimlane flow: lanes = keys of ACT, steps = [lane, text] in order */
function flow(s, lanes, steps, o = {}) {
  const x0 = MX + 2.0, y0 = o.y || 2.75, laneH = o.laneH || (7.3 / lanes.length), n = steps.length;
  const colW = (CW - 2.0) / n, bw = colW - (n >= 8 ? 0.3 : 0.42), bh = Math.min(laneH - 0.6, 2.3);
  lanes.forEach((k, li) => {
    const [name, icon, col] = ACT[k], y = y0 + li * laneH;
    s.addShape(pres.ShapeType.rect, { x: MX, y, w: CW, h: laneH - 0.12, fill: { color: li % 2 ? T.white : T.surf }, line: { color: T.line2, width: 0.75 }, objectName: `lane-${k}` });
    s.addShape(pres.ShapeType.rect, { x: MX, y, w: 0.12, h: laneH - 0.12, fill: { color: col }, line: { color: col }, objectName: `lane-bar-${k}` });
    if (icon) s.addImage({ path: I(icon), x: MX + 0.35, y: y + laneH / 2 - 0.75, w: 0.7, h: 0.7, objectName: `lane-icon-${k}` });
    s.addText(name, { x: MX + 0.2, y: y + laneH / 2 - (icon ? 0.02 : 0.4), w: 1.8, h: 0.7, isTextBox: true, margin: 0, align: icon ? "left" : "left", fontSize: 16, bold: true, color: col, fontFace: HEAD, valign: "top" });
  });
  const pos = steps.map(([k], i) => {
    const li = lanes.indexOf(k);
    return { x: x0 + i * colW + 0.15, y: y0 + li * laneH + (laneH - 0.12 - bh) / 2 };
  });
  pos.forEach((p, i) => {
    if (i) {
      const a = pos[i - 1];
      if (a.y === p.y) arrow(s, a.x + bw, a.y + bh / 2, p.x - a.x - bw, 0, T.faint);
      else {
        s.addShape(pres.ShapeType.line, { x: a.x + bw, y: a.y + bh / 2, w: 0.15, h: 0, line: { color: T.faint, width: 1.75 }, objectName: "conn" });
        s.addShape(pres.ShapeType.line, { x: a.x + bw + 0.15, y: Math.min(a.y, p.y) + bh / 2, w: 0, h: Math.abs(p.y - a.y), line: { color: T.faint, width: 1.75 }, objectName: "conn" });
        arrow(s, a.x + bw + 0.15, p.y + bh / 2, p.x - a.x - bw - 0.15, 0, T.faint);
      }
    }
    const [k, t] = steps[i], col = ACT[k][2];
    s.addShape(pres.ShapeType.roundRect, { x: p.x, y: p.y, w: bw, h: bh, fill: { color: T.white }, rectRadius: 0.1, line: { color: col, width: 1.25 }, objectName: `step-${i}` });
    s.addShape(pres.ShapeType.ellipse, { x: p.x + 0.12, y: p.y + 0.12, w: 0.42, h: 0.42, fill: { color: col }, line: { color: col }, objectName: `badge-${i}` });
    s.addText(String(i + 1), { x: p.x + 0.12, y: p.y + 0.12, w: 0.42, h: 0.42, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 14, bold: true, color: T.white, fontFace: HEAD });
    s.addText(t, { x: p.x + 0.12, y: p.y + 0.6, w: bw - 0.22, h: bh - 0.72, isTextBox: true, margin: 0, fontSize: o.size || (n >= 8 ? 16 : 18), color: T.ink2, fontFace: BODY, valign: "middle", lineSpacingMultiple: 1.05 });
  });
}

/* ======================= 1. COVER ======================= */
{
  N = 1;
  const s = pres.addSlide();
  s.background = { color: T.white };
  chrome(s, { noNumber: true });
  s.addText("CAPSTONE PROJECT  ·  FALL 2026", { x: MX, y: 2.45, w: 14, h: 0.55, isTextBox: true, margin: 0, fontSize: 24, bold: true, charSpacing: 2.4, color: T.orange, fontFace: HEAD });
  s.addText("Design and Evaluation of an AI Data Agent for Automated Data Analysis Using User-Provided Datasets",
    { x: MX, y: 3.3, w: 15.5, h: 3.0, isTextBox: true, margin: 0, fontSize: 52, bold: true, color: T.ink, fontFace: HEAD, lineSpacingMultiple: 1.08 });
  [[["PROJECT CODE", "FA26SE115"], 0, 5.0], [["GROUP", "GFA26SE78"], 5.3, 4.2]].forEach(([[k, v], dx, w], i) => {
    s.addShape(pres.ShapeType.roundRect, { x: MX + dx, y: 6.95, w, h: 0.95, fill: { color: T.surf }, rectRadius: 0.36, line: { color: T.surf }, objectName: `chip-${i}` });
    s.addText([{ text: k + "   ", options: { fontSize: 18, bold: true, charSpacing: 1.5, color: T.amber, fontFace: HEAD } }, { text: v, options: { fontSize: 24, color: T.ink2, fontFace: BODY } }], { x: MX + dx, y: 6.95, w, h: 0.95, isTextBox: true, margin: 0, align: "center", valign: "middle" });
  });
  s.addShape(pres.ShapeType.line, { x: MX, y: 8.4, w: 15.5, h: 0, line: { color: T.line, width: 1 }, objectName: "rule" });
  s.addText([
    { text: "SUPERVISORS   ", options: { bold: true, fontSize: 22, charSpacing: 1.5, color: T.amber, fontFace: HEAD } },
    { text: "Lam Huu Khanh Phuong  ·  Tran Trong Huynh", options: { fontSize: 27, color: T.ink, fontFace: BODY } },
  ], { x: MX, y: 8.75, w: 15, h: 0.7, isTextBox: true, margin: 0 });
}

/* ======================= 2. TEAM ======================= */
{
  const s = slide("Team", "Team Members");
  [["Le Vu Phuong Hoa", "SE181951", "Leader"], ["Ngo Thanh Dat", "SE180026", "Member"], ["Tran Phu Thinh", "SE183355", "Member"], ["Uong Tuan Vu", "SE180241", "Member"]].forEach((m, i) => {
    const w = 4.2, x = MX + i * (w + 0.35), y = 2.75, A = 3.2;
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h: 7.5, fill: { color: i ? T.white : T.peachSoft }, rectRadius: 0.14, line: { color: i ? T.line : T.peach, width: 1 }, objectName: `member-${i}` });
    s.addShape(pres.ShapeType.ellipse, { x: x + w / 2 - A / 2, y: y + 0.7, w: A, h: A, fill: { color: i ? T.surf : T.peach }, line: { color: i ? T.line : T.orange, width: 1.25 }, objectName: `avatar-${i}` });
    const photo = { 0: "hoa", 1: "dat", 2: "thinh", 3: "vu" }[i];
    if (photo) s.addImage({ path: path.join(ROOT, "docs/slides/assets/team", photo + ".png"), x: x + w / 2 - A / 2, y: y + 0.7, w: A, h: A });
    else s.addText(m[0].split(" ").map((p) => p[0]).slice(-2).join(""), { x: x + w / 2 - A / 2, y: y + 0.55, w: A, h: A, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 34, bold: true, color: T.amber, fontFace: HEAD });
    s.addText(m[0], { x, y: y + 4.5, w, h: 0.8, isTextBox: true, margin: 0, align: "center", fontSize: 30, bold: true, color: T.ink, fontFace: HEAD });
    s.addText(m[1], { x, y: y + 5.5, w, h: 0.6, isTextBox: true, margin: 0, align: "center", fontSize: 24, color: T.body, fontFace: BODY });
    s.addText(m[2].toUpperCase(), { x, y: y + 6.3, w, h: 0.5, isTextBox: true, margin: 0, align: "center", fontSize: 20, bold: true, charSpacing: 1.5, color: i ? T.muted : T.orange, fontFace: HEAD });
  });
}

/* ======================= 3. CONTEXT ======================= */
{
  const s = slide("Context", "Context");
  const items = [
    "FPT University promotes Research-Based Learning for students.",
    "Most student research starts from an existing tabular dataset.",
    "Beginners struggle to turn data into a sound question, method and conclusion.",
    "AI tools answer fast, but their results are hard to verify.",
    "Existing tools (Julius AI, data-to-paper, AI Scientist-v2) cover only part of the work.",
  ];
  items.forEach((t, i) => {
    const y = 2.75 + i * 1.55;
    s.addShape(pres.ShapeType.rect, { x: MX, y, w: CW, h: 1.35, fill: { color: T.white }, line: { color: T.line, width: 0.75 } });
    s.addShape(pres.ShapeType.rect, { x: MX, y, w: 0.12, h: 1.35, fill: { color: T.orange }, line: { color: T.orange } });
    s.addText(t, { x: MX + 0.4, y, w: CW - 0.6, h: 1.35, isTextBox: true, margin: 0, valign: "middle", fontSize: 26, color: T.ink2, fontFace: BODY });
  });
}

/* ======================= 4. PROBLEM ======================= */
{
  const s = slide("Problem", "Problem");
  const pr = [
    ["01", "Researcher", T.orange, "Has a dataset but does not know how to clean it, what to ask or which method to use."],
    ["02", "Project Manager", "1F3A5F", "Cannot see who decided what, or check that a result comes from the right data."],
    ["03", "Admin", "5B6573", "Must control users, AI model keys and spending across all projects."],
  ];
  const pw = (CW - 2 * 0.45) / 3, py = 2.75, ph = 7.5;
  pr.forEach(([n, h, c, b], i) => {
    const x = MX + i * (pw + 0.45);
    s.addShape(pres.ShapeType.roundRect, { x, y: py, w: pw, h: ph, fill: { color: i ? T.white : T.peachSoft }, rectRadius: 0.14, line: { color: i ? T.line : T.orange, width: i ? 1 : 1.75 } });
    s.addImage({ path: path.join(ROOT, "docs/slides/assets/flow", ["researcher", "pm", "admin"][i] + ".png"), x: x + 0.55, y: py + 1.0, w: 1.8, h: 1.8 });
    s.addText(h, { x: x + 0.55, y: py + 2.85, w: pw - 1.1, h: 0.9, isTextBox: true, margin: 0, fontSize: 32, bold: true, color: T.ink, fontFace: HEAD, valign: "middle" });
    s.addText(b, { x: x + 0.55, y: py + 4.00, w: pw - 1.1, h: 3.8, isTextBox: true, margin: 0, fontSize: 26, color: T.body, fontFace: BODY, valign: "top", lineSpacingMultiple: 1.2 });
  });
}

/* ======================= 5. TARGET ======================= */
{
  const s = slide("Goal", "Design and Evaluate an AI Data Agent");
  const goals = [
    ["DESIGN", "AI Agent + Harness", "Agents profile the data and propose cleaning; the harness guards tools, asks for approval and records every step"],
    ["EVALUATION", "Benchmark", "The agent is measured on 32 tables against a baseline tool"],
  ];
  const w = (CW - 0.5) / 2;
  goals.forEach(([n, h, b], i) => {
    const x = MX + i * (w + 0.5), y = 3.85, f = i === 0;
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h: 5.3, fill: { color: f ? T.peachSoft : T.white }, rectRadius: 0.14, line: { color: f ? T.orange : T.line, width: f ? 1.75 : 1 }, objectName: `goal-${i}` });
    s.addImage({ path: path.join(ROOT, "docs/slides/assets/flow", ["system", "release"][i] + ".png"), x: x + 0.5, y: y + 0.6, w: 1.8, h: 1.8 });
    s.addText(n, { x: x + 2.7, y: y + 0.85, w: w - 3.2, h: 0.9, isTextBox: true, margin: 0, fontSize: 26, bold: true, charSpacing: 2, color: i < 1 ? T.orange : "1F3A5F", fontFace: HEAD });
    s.addText(h, { x: x + 2.7, y: y + 1.6, w: w - 3.2, h: 0.9, isTextBox: true, margin: 0, fontSize: 32, bold: true, color: T.ink, fontFace: HEAD, valign: "top" });
    s.addText(b, { x: x + 0.5, y: y + 2.9, w: w - 1, h: 1.9, isTextBox: true, margin: 0, fontSize: 26, color: T.body, fontFace: BODY, valign: "top", lineSpacingMultiple: 1.2 });
  });
}

/* ======================= INPUT ======================= */
{
  const s = slide("Input", "User-Provided Tabular Dataset");
  const F = (f) => path.join(ROOT, "docs/slides/assets/flow", f + ".png");
  // left: a drawn table as the illustration of a tabular dataset
  const lx = MX, ly = 2.75, lw = 8.6, lh = 7.5;
  s.addShape(pres.ShapeType.roundRect, { x: lx, y: ly, w: lw, h: lh, fill: { color: T.peachSoft }, rectRadius: 0.14, line: { color: T.orange, width: 1.5 } });
  s.addText("Tabular dataset", { x: lx + 0.5, y: ly + 0.35, w: lw - 1, h: 0.8, isTextBox: true, margin: 0, fontSize: 32, bold: true, color: T.ink, fontFace: HEAD });
  const cols = ["id", "age", "group", "outcome"], rows = [["1", "34", "A", "yes"], ["2", "51", "B", "no"], ["3", "28", "A", "yes"], ["4", "45", "B", "no"]];
  const tx = lx + 0.5, ty = ly + 1.4, cw = (lw - 1) / 4, rh = 0.78;
  const cells = [cols.map((c) => ({ text: c, options: { bold: true, color: T.white, fill: { color: "1F3A5F" }, fontFace: HEAD } }))]
    .concat(rows.map((r) => r.map((c) => ({ text: c, options: { color: T.ink2, fill: { color: T.white }, fontFace: BODY } }))));
  s.addTable(cells, { x: tx, y: ty, w: lw - 1, colW: [cw, cw, cw, cw], rowH: rh, fontSize: 22, align: "center", valign: "middle", border: { type: "solid", pt: 0.75, color: T.line } });
  s.addText([{ text: "Rows ", options: { bold: true, color: T.amber } }, { text: "are records, ", options: { color: T.ink2 } }, { text: "columns ", options: { bold: true, color: T.amber } }, { text: "are variables", options: { color: T.ink2 } }],
    { x: tx, y: ty + 5 * rh + 0.3, w: lw - 1, h: 0.6, isTextBox: true, margin: 0, fontSize: 24, fontFace: BODY });
  s.addText("Example formats: CSV, Excel, SPSS, Stata", { x: tx, y: ty + 5 * rh + 1.0, w: lw - 1, h: 0.55, isTextBox: true, margin: 0, fontSize: 22, italic: true, color: T.muted, fontFace: BODY });
  // right: what happens with it, with icons
  const steps = [
    ["researcher", "Upload", "The Researcher uploads the file in the project's Data Workspace"],
    ["handoff", "Add context", "An optional codebook or data documentation file"],
    ["system", "Profile", "The agent profiles the table before any cleaning starts"],
  ];
  const rx = lx + lw + 0.5, rw = CW - lw - 0.5, sh = 2.35;
  steps.forEach(([ic, h, d], i) => {
    const y = ly + i * (sh + 0.225);
    s.addShape(pres.ShapeType.roundRect, { x: rx, y, w: rw, h: sh, fill: { color: T.white }, rectRadius: 0.12, line: { color: T.line, width: 1 } });
    s.addImage({ path: F(ic), x: rx + 0.35, y: y + (sh - 1.5) / 2, w: 1.5, h: 1.5 });
    s.addText([{ text: h, options: { fontSize: 30, bold: true, color: T.ink, fontFace: HEAD, breakLine: true } }, { text: d, options: { fontSize: 22, color: T.body, fontFace: BODY } }],
      { x: rx + 2.15, y: y + 0.2, w: rw - 2.4, h: sh - 0.4, isTextBox: true, margin: 0, valign: "middle", lineSpacingMultiple: 1.1 });
  });
}

/* ======================= ACTOR FEATURES ======================= */
{
  const s = slide("Features", "Main Features");
  const head = [["Researcher", T.orange], ["Project Manager", "1F3A5F"], ["Admin", "5B6573"]];
  const rows = [
    ["Upload, profile, clean and hand off data", "Create projects and invite members", "Manage user accounts"],
    ["Choose the question and build hypotheses", "Approve Links between workspaces", "Manage AI model keys"],
    ["Complete the design and run experiments", "Lock the Protocol", "Set the spending ceiling"],
    ["Read Results and write conclusions", "Approve extra budget", "Read the cost ledger and audit log"],
    ["Create a Release Manifest and export", "Approve and share releases", "Monitor system health"],
  ];
  const w = (CW - 2 * 0.45) / 3, y0 = 2.75, h = 7.5;
  const icons = ["researcher", "pm", "admin"];
  head.forEach(([name, c], i) => {
    const x = MX + i * (w + 0.45);
    s.addShape(pres.ShapeType.roundRect, { x, y: y0, w, h, fill: { color: T.white }, rectRadius: 0.14, line: { color: T.line, width: 1 } });
    s.addImage({ path: path.join(ROOT, "docs/slides/assets/flow", icons[i] + ".png"), x: x + 0.5, y: y0 + 0.35, w: 1.5, h: 1.5 });
    s.addText(name, { x: x + 2.2, y: y0 + 0.35, w: w - 2.4, h: 1.5, isTextBox: true, margin: 0, valign: "middle", fontSize: 30, bold: true, color: c, fontFace: HEAD });
    rows.forEach((r, j) => {
      const yy = y0 + 2.05 + j * 1.05;
      s.addShape(pres.ShapeType.ellipse, { x: x + 0.5, y: yy + 0.33, w: 0.3, h: 0.3, fill: { color: c }, line: { color: c } });
      s.addText(r[i], { x: x + 1.0, y: yy, w: w - 1.25, h: 0.96, isTextBox: true, margin: 0, valign: "middle", fontSize: 24, color: T.ink2, fontFace: BODY });
    });
  });
}

/* ======================= CONTEXT DIAGRAM ======================= */
{
  const s = slide("Context", "System Context");
  fitImage(s, path.join(ROOT, "diagrams/12-context/System-Context-Diagram-slide.png"), 6586, 3766, MX - 0.6, 2.35, CW + 1.2, 8.7);
}

/* ======================= 8. ARCHITECTURE ======================= */
{
  const s = slide("Architecture", "System Architecture of BeyondAI-Scientist");
  const SI = (f) => path.join(ROOT, "docs/slides/assets/sad", f + ".png");
  const K = T.ink2;
  const dash = (x, y, w, h, n) => s.addShape(pres.ShapeType.rect, { x, y, w, h, fill: { color: T.white }, line: { color: T.muted, width: 1.25, dashType: "dash" }, objectName: n });
  const txt = (t, x, y, w, h, o = {}) => s.addText(t, Object.assign({ x, y, w, h, isTextBox: true, margin: 0, fontSize: 20, color: T.ink2, fontFace: BODY, valign: "middle" }, o));
  const icon = (ic, x, y, z) => {
    z = z || 0.62;
    if (typeof ic === "string") return s.addImage({ path: SI(ic), x, y, w: z, h: z });
    s.addShape(pres.ShapeType.rect, { x, y, w: z, h: z, fill: { color: ic[1] }, line: { color: ic[1] } });
    txt(ic[0], x, y, z, z, { align: "center", fontSize: 17, bold: true, color: T.white });
  };
  /* tier box like the sample: title, tier name, tech rows, rule, hosting row */
  const tier = (x, y, w, h, t, sub, rows, host) => {
    dash(x, y, w, h, `tier-${t}`);
    s.addText([{ text: t, options: { fontSize: 24, bold: true, color: T.ink, fontFace: HEAD, breakLine: true } }, { text: sub, options: { fontSize: 16, color: T.body } }], { x, y: y + 0.2, w, h: 0.9, isTextBox: true, margin: 0, align: "center", fontFace: BODY });
    rows.forEach(([ic, l], i) => { icon(ic, x + 0.5, y + 1.3 + i * 0.95); txt(l, x + 1.4, y + 1.3 + i * 0.95, w - 1.6, 0.62); });
    const hy = y + h - 1.1;
    s.addShape(pres.ShapeType.line, { x: x + 0.3, y: hy - 0.1, w: w - 0.6, h: 0, line: { color: T.ink2, width: 1 } });
    icon(host[0], x + 0.5, hy + 0.12); txt(host[1], x + 1.4, hy + 0.12, w - 1.6, 0.62);
  };
  /* labelled arrow; label sits on the line with a white mask */
  const ar = (x, y, w, h, t, lx, ly, lw) => {
    arrow(s, x, y, w, h, K);
    if (t) txt(t, lx, ly, lw, 0.36, { align: "center", fontSize: 15 });
  };
  const Y = 2.55, H = 5.5;
  /* actor */
  s.addImage({ path: SI("tb-user"), x: 1.45, y: 4.3, w: 1.2, h: 1.2 });
  txt("Users", 1.25, 5.6, 1.6, 0.45, { align: "center", fontSize: 20 });
  tier(4.6, Y, 4.3, H, "Frontend", "Presentation Tier", [["si-nextdotjs", "Next.js · React"], [["TS", "3178C6"], "TypeScript"], [["TW", "06B6D4"], "Tailwind CSS"]], ["di-dokploy", "Dokploy - Hosting"]);
  tier(10.2, Y, 4.3, H, "Backend", "Application Tier", [["si-fastapi", "FastAPI"], ["si-python", "Python"], ["si-openai", "OpenAI Agents SDK"]], ["di-dokploy", "Dokploy - Hosting"]);
  /* database with cylinder */
  const dx = 15.75, dy = 3.1, dw = 3.45;
  dash(dx, dy, dw, 4.4, "tier-db");
  s.addText([{ text: "Database", options: { fontSize: 24, bold: true, color: T.ink, fontFace: HEAD, breakLine: true } }, { text: "Data Tier", options: { fontSize: 16, color: T.body } }], { x: dx, y: dy + 0.15, w: dw, h: 0.9, isTextBox: true, margin: 0, align: "center", fontFace: BODY });
  s.addShape(pres.ShapeType.can, { x: dx + 0.35, y: dy + 1.1, w: dw - 0.7, h: 1.6, fill: { color: T.white }, line: { color: K, width: 1.25 }, objectName: "db-cylinder" });
  icon("si-postgresql", dx + 0.55, dy + 1.65, 0.6); txt("PostgreSQL", dx + 1.25, dy + 1.65, 1.9, 0.6, { fontSize: 18 });
  s.addShape(pres.ShapeType.line, { x: dx + 0.3, y: dy + 3.0, w: dw - 0.6, h: 0, line: { color: K, width: 1 } });
  icon("di-dokploy", dx + 0.4, dy + 3.3); txt("Dokploy - Hosting", dx + 1.1, dy + 3.3, 2.35, 0.62, { fontSize: 16 });
  /* arrows */
  ar(2.65, 4.95, 1.9, 0, "HTTPS Request", 2.7, 4.42, 1.8);
  ar(4.55, 5.45, -1.9, 0, "HTTPS Response", 2.7, 5.62, 1.8);
  ar(8.95, 4.95, 1.2, 0, "REST API", 8.95, 4.42, 1.2);
  ar(10.15, 5.45, -1.2, 0, "JSON · SSE", 8.9, 5.62, 1.3);
  ar(14.55, 4.95, 1.15, 0, "SQL Query", 14.5, 4.42, 1.25);
  ar(15.7, 5.45, -1.15, 0, "Query Result", 14.45, 5.62, 1.35);
  ar(11.1, Y + H + 0.05, 0, 1.15, "HTTPS", 9.9, 8.4, 1.0);
  ar(12.35, Y + H + 0.05, 0, 1.15, "API Request", 12.5, 8.4, 1.3);
  ar(13.95, Y + H + 1.2, 0, -1.15, "API Response", 14.1, 8.4, 1.5);
  /* external services: icon above name */
  const ex = 8.3, ey = 9.25, ew = 9.0;
  dash(ex, ey, ew, 1.75, "tier-ext");
  [["si-resend", "Email (Resend)"], ["si-openai", "LLM Provider"], ["si-google", "Google OAuth"], ["si-arxiv", "OpenAlex · arXiv"]].forEach(([ic, l], i) => {
    const cx = ex + 0.2 + i * 2.2; icon(ic, cx + 0.79, ey + 0.12, 0.55); txt(l, cx, ey + 0.72, 2.15, 0.4, { align: "center", fontSize: 16 });
  });
  txt("External Services", ex, ey + 1.25, ew, 0.4, { align: "center", fontSize: 18, bold: true, fontFace: HEAD, color: T.ink });
}

/* ======================= HARNESS ARCHITECTURE ======================= */
{
  const s = slide("Harness", "How Each Agent Runs Safely");
  const P = (f) => path.join(ROOT, "docs/slides/assets/flow", f + ".png");
  const t = (x, y, w, h, v, o = {}) => s.addText(v, Object.assign({ x, y, w, h, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 17, color: T.body, fontFace: BODY }, o));
  const C = { ctx: "4A5568", ctl: "C0392B", act: "2F855A", ver: "6B46C1", per: "B7791F" };
  /* main path: block arrow from (x1,y1) to (x2,y2) */
  const BA = (x1, y1, x2, y2, c) => {
    const L = Math.hypot(x2 - x1, y2 - y1), cx = (x1 + x2) / 2, cy = (y1 + y2) / 2;
    s.addShape(pres.ShapeType.rightArrow, { x: cx - L / 2, y: cy - 0.2, w: L, h: 0.4, rotate: Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI, fill: { color: c }, line: { color: "2D3748", width: 1 } });
  };
  /* return path: dashed line plus a filled triangle head; no shape flips so every viewer agrees */
  const RET = (x1, y1, x2, y2, c) => {
    const [ax, ay, bx, by] = x2 < x1 || y2 < y1 ? [x2, y2, x1, y1] : [x1, y1, x2, y2];
    s.addShape(pres.ShapeType.line, { x: ax, y: ay, w: bx - ax, h: by - ay, line: { color: c, width: 3, dashType: "dash" } });
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), z = 0.34;
    const hx = x2 - (dx / L) * z / 2, hy = y2 - (dy / L) * z / 2;
    s.addShape(pres.ShapeType.triangle, { x: hx - z / 2, y: hy - z / 2, w: z, h: z, rotate: Math.atan2(dx, -dy) * 180 / Math.PI, fill: { color: c }, line: { color: c } });
  };
  /* node block: icon, title, two-line description, centred on cx */
  const node = (ic, cx, y, title, desc, c) => {
    s.addImage({ path: P(ic), x: cx - 0.5, y, w: 1.0, h: 1.0 });
    t(cx - 2.2, y + 1.0, 4.4, 0.5, title, { fontSize: 25, bold: true, color: c, fontFace: HEAD });
    t(cx - 2.2, y + 1.5, 4.4, 0.7, desc, { valign: "top" });
  };
  /* harness boundary */
  s.addShape(pres.ShapeType.roundRect, { x: MX, y: 2.5, w: CW, h: 8.35, fill: { color: "FBFAF6" }, rectRadius: 0.2, line: { color: T.muted, width: 1.5, dashType: "dash" }, objectName: "harness-boundary" });
  t(MX + 0.35, 2.65, 4, 0.5, "HARNESS", { align: "left", fontSize: 22, bold: true, charSpacing: 2, color: T.ink2, fontFace: HEAD });
  /* model in the centre: x 8.05..12.45, y 5.6..7.6 */
  const MXL = 7.35, MXR = 11.75, MYT = 5.6, MYB = 7.6, MC = 9.55;
  s.addShape(pres.ShapeType.roundRect, { x: MXL, y: MYT, w: MXR - MXL, h: MYB - MYT, fill: { color: "D9DEE5" }, rectRadius: 0.15, line: { color: "2D3748", width: 2.5 }, objectName: "harness-model" });
  t(MXL, MYT + 0.25, MXR - MXL, 0.8, "Model", { fontSize: 34, bold: true, color: T.ink, fontFace: HEAD });
  t(MXL, MYT + 1.05, MXR - MXL, 0.6, "reasons → decides", { fontSize: 19, color: T.ink2 });
  /* nodes */
  node("protocol", MC, 2.65, "Context", "Pinned Skills, scoped inputs,\nsession memory", C.ctx);
  node("pm", 3.75, 5.15, "Control", "Tool guards, phase gates,\nhuman approvals", C.ctl);
  node("system", 16.3, 4.6, "Action", "Workspace and Skill tools,\nDocker sandbox", C.act);
  node("release", 16.3, 7.95, "Observe & Verify", "Data checks, AI reviewers,\nrun metrics", C.ver);
  node("handoff", MC, 8.55, "Persist", "Study Record, versioned objects,\nWorkspace Run", C.per);
  /* context and control feed the model */
  BA(MC, 4.95, MC, 5.55, C.ctx);
  BA(5.8, 6.6, 7.25, 6.6, C.ctl);
  /* action: tool calls out, results back */
  BA(11.85, 6.0, 14.2, 6.0, C.act);
  RET(14.2, 6.6, 11.85, 6.6, C.act);
  t(12.2, 6.72, 1.8, 0.5, "results back\nto context", { fontSize: 13 });
  /* observe and verify: diagonal pair */
  BA(11.85, 7.3, 15.1, 8.4, C.ver);
  RET(14.85, 8.95, 11.8, 7.9, C.ver);
  /* persist: writes down, reads up */
  BA(9.0, 7.7, 9.0, 8.5, C.per);
  t(7.8, 7.9, 1.0, 0.4, "writes", { fontSize: 15, align: "right" });
  RET(10.1, 8.5, 10.1, 7.7, C.per);
  t(10.3, 7.9, 1.0, 0.4, "reads", { fontSize: 15, align: "left" });
}

/* ======================= HUMAN IN THE LOOP ======================= */
{
  const s = slide("HITL", "Human in the Loop");
  const P = (f) => path.join(ROOT, "docs/slides/assets/flow", f + ".png");
  const t = (x, y, w, h, v, o = {}) => s.addText(v, Object.assign({ x, y, w, h, isTextBox: true, margin: 0, valign: "middle", fontSize: 19, color: T.body, fontFace: BODY }, o));
  /* one ring = the loop; people sit in the middle */
  const CX = 10, CY = 6.65, R = 3.05;
  s.addShape(pres.ShapeType.ellipse, { x: CX - R, y: CY - R, w: 2 * R, h: 2 * R, fill: { type: "none" }, line: { color: "E9B77A", width: 9 }, objectName: "hitl-ring" });
  /* direction marks on the ring, clockwise */
  [[CX, CY - R, 90], [CX + R, CY, 180], [CX, CY + R, 270], [CX - R, CY, 0]].forEach(([x, y, r]) => s.addShape(pres.ShapeType.triangle, { x: x - 0.25, y: y - 0.25, w: 0.5, h: 0.5, rotate: r, fill: { color: T.amber }, line: { color: T.amber } }));
  s.addImage({ path: P("researcher"), x: CX - 1.25, y: CY - 1.05, w: 1.15, h: 1.15 });
  s.addImage({ path: P("pm"), x: CX + 0.1, y: CY - 1.05, w: 1.15, h: 1.15 });
  t(CX - 1.8, CY + 0.25, 3.6, 0.55, "People decide", { align: "center", fontSize: 24, bold: true, color: T.ink, fontFace: HEAD });
  t(CX - 1.8, CY + 0.8, 3.6, 0.45, "Researcher · Project Manager", { align: "center", fontSize: 15, color: T.muted });
  /* four steps on the diagonals, text cards in the corners */
  const d = R * Math.SQRT1_2;
  const steps = [
    [-1, -1, "Agent proposes", "A cleaning step, a question\nor a design change", "2B6CB0"],
    [1, -1, "Human decides", "Approve, reject\nor choose an option", T.orange],
    [1, 1, "System records", "The decision is saved\nin the Study Record", "1F3A5F"],
    [-1, 1, "Agent continues", "Works only with the\napproved decision", "2F855A"],
  ];
  steps.forEach(([sx, sy, h, desc, c], i) => {
    const x = CX + sx * d, y = CY + sy * d, z = 0.95;
    s.addShape(pres.ShapeType.ellipse, { x: x - z / 2, y: y - z / 2, w: z, h: z, fill: { color: c }, line: { color: T.white, width: 3 } });
    t(x - z / 2, y - z / 2, z, z, String(i + 1), { align: "center", fontSize: 26, bold: true, color: T.white, fontFace: HEAD });
    const cw = 5.6, cx = sx > 0 ? x + 0.45 : x - 0.45 - cw, al = sx > 0 ? "left" : "right";
    t(cx + (sx > 0 ? 0.35 : 0), y - 0.85, cw - 0.35, 0.65, h, { align: al, fontSize: 28, bold: true, color: c, fontFace: HEAD });
    t(cx + (sx > 0 ? 0.35 : 0), y - 0.2, cw - 0.35, 1.05, desc, { align: al, valign: "top" });
  });
}

/* ======================= EVALUATION: two benchmark slides ======================= */
function kpis(s, k) {
  const w = (CW - 3 * 0.35) / 4;
  k.forEach(([v, l, d, f], i) => {
    const x = MX + (i % 4) * (w + 0.35), y = 2.75 + Math.floor(i / 4) * 3.85;
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h: 3.5, fill: { color: f ? T.peachSoft : T.white }, rectRadius: 0.12, line: { color: f ? T.orange : T.line, width: f ? 1.5 : 1 } });
    s.addText(v, { x: x + 0.3, y: y + 0.3, w: w - 0.6, h: 1.1, isTextBox: true, margin: 0, fontSize: 50, bold: true, color: f ? T.amber : T.ink, fontFace: HEAD, valign: "middle" });
    s.addText(l, { x: x + 0.3, y: y + 1.5, w: w - 0.6, h: 0.95, isTextBox: true, margin: 0, fontSize: 23, bold: true, color: T.ink2, fontFace: HEAD, valign: "top" });
    s.addText(d, { x: x + 0.3, y: y + 2.5, w: w - 0.6, h: 0.8, isTextBox: true, margin: 0, fontSize: 19, color: T.muted, fontFace: BODY, valign: "top" });
  });
}
{
  const s = slide("Evaluation", "Software Benchmark");
  kpis(s, [
    ["6–18 ms", "Issue and coverage checks", "On a 40,000-row table", true],
    ["31 ms", "Feature proposal", "Same table"],
    ["6.5 s", "Cleaning step proposal", "Per proposal, same table"],
    ["32 / 32", "Runs completed", "No failed or timed-out run"],
    ["$2.94", "Cost per table", "$94.00 for 32 tables", true],
    ["$2.04", "Cost per issue found", "Required issues only"],
    ["32 / 32", "User decision gate passed", "Every data change decided by the user"],
    ["32 / 32", "Integrity gates passed", "Data integrity, access, provenance"],
  ]);
}
{
  const s = slide("Evaluation", "AI Agent Benchmark");
  kpis(s, [
    ["46 / 46", "Required issues found", "Threshold at least 80%", true],
    ["0", "Forbidden reports", "Threshold 0"],
    ["2 / 20", "False alarms on clean tables", "95% CI 1–32%, target ≤ 10%"],
    ["0 / 20", "False confirmations", "On clean tables"],
    ["46 vs 7", "Issues found vs ydata-profiling", "Same tables and scorer", true],
    ["69 / 84", "Causes identified", "Manual review on 14 tables"],
    ["32", "Benchmark tables", "20 clean, 6 seeded, 6 public"],
    ["32 / 32", "Runs passed the quality gates", "No claim beyond the evidence"],
  ]);
}

/* ======================= 9-12. FLOWS (icon hub, sample style) ======================= */
/* nodes: L left, C centre, R right, B bottom = [icon, name]; edges: [key, number, label]
   keys: LC, CR (top row), RC, CL (return row), LB, RB (bottom) */
function hub(s, nodes, edges) {
  const F = (f) => path.join(ROOT, "docs/slides/assets/flow", f + ".png");
  const C = "2D3748";
  const ln = (x, y, w, h) => s.addShape(pres.ShapeType.line, { x, y, w, h, line: { color: C, width: 3 } });
  const ar = (x, y, w, h) => { const z = 0.22, hz = h === 0, sg = hz ? Math.sign(w) : Math.sign(h);
    ln(hz ? Math.min(x, x + w - sg * z) : x, hz ? y : Math.min(y, y + h - sg * z), hz ? Math.abs(w) - z : 0, hz ? 0 : Math.abs(h) - z);
    s.addShape(pres.ShapeType.triangle, { x: hz ? (sg > 0 ? x + w - z : x + w) : x - z / 2, y: hz ? y - z / 2 : (sg > 0 ? y + h - z : y + h), w: z, h: z, rotate: hz ? (sg > 0 ? 90 : 270) : (sg > 0 ? 180 : 0), fill: { color: C }, line: { color: C } }); };
  const num = (n, cx, cy) => { s.addShape(pres.ShapeType.ellipse, { x: cx - 0.3, y: cy - 0.3, w: 0.6, h: 0.6, fill: { color: "1F2A44" }, line: { color: "1F2A44" } });
    s.addText(String(n), { x: cx - 0.3, y: cy - 0.3, w: 0.6, h: 0.6, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 20, bold: true, color: T.white, fontFace: HEAD }); };
  const lab = (t, cx, y) => s.addText(t, { x: cx - 2.7, y, w: 5.4, h: 0.9, isTextBox: true, margin: 0, align: "center", valign: "middle", fontSize: 21, color: "1F2A44", fontFace: BODY });
  const pos = { L: [1.45, 3.15, 2.3, 5.55], C: [8.85, 2.35, 2.3, 4.75], R: [16.25, 3.15, 2.3, 5.55], B: [9.15, 7.55, 1.7, 9.35] };
  Object.entries(nodes).forEach(([k, [img, name]]) => { const [x, y, z, ny] = pos[k];
    s.addImage({ path: F(img), x, y, w: z, h: z });
    s.addText(name, { x: x + z / 2 - 2.6, y: ny, w: 5.2, h: 0.7, isTextBox: true, margin: 0, align: "center", fontSize: 30, bold: true, color: T.ink, fontFace: HEAD }); });
  const draw = {
    LC: (n, t) => { ar(4.1, 4.35, 4.4, 0); num(n, 6.3, 2.95); lab(t, 6.3, 3.35); },
    CR: (n, t) => { ar(11.5, 4.35, 4.4, 0); num(n, 13.7, 2.95); lab(t, 13.7, 3.35); },
    RC: (n, t) => { ln(10.4, 6.15, 4.75, 0); ar(10.4, 6.15, 0, -0.65); num(n, 13.4, 7.6); lab(t, 13.4, 6.3); },
    CL: (n, t) => { ln(9.6, 5.5, 0, 0.65); ar(9.6, 6.15, -5.5, 0); num(n, 6.6, 7.6); lab(t, 6.6, 6.3); },
    LB: (n, t) => { ln(2.6, 6.45, 0, 2.0); ar(2.6, 8.45, 6.2, 0); num(n, 5.7, 9.65); lab(t, 5.7, 8.6); },
    RB: (n, t) => { ln(17.4, 6.45, 0, 2.0); ar(17.4, 8.45, -6.2, 0); num(n, 14.3, 9.65); lab(t, 14.3, 8.6); },
  };
  edges.forEach(([k, n, t]) => draw[k](n, t));
}
{
  const s = slide("Main flow", "From Dataset to Release");
  hub(s, { L: ["researcher", "Researcher"], C: ["system", "BeyondAI-Scientist"], R: ["pm", "Project Manager"], B: ["release", "Approved Release"] }, [
    ["LC", 1, "Upload the dataset\nApprove each cleaning step"],
    ["CR", 2, "Send the data handoff\nand the Protocol"],
    ["RC", 3, "Approve the Link\nLock the Protocol"],
    ["CL", 4, "Run the experiments\nReturn the Results"],
    ["LB", 5, "Create a Release Manifest"],
    ["RB", 6, "Approve and share the release"],
  ]);
}
/* one flow per workspace: Data, Question, Design, Execution */
{
  const s = slide("Flow 1", "Data Workspace");
  hub(s, { L: ["researcher", "Researcher"], C: ["system", "BeyondAI-Scientist"], R: ["protocol", "Cleaned Dataset"], B: ["handoff", "Data Handoff"] }, [
    ["LC", 1, "Upload the dataset\nAdd a codebook"],
    ["CL", 2, "Profile and diagnose\nPropose cleaning steps"],
    ["CR", 3, "Apply the approved steps\nVerify the cleaned data"],
    ["RB", 4, "Publish the data handoff"],
  ]);
}
{
  const s = slide("Flow 2", "Question Workspace");
  hub(s, { L: ["researcher", "Researcher"], C: ["system", "BeyondAI-Scientist"], R: ["pm", "Project Manager"], B: ["protocol", "Hypotheses"] }, [
    ["LC", 1, "Accept the data handoff\nDescribe the problem"],
    ["CL", 2, "Survey the literature\nSuggest questions"],
    ["LB", 3, "Choose the question and hypotheses"],
    ["CR", 4, "AI critic reviews\nSend the handoff"],
    ["RC", 5, "Approve the Link\nto Design"],
  ]);
}
{
  const s = slide("Flow 3", "Design Workspace");
  hub(s, { L: ["researcher", "Researcher"], C: ["system", "BeyondAI-Scientist"], R: ["pm", "Project Manager"], B: ["protocol", "Locked Protocol"] }, [
    ["LC", 1, "Pick a hypothesis\nFill in the design steps"],
    ["CL", 2, "Check each step\nAI reviewers flag gaps"],
    ["CR", 3, "Submit the Protocol\nfor approval"],
    ["RB", 4, "Lock the Protocol"],
  ]);
}
{
  const s = slide("Flow 4", "Execution Workspace");
  hub(s, { L: ["researcher", "Researcher"], C: ["system", "BeyondAI-Scientist"], R: ["pm", "Project Manager"], B: ["release", "Approved Release"] }, [
    ["LC", 1, "Start the runs\nWrite the conclusions"],
    ["CL", 2, "Return the results\nRecord any deviation"],
    ["CR", 3, "Send the Run Package\nfor approval"],
    ["RB", 4, "Approve and share the release"],
    ["LB", 5, "Export as ZIP"],
  ]);
}

/* ======================= ACHIEVEMENTS ======================= */
{
  const s = slide("Achievements", "Achievements vs Objectives");
  const rows = [
    ["Design", "Four Workspaces (Data, Question, Design, Execution) built and running on one server"],
    ["AI Data Agent", "Agents run inside a harness: guarded tools, human approvals, every step recorded"],
    ["Automated Data Analysis", "The agent profiles, diagnoses and proposes cleaning; experiments run from a locked Protocol"],
    ["User-Provided Datasets", "CSV, Excel, SPSS and Stata uploads; the raw file is kept, each cleaned version is traceable"],
    ["Evaluation", "Benchmark targets met on 32 tables; 326 unit and 252 system test cases passed"],
  ];
  const head = ["Thesis title", "What we achieved"].map((t) => ({ text: t, options: { bold: true, color: T.white, fill: { color: "1F3A5F" }, fontFace: HEAD } }));
  const body = rows.map(([o, r]) => [
    { text: o, options: { bold: true, color: T.ink, fontFace: HEAD } },
    { text: r, options: { color: T.body, fontFace: BODY } },
  ]);
  s.addTable([head].concat(body), { x: MX, y: 2.75, w: CW, colW: [5.2, 12.65], rowH: [0.9].concat(rows.map(() => 1.3)), fontSize: 24, valign: "middle", margin: [0, 0.3, 0, 0.3], fill: { color: T.white }, border: { type: "solid", pt: 0.75, color: T.line } });
}

/* ======================= LIMITATIONS & NEXT STEPS ======================= */
{
  const s = slide("Limitations", "Limitations and Next Steps");
  const items = [
    ["Benchmark size", "Run on 32 tables; a final decision on false confirmations needs more clean tables", "Run 80 clean tables and a held-out set, then extend to the other Workspaces"],
    ["Paper writing", "The system cannot yet produce a complete research paper, an early goal of the project", "Finish the Paper stage so it drafts a full paper from the Run Package"],
    ["Tabular data only", "No image, audio or text datasets; no time series or survival analysis", "Widen the data types and task families"],
  ];
  const w = (CW - 2 * 0.45) / 3, y = 2.75, h = 7.5;
  items.forEach(([t, lim, nx], i) => {
    const x = MX + i * (w + 0.45);
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h, fill: { color: T.white }, rectRadius: 0.14, line: { color: T.line, width: 1 } });
    s.addText(t, { x: x + 0.5, y: y + 0.5, w: w - 1, h: 0.8, isTextBox: true, margin: 0, fontSize: 30, bold: true, color: T.ink, fontFace: HEAD });
    s.addText("LIMITATION", { x: x + 0.5, y: y + 1.6, w: w - 1, h: 0.45, isTextBox: true, margin: 0, fontSize: 17, bold: true, charSpacing: 2, color: "C0392B", fontFace: HEAD });
    s.addText(lim, { x: x + 0.5, y: y + 2.1, w: w - 1, h: 2.1, isTextBox: true, margin: 0, valign: "top", fontSize: 23, color: T.body, fontFace: BODY });
    s.addShape(pres.ShapeType.line, { x: x + 0.5, y: y + 4.35, w: w - 1, h: 0, line: { color: T.line, width: 1 } });
    s.addText("NEXT STEP", { x: x + 0.5, y: y + 4.6, w: w - 1, h: 0.45, isTextBox: true, margin: 0, fontSize: 17, bold: true, charSpacing: 2, color: "2F855A", fontFace: HEAD });
    s.addText(nx, { x: x + 0.5, y: y + 5.1, w: w - 1, h: 2.0, isTextBox: true, margin: 0, valign: "top", fontSize: 23, color: T.ink2, fontFace: BODY });
  });
}

/* ======================= CONCLUSION ======================= */
{
  const s = slide("Conclusion", "Conclusion");
    const pts = [
    ["shield", "The harness makes the agent safe", "Guarded tools and recorded steps keep the model within its limits"],
    ["handshake", "People make every decision", "The agent proposes; Researchers and Project Managers approve"],
    ["bar-chart", "The agent was measured, not assumed", "A benchmark with fixed targets shows what it can and cannot do"],
  ];
  const rh = 2.3, gap = 0.3, tw = 2.6;
  pts.forEach(([img, h, d], i) => {
    const y = 2.75 + i * (rh + gap);
    s.addShape(pres.ShapeType.roundRect, { x: MX, y, w: CW, h: rh, fill: { color: T.white }, rectRadius: 0.12, line: { color: T.line, width: 1 } });
    s.addImage({ path: path.join(ROOT, "docs/slides/assets/concl", img + ".png"), x: MX + 0.55, y: y + 0.4, w: 1.5, h: 1.5 });
    s.addText([{ text: h, options: { fontSize: 30, bold: true, color: T.ink, fontFace: HEAD, breakLine: true } }, { text: d, options: { fontSize: 24, color: T.body, fontFace: BODY } }],
      { x: MX + tw, y, w: CW - tw - 0.5, h: rh, isTextBox: true, margin: 0, valign: "middle", lineSpacingMultiple: 1.2 });
  });
}

/* ======================= 17. THANK YOU ======================= */
{
  N += 1;
  const s = pres.addSlide();
  s.background = { color: T.white };
  chrome(s, { n: N });
  s.addText("Thank You!", { x: MX, y: 3.6, w: CW, h: 2.4, isTextBox: true, margin: 0, align: "center", fontSize: 120, bold: true, color: T.ink, fontFace: HEAD });
  s.addShape(pres.ShapeType.rect, { x: W / 2 - 0.8, y: 6.2, w: 1.6, h: 0.08, fill: { color: T.orange }, line: { color: T.orange }, objectName: "ty-rule" });
  s.addText("BeyondAI-Scientist  ·  FA26SE115  ·  GFA26SE78", { x: MX, y: 6.6, w: CW, h: 0.6, isTextBox: true, margin: 0, align: "center", fontSize: 22, color: T.body, fontFace: BODY });
}

/* ======================= 16. Q&A ======================= */
{
  N += 1;
  const s = pres.addSlide();
  s.background = { color: T.white };
  chrome(s, { n: N });
  s.addText("QUESTIONS AND ANSWERS", { x: MX, y: 2.9, w: CW, h: 0.5, isTextBox: true, margin: 0, fontSize: 20, bold: true, charSpacing: 2.4, color: T.orange, fontFace: HEAD });
  s.addText("Q&A", { x: MX - 0.07, y: 3.4, w: 10, h: 2.6, isTextBox: true, margin: 0, fontSize: 150, bold: true, color: T.ink, fontFace: HEAD });
  s.addShape(pres.ShapeType.rect, { x: MX, y: 6.2, w: 1.6, h: 0.08, fill: { color: T.orange }, line: { color: T.orange }, objectName: "qa-rule" });
  s.addText("We welcome the Council's questions and feedback.", { x: MX, y: 6.55, w: CW, h: 0.6, isTextBox: true, margin: 0, fontSize: 24, color: T.body, fontFace: BODY });
}

pres.writeFile({ fileName: OUT }).then(() => console.log("wrote " + OUT));
