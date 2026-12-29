// Builds docs/Information_Security_Summary.pptx from stats.json.
// Run with NODE_PATH = a folder holding pptxgenjs + jszip, and PPTX_SKILL = the pptx skill folder.
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");
const S = require("./stats.json");

const THEME = {
  name: "Security Brown", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "2E2118", lt1: "FFFFFF", dk2: "4A2C17", lt2: "FAF4EA", accent1: "8B5A2B", accent2: "C49A6C", accent3: "4A2C17",
    accent4: "F0E3CF", accent5: "B5542F", accent6: "6B7A45", hlink: "8B5A2B", folHlink: "4A2C17" },
};
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Information Security: Protecting Data in a Connected World";
pres.author = "李希杰";
const C = pres.SchemeColor;
const K = { dark: C.text2, brown: C.accent1, tan: C.accent2, sand: C.accent4, cream: C.background2, white: C.background1, ink: C.text1, red: C.accent5 };
const GRID = "E3D3BA", MUTE = "6B5644";

pres.defineSlideMaster({ title: "DARK", background: { color: "4A2C17" }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 1.7, w: 7.6, h: 1.9, fontSize: 50, bold: true, color: K.white, valign: "bottom", align: "left", margin: 0 }, text: "" } },
  { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 3.85, w: 7.6, h: 2.6, fontSize: 20, color: K.sand, valign: "top", align: "left", margin: 0 }, text: "" } } ] });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.4, w: 12.1, h: 0.85, fontSize: 36, bold: true, color: K.dark, valign: "middle", align: "left", margin: 0 }, text: "" } },
  { text: { text: "Information Security · 李希杰 s25101330", options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: MUTE, margin: 0 } } } ],
  slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: MUTE, align: "right" } });

let s, n = 0;
const T = (o) => Object.assign({ isTextBox: true, fontSize: 16, color: K.ink, margin: 0, valign: "top" }, o);
const tx = (t, o) => s.addText(t, T(o));
const card = (x, y, w, h, fill) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill || K.cream }, line: { color: fill || K.cream }, objectName: "Card " + ++n });
const dot = (x, y, d, label, fill, size) => { s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill || K.brown }, line: { color: fill || K.brown }, objectName: "Circle " + ++n });
  tx(label, { x, y, w: d, h: d, align: "center", valign: "middle", bold: true, fontSize: size || 18, color: K.white }); };
const slide = (section, title, notes) => { s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section }); s.addText(title, { placeholder: "title" }); s.addNotes(notes); };
const table = (rows, o) => s.addTable(rows.map((r, i) => r.map((t, j) => ({ text: t, options: { bold: i === 0 || j === 0, color: i === 0 ? K.white : K.ink, fill: { color: i === 0 ? K.dark : i % 2 ? K.cream : K.white }, align: j ? "center" : "left", fontSize: 15 } }))),
  Object.assign({ border: { type: "solid", pt: 0.5, color: GRID }, valign: "middle", margin: 0.08 }, o));
const chartText = () => ({ catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", titleFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt",
  catAxisLabelColor: MUTE, valAxisLabelColor: MUTE, legendColor: MUTE, dataLabelColor: "2E2118", catAxisLabelFontSize: 13, valAxisLabelFontSize: 12, dataLabelFontSize: 13, legendFontSize: 13,
  valGridLine: { color: GRID, size: 0.5 }, catGridLine: { style: "none" }, showTitle: true, titleFontSize: 15, titleColor: "4A2C17" });
const padlock = (x, y, k) => { // drawn from shapes
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.55 * k, y, w: 1.9 * k, h: 2.6 * k, rectRadius: 0.9 * k, fill: { color: "4A2C17" }, line: { color: K.tan, width: 20 }, objectName: "Shackle" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: y + 1.35 * k, w: 3 * k, h: 2.3 * k, rectRadius: 0.25, fill: { color: K.tan }, line: { color: K.tan }, objectName: "Lock body" });
  s.addShape(pres.shapes.OVAL, { x: x + 1.2 * k, y: y + 1.95 * k, w: 0.6 * k, h: 0.6 * k, fill: { color: K.dark }, line: { color: K.dark }, objectName: "Keyhole" });
  s.addShape(pres.shapes.RECTANGLE, { x: x + 1.38 * k, y: y + 2.4 * k, w: 0.24 * k, h: 0.7 * k, fill: { color: K.dark }, line: { color: K.dark }, objectName: "Keyhole slot" }); };
const f = (x, k = 2) => x.toFixed(k), pct = (x, k = 1) => (x * 100).toFixed(k) + "%";
const ly = S.layers, st = S.study, last = ly.sim.length - 1;

// 1
pres.addSection({ title: "Introduction" });
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Introduction" });
s.addText("INFORMATION SECURITY", { placeholder: "title" });
s.addText([{ text: "Protecting Data in a Connected World", options: { fontSize: 26, color: K.white, breakLine: true } }, { text: " ", options: { fontSize: 12, breakLine: true } },
  { text: "李希杰  ·  s25101330", options: { bold: true } }], { placeholder: "body" });
padlock(9.2, 1.7, 1.1);
s.addNotes("Hello, my name is 李希杰 and my student ID is s25101330. My topic is information security: how we protect data in a connected world. In this presentation I will summarize my full paper. I will explain the main ideas, present a layered defense model, apply it to an imaginary campus, and show what two computer simulations can teach us about security.");

// 2
slide("Introduction", "Ordinary gaps cause extraordinary damage", "Why does this topic matter? In May 2017 the WannaCry ransomware affected at least 81 of 236 hospital trusts in England, and thousands of appointments were cancelled. An update that fixed the weakness already existed. In the same year, attackers took personal data on at least 145.5 million people from Equifax through an unpatched web application. Neither attack needed unknown technology. Ordinary protective steps were missing or late.");
[["81 of 236", "hospital trusts in England affected by WannaCry, May 2017", "The update that closed the weakness had been available for about two months.", "National Audit Office, 2017"],
 ["145.5 million", "people’s data taken in the Equifax breach, 2017", "Attackers entered through a web application that had not been patched.", "U.S. GAO, 2018 (“at least”)"]].forEach(([a, b, c, d], i) => {
  const x = 0.6 + i * 6.2; card(x, 1.6, 5.9, 4.2, i ? K.sand : K.cream);
  tx(a, { x: x + 0.4, y: 1.9, w: 5.1, h: 0.95, fontSize: 48, bold: true, color: K.brown, fontFace: "Cambria" });
  tx(b, { x: x + 0.4, y: 2.95, w: 5.1, h: 0.75, fontSize: 18, bold: true, color: K.dark });
  tx(c, { x: x + 0.4, y: 3.9, w: 5.1, h: 0.9, fontSize: 17 }); tx(d, { x: x + 0.4, y: 5.2, w: 5.1, h: 0.3, fontSize: 12, color: MUTE }); });
tx("Security is about decisions and habits, not only technology.", { x: 0.6, y: 6.1, w: 12.1, h: 0.5, fontSize: 19, italic: true, color: K.brown });

// 3
slide("Introduction", "The CIA triad: three goals of security", "Information security has three goals, called the CIA triad. Confidentiality means only authorized people can see information. Integrity means the information is accurate and has not been changed without permission. Availability means it is there when we need it. The goals can conflict. For example, locking an account after three wrong passwords protects confidentiality, but it may also lock out the real owner. Good security is a balance.");
[["C", "Confidentiality", "Only authorized people can see it", "Broken by: a stolen database"], ["I", "Integrity", "It is accurate and unaltered", "Broken by: a changed grade"], ["A", "Availability", "It is there when needed", "Broken by: ransomware"]].forEach(([l, h, d, b], i) => {
  const x = 0.6 + i * 4.1; card(x, 1.6, 3.9, 4.1, i === 1 ? K.sand : K.cream); dot(x + 1.4, 1.9, 1.1, l, i === 1 ? K.dark : K.brown, 34);
  tx(h, { x: x + 0.2, y: 3.2, w: 3.5, h: 0.5, align: "center", fontSize: 24, bold: true, color: K.dark });
  tx(d, { x: x + 0.3, y: 3.8, w: 3.3, h: 0.7, align: "center", fontSize: 17 }); tx(b, { x: x + 0.3, y: 4.85, w: 3.3, h: 0.5, align: "center", fontSize: 15, italic: true, color: MUTE }); });
tx("The goals can conflict: good security is a balance, not a pile of restrictions.", { x: 0.6, y: 6.1, w: 12.1, h: 0.5, fontSize: 19, italic: true, color: K.brown });

// 4
slide("Introduction", "From secret writing to shared networks", "The field has a long history. In 1949 Claude Shannon studied secrecy with mathematics. In 1970 the Ware report warned that shared computers need more than technical protection. In 1975 Saltzer and Schroeder wrote design principles such as least privilege, which we still use. In 1976 Diffie and Hellman introduced public-key cryptography. In 1988 the Morris worm disrupted the early internet. And in 2024 NIST published version 2.0 of its Cybersecurity Framework.");
s.addShape(pres.shapes.LINE, { x: 0.9, y: 3.55, w: 11.5, h: 0, line: { color: K.tan, width: 3 }, objectName: "Timeline" });
[["1949", "Shannon", "Mathematics of secrecy"], ["1970", "Ware report", "Risks of shared computers"], ["1975", "Saltzer & Schroeder", "Design principles"], ["1976", "Diffie & Hellman", "Public-key cryptography"], ["1988", "Morris worm", "Early internet disrupted"], ["2024", "NIST CSF 2.0", "Six security functions"]].forEach(([y, w, d], i) => {
  const x = 0.6 + i * 2.05; s.addShape(pres.shapes.OVAL, { x: x + 0.72, y: 3.3, w: 0.5, h: 0.5, fill: { color: i % 2 ? K.dark : K.brown }, line: { color: K.white, width: 2 }, objectName: "Year " + y });
  tx(y, { x, y: 2.45, w: 1.95, h: 0.6, align: "center", fontSize: 26, bold: true, color: K.dark, fontFace: "Cambria" });
  tx(w, { x, y: 4.1, w: 1.95, h: 0.65, align: "center", fontSize: 16, bold: true }); tx(d, { x, y: 4.8, w: 1.95, h: 0.7, align: "center", fontSize: 14, color: MUTE }); });
tx("The central principles have been known for decades. Applying them is the hard part.", { x: 0.6, y: 6.1, w: 12.1, h: 0.5, fontSize: 19, italic: true, color: K.brown });

// 5
pres.addSection({ title: "Key ideas" });
slide("Key ideas", "Cryptography protects data even in plain sight", `Cryptography gives us three tools. Symmetric encryption, such as AES, uses one shared secret key and is fast. Public-key encryption, such as RSA, uses a public key to lock and a private key to unlock, so strangers can communicate safely. A hash function, such as SHA-256, creates a fingerprint of data. I changed one character in a short message, and ${S.hash.diff} of the 256 output bits changed. This is called the avalanche effect, and it helps us detect tampering.`);
[["Symmetric", "One shared secret key", "Fast. Protects files and web traffic. Example: AES"], ["Public-key", "Public key locks, private key unlocks", "Lets strangers agree on a key and sign messages. Example: RSA"], ["Hash", "A fixed-length fingerprint", "Detects any change to the data. Example: SHA-256"]].forEach(([h, d, e], i) => {
  const x = 0.6 + i * 4.1; card(x, 1.55, 3.9, 2.5, i === 1 ? K.sand : K.cream); tx(h, { x: x + 0.3, y: 1.75, w: 3.3, h: 0.45, fontSize: 22, bold: true, color: K.dark });
  tx(d, { x: x + 0.3, y: 2.25, w: 3.3, h: 0.6, fontSize: 16, bold: true, color: K.brown }); tx(e, { x: x + 0.3, y: 2.9, w: 3.3, h: 1.0, fontSize: 15 }); });
card(0.6, 4.35, 12.1, 2.3, K.dark);
tx([{ text: `${S.hash.diff} / 256`, options: { fontSize: 40, bold: true, color: K.white, fontFace: "Cambria", breakLine: true } }, { text: "bits changed", options: { fontSize: 16, color: K.sand } }], { x: 0.95, y: 4.75, w: 3.1, h: 1.5, valign: "middle" });
tx([[S.hash.m1, S.hash.h1], [S.hash.m2, S.hash.h2]].flatMap(([m, h], i) => [{ text: `“${m}”`, options: { bold: true, fontSize: 16, color: K.white, breakLine: true } }, { text: h.slice(0, 48) + "…", options: { fontSize: 14, fontFace: "Courier New", color: K.sand, breakLine: i === 0 } }]), { x: 4.3, y: 4.6, w: 8.1, h: 1.8, valign: "middle" });

// 6
slide("Key ideas", "Longer passwords win", `This chart shows how long it would take to try every possible password at an assumed speed of ten billion guesses per second. Eight lowercase letters take only ${S.pw[0].fast}. Eight mixed characters last about ${S.pw[1].fast}. But twelve mixed characters, or six random words, would take far more than one hundred thousand years. This is only true for random passwords. A name plus a birth year is easy to guess, even if it is long. So use a password manager and turn on multi-factor login.`);
s.addChart(pres.charts.BAR, [{ name: "Entropy", labels: S.pw.map((p) => p.label).reverse(), values: S.pw.map((p) => +p.bits.toFixed(1)).reverse() }],
  Object.assign(chartText(), { x: 0.5, y: 1.45, w: 6.9, h: 5.2, barDir: "bar", barGapWidthPct: 45, chartColors: ["8B5A2B"], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", showLegend: false, title: "Strength of random passwords (bits of entropy)", valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 90, valGridLine: { style: "none" } }));
table([["Random password", "Time to try all*"]].concat(S.pw.map((p) => [p.label, p.fast])), { x: 7.8, y: 1.6, w: 4.9, colW: [2.4, 2.5], rowH: 0.48 });
tx("* At an assumed 10 billion guesses per second against a fast hash. A slow password hash makes each guess far more expensive.", { x: 7.8, y: 5.3, w: 4.9, h: 0.9, fontSize: 13, italic: true, color: MUTE });

// 7
slide("Key ideas", "People are targets and defenders", "Security also depends on people. Adams and Sasse showed in 1999 that users break rules when the rules do not fit their work. Whitten and Tygar found that most people in their test could not use an email encryption program correctly. Dhamija and colleagues reported that good phishing websites fooled 90 percent of participants. But training can help: Kumaraguru and colleagues built lessons and a game that improved people's ability to recognize phishing.");
card(0.6, 1.6, 4.4, 4.9, K.dark);
tx("90%", { x: 0.9, y: 2.2, w: 3.8, h: 1.5, fontSize: 80, bold: true, color: K.white, fontFace: "Cambria", align: "center" });
tx("of participants were deceived by good phishing websites in a 2006 experiment", { x: 1.0, y: 3.95, w: 3.6, h: 1.2, fontSize: 18, color: K.sand, align: "center" }); tx("Dhamija, Tygar & Hearst, 2006", { x: 1.0, y: 5.7, w: 3.6, h: 0.3, fontSize: 12, color: K.sand, align: "center" });
[["Rules must fit real work", "People bypass rules that block their jobs (Adams & Sasse, 1999)."], ["Tools must be usable", "Strong encryption fails if people cannot use it (Whitten & Tygar, 1999)."], ["Training can help", "Lessons and a game improved phishing recognition (Kumaraguru et al., 2010)."]].forEach(([h, d], i) => {
  const y = 1.6 + i * 1.7; card(5.4, y, 7.3, 1.5, i === 1 ? K.sand : K.cream); dot(5.7, y + 0.4, 0.7, String(i + 1), i === 1 ? K.dark : K.brown, 20);
  tx(h, { x: 6.7, y: y + 0.25, w: 5.7, h: 0.4, fontSize: 20, bold: true, color: K.dark }); tx(d, { x: 6.7, y: y + 0.72, w: 5.7, h: 0.6, fontSize: 16 }); });

// 8
pres.addSection({ title: "Model" });
slide("Model", "A layered model joins people, process, technology", "This is the model proposed in my paper. It uses three kinds of control: people, processes and technology. The controls form independent layers that prevent, detect, respond and recover. If one layer misses an attack, another can still stop it. Every control must support confidentiality, integrity or availability. The controls are chosen with a four-stage cycle: identify the risks, assess them, treat them, and monitor the results. Then the cycle begins again.");
[["People", "Awareness training\nClear reporting\nUsable rules"], ["Process", "Risk register\nAccess reviews\nIncident response"], ["Technology", "Filtering and patching\nMFA and encryption\nLogs and backups"]].forEach(([h, d], i) => {
  const x = 0.6 + i * 4.1; card(x, 1.5, 3.9, 2.2, i === 1 ? K.sand : K.cream); tx(h, { x: x + 0.3, y: 1.65, w: 3.3, h: 0.5, fontSize: 22, bold: true, color: K.dark, align: "center" }); tx(d, { x: x + 0.3, y: 2.25, w: 3.3, h: 1.3, fontSize: 17, align: "center" }); });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 3.95, w: 12.1, h: 0.7, rectRadius: 0.1, fill: { color: K.brown }, line: { color: K.brown }, objectName: "Layers" });
tx("Independent layers:  Prevent  →  Detect  →  Respond  →  Recover", { x: 0.6, y: 3.95, w: 12.1, h: 0.7, align: "center", valign: "middle", fontSize: 20, bold: true, color: K.white });
[["Identify", "assets and threats"], ["Assess", "likelihood × impact"], ["Treat", "reduce, share, avoid, accept"], ["Monitor", "measure, then repeat"]].forEach(([h, d], i) => {
  const x = 0.6 + i * 3.07; card(x, 4.95, 2.8, 1.6, K.cream); dot(x + 0.2, 5.15, 0.55, String(i + 1), K.dark, 16); tx(h, { x: x + 0.9, y: 5.2, w: 1.8, h: 0.45, fontSize: 19, bold: true, color: K.dark }); tx(d, { x: x + 0.2, y: 5.85, w: 2.45, h: 0.6, fontSize: 14 }); });

// 9
slide("Model", "Applying the model to an imaginary campus", `I applied the model to a hypothetical campus. Each risk gets a score: likelihood times impact, from one to five each. Phishing of staff accounts has the highest score, twenty, so we treat it first. Training and multi-factor login reduce the likelihood. Encryption reduces the impact: a lost laptop is still lost, but nobody can read the data. In total the score falls from ${S.risk_tot[0]} to ${S.risk_tot[1]}. It never reaches zero, so someone must accept the remaining risk. The ratings are my own examples.`);
table([["Asset", "Threat", "Before", "Main controls", "After"]].concat(S.risk.map((r) => [r.asset, r.threat, String(r.r0), r.ctl, String(r.r1)])), { x: 0.6, y: 1.55, w: 12.1, colW: [2.6, 3.1, 1.1, 4.2, 1.1], rowH: 0.58 });
card(0.6, 5.35, 12.1, 1.3, K.sand);
tx(`${S.risk_tot[0]} → ${S.risk_tot[1]}`, { x: 0.95, y: 5.35, w: 2.9, h: 1.3, fontSize: 38, bold: true, color: K.brown, fontFace: "Cambria", valign: "middle" });
tx("Total risk score. It never reaches zero: the remaining risk must be accepted openly. Hypothetical campus; ratings (1–5) assigned for illustration.", { x: 4.0, y: 5.35, w: 8.4, h: 1.3, fontSize: 16, valign: "middle" });

// 10
pres.addSection({ title: "Simulations" });
slide("Simulations", "Layers work best when they are independent", `My first simulation sent one hundred thousand simulated attacks through four layers. With independent layers, only ${pct(ly.sim[last], 1)} passed all four. Then I added a shared weakness, such as a stolen administrator account, to five percent of the attacks. The breach rate rose to about ${pct(ly.sim_dep[last], 1)}, roughly three times higher. The lesson is that layers should not depend on the same account, vendor or person. Please remember that these data are simulated and the effectiveness values are assumptions.`);
s.addChart(pres.charts.BAR, [{ name: "Independent layers", labels: ly.names.map((x, i) => (i ? "+ " : "") + x), values: ly.sim.map((v) => +(v * 100).toFixed(2)) }, { name: "5% shared weakness", labels: ly.names.map((x, i) => (i ? "+ " : "") + x), values: ly.sim_dep.map((v) => +(v * 100).toFixed(2)) }],
  Object.assign(chartText(), { x: 0.5, y: 1.45, w: 7.9, h: 5.2, barDir: "col", barGapWidthPct: 50, chartColors: ["8B5A2B", "C49A6C"], showLegend: true, legendPos: "b", showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: '0.0"%"', valAxisHidden: true, valGridLine: { style: "none" }, title: "Attacks still getting through (%)" }));
[[pct(ly.sim[last], 1), "pass four independent layers", K.cream], [pct(ly.sim_dep[last], 1), "pass when 5% of attacks share one weakness", K.sand], [`≈ ${f(ly.ratio, 1)}×`, "higher breach rate from the shared weakness", K.cream]].forEach(([a, b, c], i) => {
  const y = 1.55 + i * 1.5; card(8.8, y, 3.9, 1.3, c); tx(a, { x: 9.0, y, w: 1.6, h: 1.3, fontSize: 28, bold: true, color: K.brown, valign: "middle", fontFace: "Cambria" }); tx(b, { x: 10.65, y, w: 1.95, h: 1.3, fontSize: 14, valign: "middle" }); });
tx(`Simulated: ${ly.n.toLocaleString("en-US")} attacks per scenario. Layer effectiveness (80%, 60%, 90%, 50%) is assumed.`, { x: 8.8, y: 6.1, w: 3.9, h: 0.6, fontSize: 12, italic: true, color: MUTE });

// 11
slide("Simulations", "Training helps, but not perfectly", `The second simulation compared thirty trained and thirty untrained students, who judged twenty messages before and after. Before training, the difference was not significant, p equals point one zero eight. Afterward, the trained group scored ${f(st.post_t.mean, 1)} and the control group ${f(st.post_c.mean, 1)}, which is significant. Because the groups did not start equal, I also compared the gains: ${f(st.gain_t, 1)} points against ${f(st.gain_c, 1)}, still significant. But the trained group still missed about five messages in twenty, so training cannot be the only defense. These data are simulated.`);
s.addChart(pres.charts.BAR, [{ name: "Training group", labels: ["Before", "After"], values: [st.pre_t.mean, st.post_t.mean] }, { name: "Control group", labels: ["Before", "After"], values: [st.pre_c.mean, st.post_c.mean] }],
  Object.assign(chartText(), { x: 0.5, y: 1.45, w: 6.4, h: 5.2, barDir: "col", barGapWidthPct: 60, chartColors: ["8B5A2B", "C49A6C"], showLegend: true, legendPos: "b", showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", valAxisMinVal: 0, valAxisMaxVal: 20, valAxisMajorUnit: 5, title: "Mean correct answers out of 20" }));
const p3 = (p) => (p < 0.001 ? "< .001" : p.toFixed(3).replace("0.", "."));
table([["Comparison", "Difference", "t(58)", "p"], ["Before", f(st.pre.diff), f(st.pre.t), p3(st.pre.p)], ["After", f(st.post.diff), f(st.post.t), p3(st.post.p)], ["Gain", f(st.gain.diff), f(st.gain.t), p3(st.gain.p)]], { x: 7.3, y: 1.6, w: 5.4, colW: [1.6, 1.4, 1.2, 1.2], rowH: 0.55 });
card(7.3, 4.2, 5.4, 1.75, K.sand);
tx([{ text: "Not equal at the start", options: { bold: true, fontSize: 18, color: K.dark, breakLine: true } }, { text: "The trained group began slightly ahead by chance, so the gain is the fairer comparison.", options: { fontSize: 16 } }], { x: 7.6, y: 4.4, w: 4.8, h: 1.4 });
tx("Simulated data: 30 students per group. The training effect was set in advance.", { x: 7.3, y: 6.15, w: 5.4, h: 0.5, fontSize: 12, italic: true, color: MUTE });

// 12
pres.addSection({ title: "Discussion" });
slide("Discussion", "Four beliefs that weaken security", "Here are four common misconceptions. First, we are too small to be a target. Much malicious software spreads automatically. Second, encryption solves everything. It cannot help when an authorized account is stolen. Third, a padlock icon means a site is safe. It only means the connection is encrypted; the owner may still be a criminal. Fourth, secret designs are safer. Experts recommend open design, where security depends on protecting the key.");
[["“We are too small to be a target”", "Much malicious software spreads automatically and does not choose."], ["“Encryption solves everything”", "It cannot help when an authorized account is stolen."], ["“The padlock means the site is safe”", "It shows an encrypted connection, not an honest owner."], ["“Secret designs are safer”", "Protect the key, not the method (Saltzer & Schroeder, 1975)."]].forEach(([h, d], i) => {
  const x = 0.6 + (i % 2) * 6.2, y = 1.6 + Math.floor(i / 2) * 2.55; card(x, y, 5.9, 2.25, i === 0 || i === 3 ? K.cream : K.sand); dot(x + 0.3, y + 0.4, 0.75, "✗", K.red, 22);
  tx(h, { x: x + 1.3, y: y + 0.35, w: 4.4, h: 0.8, fontSize: 20, bold: true, color: K.dark, valign: "middle" }); tx(d, { x: x + 1.3, y: y + 1.25, w: 4.4, h: 0.8, fontSize: 16 }); });

// 13
pres.addSection({ title: "Conclusion" });
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Conclusion" });
s.addText("Security is a process, not a product", { placeholder: "title", fontSize: 44 });
s.addText(["Use a password manager and long passwords", "Turn on multi-factor login", "Install updates and keep an offline backup", "Pause before acting on urgent messages"].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < 3, paraSpaceAfter: 8 } })), { placeholder: "body" });
padlock(9.2, 1.7, 1.1);
s.addNotes("To conclude, no single control is enough. Several imperfect layers can be strong together, but shared weaknesses remove much of that strength, and training helps without being sufficient. For everyday life, I recommend four habits: use a password manager, turn on multi-factor login, install updates and keep a backup, and pause before acting on urgent messages. Security is a process, not a product, and every one of us is part of it. Thank you for listening.");

// 14
slide("Conclusion", "Key references", "These are the main references behind my paper. The complete list of twenty-three sources is in the full paper, which is linked on my website together with these slides and a short quiz. Thank you.");
const refs = ["Adams, A., & Sasse, M. A. (1999). Users are not the enemy.", "Anderson, R. (2020). Security engineering (3rd ed.).", "Dhamija, R., Tygar, J. D., & Hearst, M. (2006). Why phishing works.", "Diffie, W., & Hellman, M. E. (1976). New directions in cryptography.",
  "Kumaraguru, P., et al. (2010). Teaching Johnny not to fall for phish.", "National Audit Office. (2017). Investigation: WannaCry cyber attack and the NHS.", "NIST. (2024). The NIST Cybersecurity Framework (CSF) 2.0.", "Saltzer, J. H., & Schroeder, M. D. (1975). The protection of information in computer systems.", "U.S. GAO. (2018). Data protection: Actions taken by Equifax and federal agencies (GAO-18-559)."];
tx(refs.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < refs.length - 1 } })), { x: 0.6, y: 1.55, w: 8.1, h: 5.1, fontSize: 16, paraSpaceAfter: 9 });
card(9.1, 1.6, 3.6, 2.6, K.sand);
tx([{ text: "Source", options: { bold: true, fontSize: 20, color: K.dark, breakLine: true } }, { text: "Summary of the full paper “Information Security: Protecting Data in a Connected World” by 李希杰 (s25101330).", options: { fontSize: 15 } }], { x: 9.4, y: 1.85, w: 3.0, h: 2.1 });

(async () => {
  const out = path.resolve(__dirname, "..", "docs", "Information_Security_Summary.pptx");
  await pres.writeFile({ fileName: out }); await applyTheme(out, THEME); console.log("wrote", out);
})();
