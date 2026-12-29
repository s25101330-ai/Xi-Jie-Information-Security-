"""Builds _source/paper.html from abstract.txt and sec_core.py.
Then: python html_to_pdf.py paper.html ../docs/Information_Security_Full_Paper.pdf"""
import math, os
from sec_core import build, RATE

HERE = os.path.dirname(os.path.abspath(__file__))
d = build()
L, S, H, PW, R = d['layers'], d['study'], d['hash'], d['pw'], d['risk']
ABSTRACT = open(os.path.join(HERE, 'abstract.txt'), encoding='utf-8-sig').read().strip()
DARK, BROWN, TAN, SAND, INK = '#4a2c17', '#8b5a2b', '#c49a6c', '#f0e3cf', '#2e2118'


def f(x, k=2): return f'{x:.{k}f}'
def pc(x, k=1): return f'{x*100:.{k}f}%'
def pv(p): return '&lt; .001' if p < .001 else '= ' + f(p, 3).lstrip('0')
def pt(p): return '&lt; .001' if p < .001 else f(p, 3).lstrip('0')


# ------------------------------------------------------------ SVG helpers
def svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Arial, sans-serif" font-size="9" fill="{INK}">'
            f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{BROWN}"/></marker></defs>{body}</svg>')


def box(x, y, w, h, t, sub='', fill=SAND, col=DARK, fs=10):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{DARK}"/>'
    ty = y + h / 2 + (3.5 if not sub else -2)
    s += f'<text x="{x+w/2}" y="{ty}" text-anchor="middle" font-weight="bold" fill="{col}" font-size="{fs}">{t}</text>'
    if sub: s += f'<text x="{x+w/2}" y="{ty+12}" text-anchor="middle" font-size="7.8" fill="{col}">{sub}</text>'
    return s


def arrow(a, b, c, e, dash=''):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{e}" stroke="{BROWN}" stroke-width="1.4" marker-end="url(#ar)" {dash}/>'


def fig_cia():
    s = f'<polygon points="170,42 62,190 278,190" fill="{SAND}" stroke="{BROWN}" stroke-width="2"/>'
    s += f'<text x="170" y="138" text-anchor="middle" font-size="12" font-weight="bold" fill="{DARK}">Information</text>'
    s += f'<text x="170" y="152" text-anchor="middle" font-size="9">at rest · in transit · in use</text>'
    s += box(108, 8, 124, 36, 'Confidentiality', 'only the right people can see it')
    s += box(4, 182, 124, 36, 'Integrity', 'it is accurate and unaltered')
    s += box(212, 182, 124, 36, 'Availability', 'it is there when needed')
    return svg(340, 226, s)


def fig_crypto():
    s = ''
    for y, k1, k2, lab in [(20, 'shared secret key', 'same secret key', '(a) Symmetric encryption, e.g. AES'),
                           (118, "receiver's PUBLIC key", "receiver's PRIVATE key", '(b) Public-key encryption, e.g. RSA')]:
        s += f'<text x="4" y="{y-7}" font-weight="bold" fill="{DARK}">{lab}</text>'
        for x, t, fill, c in [(4, 'Plaintext', 'white', DARK), (92, 'Encrypt', BROWN, 'white'), (180, 'Ciphertext', SAND, DARK), (268, 'Decrypt', BROWN, 'white')]:
            s += box(x, y, 66, 26, t, fill=fill, col=c, fs=9)
        for x in (70, 158, 246): s += arrow(x + 2, y + 13, x + 19, y + 13)
        for x, k in ((125, k1), (301, k2)):
            s += f'<text x="{min(x, 292)}" y="{y+56}" text-anchor="middle" font-size="8.2" font-style="italic">{k}</text>' + arrow(x, y + 46, x, y + 30)
    return svg(340, 182, s)


def fig_cycle():
    p = [(115, 6, 'Identify', 'assets, threats, weaknesses'), (206, 78, 'Assess', 'likelihood × impact'),
         (115, 150, 'Treat', 'reduce, share, avoid, accept'), (8, 78, 'Monitor', 'measure and review')]
    s = ''.join(box(x, y, 126, 36, t, u) for x, y, t, u in p)
    s += arrow(243, 26, 268, 74) + arrow(268, 116, 245, 164) + arrow(113, 168, 72, 118) + arrow(72, 76, 111, 28)
    s += f'<text x="170" y="100" text-anchor="middle" font-style="italic" fill="{BROWN}" font-size="8">continuous</text>'
    return svg(340, 194, s)


def fig_model():
    s = ''
    cols = [('PEOPLE', ['Awareness training', 'Clear reporting', 'Usable rules']), ('PROCESS', ['Risk register', 'Access reviews', 'Incident response']),
            ('TECHNOLOGY', ['Filtering, patching', 'MFA, encryption', 'Logs and backups'])]
    for i, (h, it) in enumerate(cols):
        x = 4 + i * 114
        s += f'<rect x="{x}" y="4" width="104" height="92" rx="8" fill="{SAND}" stroke="{DARK}"/>' + box(x, 4, 104, 24, h, fill=DARK, col='white')
        for k, t in enumerate(it): s += f'<text x="{x+52}" y="{46+k*18}" text-anchor="middle">{t}</text>'
        s += arrow(x + 52, 98, x + 52, 118)
    s += box(4, 121, 332, 30, 'Independent layers: Prevent → Detect → Respond → Recover', fill=BROWN, col='white')
    s += arrow(170, 153, 170, 170) + box(70, 173, 200, 32, 'Confidentiality · Integrity · Availability', fs=9.2)
    return svg(340, 209, s)


def fig_pw():
    x0, x1 = 112, 326
    X = lambda v: x0 + v / 16 * (x1 - x0)
    s = ''
    marks = [(0, '1 s'), (math.log10(86400), '1 day'), (math.log10(31557600), '1 yr'), (math.log10(31557600e6), '1M yr')]
    for v, t in marks:
        s += f'<line x1="{X(v):.1f}" y1="6" x2="{X(v):.1f}" y2="146" stroke="#dccbb2" stroke-width=".7"/><text x="{X(v):.1f}" y="158" text-anchor="middle">{t}</text>'
    for i, p in enumerate(PW):
        y = 10 + i * 23
        s += f'<text x="{x0-6}" y="{y+12}" text-anchor="end">{p["label"]}</text>'
        s += f'<rect x="{x0}" y="{y}" width="{X(p["log10sec"])-x0:.1f}" height="16" fill="{BROWN if p["bits"]>70 else TAN}"/>'
    s += f'<text x="{(x0+x1)/2}" y="173" text-anchor="middle" font-size="9.5">Time to try every combination (log scale)</text>'
    return svg(340, 178, s)


def fig_layers():
    x0, x1, y0, y1 = 40, 332, 26, 150
    lo = -3
    Y = lambda v: y1 - (math.log10(v) - lo) / -lo * (y1 - y0)
    s = ''
    for v, t in [(1, '100%'), (.1, '10%'), (.01, '1%'), (.001, '0.1%')]:
        s += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="#dccbb2" stroke-width=".7"/><text x="{x0-4}" y="{Y(v)+3:.1f}" text-anchor="end">{t}</text>'
    for i, n in enumerate(L['names']):
        c = x0 + 38 + i * 72
        for k, (arr, col) in enumerate(((L['sim'], BROWN), (L['sim_dep'], TAN))):
            v = arr[i]; x = c - 27 + k * 27
            s += f'<rect x="{x}" y="{Y(v):.1f}" width="26" height="{y1-Y(v):.1f}" fill="{col}"/><text x="{x+13}" y="{Y(v)-3:.1f}" text-anchor="middle" font-size="7.6">{pc(v)}</text>'
        s += f'<text x="{c}" y="{y1+12}" text-anchor="middle" font-size="8">{"+ " if i else ""}{n}</text>'
    s += f'<rect x="64" y="6" width="8" height="8" fill="{BROWN}"/><text x="76" y="13.5">Independent layers</text><rect x="180" y="6" width="8" height="8" fill="{TAN}"/><text x="192" y="13.5">5% shared weakness</text>'
    s += f'<text x="{(x0+x1)/2}" y="{y1+27}" text-anchor="middle" font-size="9.5">Layers added from left to right</text>'
    return svg(340, 181, s)


def fig_study():
    x0, x1, y0, y1 = 36, 330, 24, 150
    Y = lambda v: y1 - v / 20 * (y1 - y0)
    s = ''
    for v in (0, 5, 10, 15, 20):
        s += f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#dccbb2" stroke-width=".7"/><text x="{x0-4}" y="{Y(v)+3}" text-anchor="end">{v}</text>'
    for c, lab, a, b in ((110, 'Before', 'pre_t', 'pre_c'), (256, 'After', 'post_t', 'post_c')):
        for x, key, col in ((c - 42, a, BROWN), (c + 2, b, TAN)):
            m, sd = S[key]['mean'], S[key]['sd']; X = x + 20
            s += f'<rect x="{x}" y="{Y(m):.1f}" width="40" height="{y1-Y(m):.1f}" fill="{col}"/>'
            s += f'<path d="M{X},{Y(m+sd):.1f} V{Y(m-sd):.1f} M{X-5},{Y(m+sd):.1f} h10 M{X-5},{Y(m-sd):.1f} h10" stroke="{INK}" fill="none"/>'
            s += f'<text x="{X}" y="{y1-6}" text-anchor="middle" font-weight="bold" fill="{"white" if col==BROWN else INK}">{f(m,1)}</text>'
        s += f'<text x="{c}" y="{y1+13}" text-anchor="middle" font-size="9.5">{lab}</text>'
    s += f'<rect x="90" y="5" width="8" height="8" fill="{BROWN}"/><text x="102" y="12.5">Training group</text><rect x="196" y="5" width="8" height="8" fill="{TAN}"/><text x="208" y="12.5">Control group</text>'
    s += f'<text x="12" y="{(y0+y1)/2}" text-anchor="middle" transform="rotate(-90 12 {(y0+y1)/2})">Correct out of 20</text>'
    return svg(340, 168, s)


def fig(n, body, cap): return f'<figure>{body}<figcaption>Figure {n}: {cap}</figcaption></figure>'


def table(n, cap, head, rows, note=''):
    return (f'<div class="tbl"><table><caption>Table {n}: {cap}</caption><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>' + (f'<p class="note">Note: {note}</p>' if note else '') + '</div>')


T_pw = table(2, 'Search space of randomly chosen passwords', ['Password type', 'Entropy (bits)', 'Fast hash', 'Slow hash'],
             [[p['label'], f(p['bits'], 1), p['fast'], p['slow']] for p in PW],
             'time to try every combination, assuming 10<sup>10</sup> guesses per second (fast hash) or 10<sup>4</sup> (slow hash). On average an attacker needs half this time.')
T_risk = table(1, 'Risk register of a hypothetical campus (L = likelihood, I = impact)', ['Asset and threat', 'L×I', 'Main controls', 'After'],
               [[f"<b>{r['asset']}</b><br>{r['threat']}", f"{r['l0']}×{r['i0']} = <b>{r['r0']}</b>", r['ctl'], f"{r['l1']}×{r['i1']} = <b>{r['r1']}</b>"] for r in R],
               'ratings on 1–5 scales were assigned by the author for illustration.')
T_lay = table(3, 'Attacks that pass each added layer', ['After layer', 'Stops', 'Formula', 'Simulated', 'Shared weakness'],
              [[n, f'{e*100:.0f}%', pc(t), pc(s_, 2), pc(q, 2)] for n, e, t, s_, q in zip(L['names'], L['eff'], L['theory'], L['sim'], L['sim_dep'])],
              f'{L["n"]:,} simulated attacks per scenario; effectiveness values are assumptions.')


def srow(lab, a, b, t):
    return [lab, f"{f(S[a]['mean'])} ({f(S[a]['sd'])})", f"{f(S[b]['mean'])} ({f(S[b]['sd'])})", f(t['t']), pt(t['p'])]


T_st = table(4, 'Simulated training study: mean score (SD) and t-tests', ['Test', 'Training', 'Control', 't', 'p'],
             [srow('Before', 'pre_t', 'pre_c', S['pre']), srow('After', 'post_t', 'post_c', S['post']),
              ['Gain', f"+{f(S['gain_t'])}", f"+{f(S['gain_c'])}", f(S['gain']['t']), pt(S['gain']['p'])]], 'n = 30 per group, df = 58, maximum score 20. Simulated data.')

CSS = f"""
@page {{ size:A4; margin:20mm 17mm 18mm 17mm;
 @top-left {{ content:"Information Security: Protecting Data in a Connected World"; font:italic 8.5pt 'Times New Roman'; color:#555; }}
 @top-right {{ content:"李希杰 · s25101330"; font:8.5pt 'Times New Roman','Microsoft YaHei'; color:#555; }}
 @bottom-center {{ content:counter(page); font:bold 9pt 'Times New Roman'; }} }}
@page :first {{ @top-left {{ content:"Course Research Paper · Information Security"; }} @top-right {{ content:"December 2026"; }} }}
html {{ font-family:'Times New Roman','Microsoft YaHei',serif; font-size:10.4pt; color:#111; }} body {{ margin:0; }}
.title-block {{ text-align:center; margin:8mm 0 5mm; }} h1 {{ font-size:21pt; margin:0 0 6mm; color:{DARK}; line-height:1.2; }}
h1 .sub {{ font-size:14pt; }} .author {{ font-size:13pt; font-weight:bold; }} .affil {{ font-size:10pt; margin-top:1.5mm; }} .dates {{ font-size:9pt; margin-top:4mm; color:#333; }}
.abstract {{ margin:6mm 9mm 4mm; font-size:9.8pt; text-align:justify; line-height:1.45; }} .abstract b,.keywords b {{ color:{DARK}; }}
.keywords {{ margin:0 9mm 7mm; font-size:9.8pt; }}
.cols {{ column-count:2; column-gap:7mm; text-align:justify; line-height:1.42; hyphens:auto; }}
h2 {{ font-size:13.5pt; text-align:center; margin:5mm 0 3mm; color:{DARK}; break-after:avoid; }} h3 {{ font-size:10.8pt; margin:3.5mm 0 1.5mm; break-after:avoid; }}
p {{ margin:0 0 1.6mm; text-indent:2em; orphans:2; widows:2; }} p.ni {{ text-indent:0; }}
ol.obj {{ margin:1mm 0 2mm; padding-left:6mm; }} ol.obj li {{ margin-bottom:1mm; }}
figure {{ margin:3mm 0; break-inside:avoid; text-align:center; }} figure svg {{ width:100%; height:auto; }} figcaption {{ font-size:9pt; margin-top:1mm; }}
.eq {{ text-align:center; margin:2mm 0; font-style:italic; break-inside:avoid; }} .eq .n {{ float:right; font-style:normal; }}
table {{ border-collapse:collapse; width:100%; font-size:8.6pt; margin:1mm 0 1.5mm; line-height:1.3; text-align:left; hyphens:none; }}
caption {{ text-align:left; font-size:9pt; margin-bottom:1mm; }} th,td {{ padding:1mm 1mm; text-align:center; }}
thead tr {{ border-top:1.4pt solid #000; border-bottom:.6pt solid #000; }} tbody tr:last-child {{ border-bottom:1.4pt solid #000; }}
td:first-child,th:first-child {{ text-align:left; }} .tbl {{ break-inside:avoid; margin-bottom:3mm; }} .note {{ font-size:8.3pt; color:#333; text-indent:0; }}
.box {{ border:.6pt solid {BROWN}; background:#faf4ea; padding:2mm 3mm; margin:2mm 0 3mm; break-inside:avoid; font-size:9.4pt; }} .box p {{ text-indent:0; text-align:left; }}
.mono {{ font-family:Consolas,monospace; font-size:8pt; word-break:break-all; }}
.refs {{ font-size:9pt; line-height:1.35; padding-left:6mm; text-align:left; hyphens:none; }} .refs li {{ margin-bottom:1.4mm; }}
"""

po, pr, ga = S['post'], S['pre'], S['gain']
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Information Security: Protecting Data in a Connected World</title><style>{CSS}</style></head><body>
<div class="title-block"><h1>Information Security:<br>Protecting Data in a Connected World<br><span class="sub">Foundations, a Layered Defense Model, and Illustrative Simulations</span></h1>
<div class="author">李希杰</div><div class="affil">Student ID: s25101330</div><div class="dates">(Course research paper · Submitted: December 2026)</div></div>
<div class="abstract"><b>Abstract:</b> {ABSTRACT}</div>
<div class="keywords"><b>Keywords:</b> information security, CIA triad, cryptography, risk management, defense in depth, security awareness</div>
<div class="cols">

<h2>I. Introduction</h2>
<p>Almost every part of modern life now depends on information that is stored and moved by computers. Students submit homework through learning platforms, patients trust hospitals with their medical histories, and families pay for groceries with a phone. This convenience has a cost: the same networks that connect people to services also connect criminals to people. When information is stolen, changed, or made unreachable, the damage is not limited to machines. It reaches the people whose identities, money, or health depended on that information.</p>
<p>Two well-documented events show the scale of the problem. In May 2017 the WannaCry ransomware disrupted at least 81 of the 236 hospital trusts in England and led to thousands of cancelled appointments, although a software update that closed the weakness had been available for about two months (National Audit Office, 2017). In the same year, attackers entered the credit reporting company Equifax through an unpatched web application and obtained personal data on at least 145.5 million people (U.S. Government Accountability Office, 2018). Neither attack needed unknown technology. Both succeeded because ordinary protective steps were missing or late.</p>
<p>These cases suggest that information security is not only a technical subject. It also concerns decisions, habits, and responsibilities. This paper introduces the field for a general academic audience and has the following objectives:</p>
<ol class="obj"><li>To explain what information security is, how it developed, and what the CIA triad means.</li>
<li>To review the main ideas behind cryptography, authentication, and human factors in security.</li>
<li>To present a layered defense model that connects people, processes, and technology with a risk management cycle.</li>
<li>To apply the model to a hypothetical campus information system and to test its logic with simulated data.</li>
<li>To discuss common misconceptions and the practical lessons for students and organizations.</li></ol>

<h2>II. Literature Review</h2>
<h3>1. Definition and the CIA Triad</h3>
<p>Information security is usually defined through three goals, known as the CIA triad (Figure 1). <b>Confidentiality</b> means that information is disclosed only to authorized people. <b>Integrity</b> means that information is accurate and has not been altered without permission. <b>Availability</b> means that information and systems can be used when they are needed. The international standard ISO/IEC 27001 (2022) builds its requirements for an information security management system around preserving these three properties.</p>
{fig(1, fig_cia(), 'The CIA triad of information security')}
<p>The goals can conflict. Locking an account after three wrong passwords protects confidentiality, but it lets a prankster block the real owner, which harms availability. Good security therefore means finding a balance that suits the value of the information, not simply adding restrictions. The triad also helps to classify incidents: a stolen database breaks confidentiality, a changed grade breaks integrity, and ransomware breaks availability.</p>
<h3>2. Historical Development</h3>
<p>Secret writing is ancient; Julius Caesar is reported to have shifted letters of the alphabet to hide military messages. The scientific study of secrecy began much later, when Shannon (1949) used information theory to analyze ciphers and proved that perfect secrecy is possible only if the key is random, used once, and at least as long as the message.</p>
<p>Computer security became a separate concern when many users began to share one machine. A report chaired by Ware (1970) warned that shared computers could not be protected by technical means alone. Bell and LaPadula (1973) then produced a mathematical model of confidentiality for military systems, and Saltzer and Schroeder (1975) set out design principles that are still taught, including <i>least privilege</i> (give each user only the access needed), <i>fail-safe defaults</i> (deny unless allowed), and <i>psychological acceptability</i> (protection must be easy to use correctly).</p>
<p>The internet changed the size of the threat. In November 1988 the Morris worm spread between networked computers and disrupted a large part of the early internet (Spafford, 1989). Since then, attacks have grown from experiments into organized crime, and standards have followed: the NIST Cybersecurity Framework, first released in 2014, was updated to version 2.0 with six functions—Govern, Identify, Protect, Detect, Respond, and Recover (National Institute of Standards and Technology [NIST], 2024).</p>
<h3>3. Cryptography</h3>
<p>Cryptography protects information even when an attacker can see the data. In <b>symmetric encryption</b> the sender and receiver share one secret key. The Advanced Encryption Standard (AES) is the most widely used example, with keys of 128, 192, or 256 bits (NIST, 2001). Symmetric encryption is fast, but it raises a question: how can two strangers agree on a key over a public network?</p>
<p>Diffie and Hellman (1976) answered this question with <b>public-key cryptography</b>, and Rivest, Shamir, and Adleman (1978) created the RSA system soon after. Each person has two related keys: a public key that anyone may use to encrypt and a private key that only the owner can use to decrypt (Figure 2). Used in the other direction, the private key can produce a <i>digital signature</i> that others can verify with the public key. In practice, the two approaches are combined: secure websites use public-key methods to agree on a key and symmetric encryption to protect the traffic.</p>
{fig(2, fig_crypto(), 'Symmetric and public-key encryption')}
<p>A third tool is the <b>cryptographic hash function</b>, which turns any input into a short fixed-length “fingerprint.” SHA-256 always produces 256 bits (NIST, 2015). A tiny change in the input changes the output completely, which makes hashes useful for checking integrity. The following values were calculated for this paper:</p>
<div class="box"><p><b>“{H['m1']}”</b><br><span class="mono">{H['h1']}</span><br><b>“{H['m2']}”</b><br><span class="mono">{H['h2']}</span></p></div>
<p>Only one character is different, yet {H['diff']} of the 256 output bits ({f(H['pct'],1)}%) changed, close to the 50% expected if the two outputs were unrelated. This behavior is called the <i>avalanche effect</i>.</p>
<h3>4. Authentication and Passwords</h3>
<p>Authentication confirms that users are who they claim to be. Evidence can be something the user <i>knows</i> (a password), <i>has</i> (a phone or security key), or <i>is</i> (a fingerprint). Multi-factor authentication (MFA) asks for at least two different kinds, so a stolen password alone is not enough. Morris and Thompson (1979) showed decades ago that people choose predictable passwords, and systems should therefore store passwords only in a protected, slow-to-compute form. Current guidance from NIST favors length, checks new passwords against lists of known leaked ones, and advises against forced periodic changes without a reason (Grassi et al., 2017).</p>
<h3>5. The Human Factor</h3>
<p>Early writing often blamed users for security failures. Adams and Sasse (1999) challenged this view, showing that people break rules when the rules do not fit their work. In the same year, Whitten and Tygar (1999) found that most participants in a laboratory test could not use an email encryption program correctly, although the cryptography itself was sound. Both studies support the older principle of psychological acceptability.</p>
<p><b>Phishing</b>, in which a message imitates a trusted source, attacks people rather than machines. Dhamija, Tygar, and Hearst (2006) reported that good phishing websites deceived 90% of the participants in their experiment. Training can help: Kumaraguru, Sheng, Acquisti, Cranor, and Hong (2010) developed training materials and an online game that improved users’ ability to recognize phishing. These findings motivate the training example in Section V.</p>

<h2>III. A Layered Information Security Model</h2>
<p>Many organizations buy security products one at a time, after something has gone wrong. This paper instead proposes a simple model that combines established ideas—defense in depth, risk management, and usable security—into one picture that a school or small organization can follow.</p>
<h3>1. Characteristics of the Model</h3>
<p>The model (Figure 3) has three characteristics. First, it uses <b>three kinds of control</b>: people, processes, and technology. Second, it arranges controls in <b>independent layers</b>, so that when one layer misses an attack, another can still stop it. The layers cover the whole life of an incident: prevent, detect, respond, and recover. Third, every control must serve a <b>stated goal</b> in the CIA triad, which avoids spending effort on measures that protect nothing in particular.</p>
{fig(3, fig_model(), 'The layered information security model')}
<p>The model is compatible with <i>zero trust</i>, an approach in which no user or device is trusted simply because it is inside the network, and each request is checked (Rose, Borchert, Mitchell, &amp; Connelly, 2020). Zero trust can be seen as adding layers around every resource instead of only at the border.</p>
<h3>2. The Risk Management Cycle</h3>
<p>No organization can protect everything equally, so controls must be chosen by risk. The model uses a four-stage cycle (Figure 4) that simplifies published guidance on risk assessment (NIST, 2012): (1) <b>Identify</b> the assets, the threats, and the weaknesses; (2) <b>Assess</b> how likely and how harmful each event would be; (3) <b>Treat</b> the risk by reducing, sharing, avoiding, or accepting it; and (4) <b>Monitor</b> the results and begin again. As Schneier (2000) argued, security is a process rather than a product.</p>
{fig(4, fig_cycle(), 'The four-stage risk management cycle')}
<h3>3. Measuring Security</h3>
<p>Three simple measures make the model more concrete. The first is a risk score, where likelihood and impact are each rated from 1 to 5:</p>
<div class="eq">Risk = Likelihood × Impact <span class="n">(1)</span></div>
<p>The second is the breach probability of layered defenses. If layer <i>i</i> stops a share <i>e<sub>i</sub></i> of attacks and the layers fail independently, the share that passes all <i>n</i> layers is:</p>
<div class="eq">P(breach) = (1 − e<sub>1</sub>)(1 − e<sub>2</sub>) … (1 − e<sub>n</sub>) <span class="n">(2)</span></div>
<p>The third is the strength of a randomly chosen password of length <i>L</i> built from <i>N</i> possible symbols, measured in bits of entropy:</p>
<div class="eq">H = L × log<sub>2</sub> N <span class="n">(3)</span></div>
<p>Each extra bit doubles the number of possibilities. These measures support judgment but do not replace it. Risk scores are ordinal ratings rather than exact quantities, Equation (2) depends on a strong assumption of independence, and Equation (3) applies only to passwords that are chosen at random.</p>

<h2>IV. Applying the Model to a Campus System</h2>
<p>To show how the model is used, this section applies it to a <i>hypothetical</i> university with student records, an exam system, a file server, a course website, and staff laptops. The campus and its ratings are invented for illustration.</p>
<h3>1. Risk Register</h3>
<p>Table 1 lists the main risk for each asset. Phishing of staff accounts has the highest initial score ({R[0]['r0']}), because it is both likely and harmful, so it should be treated first. Ransomware on the file server comes next ({R[2]['r0']}). After the chosen controls, the total score falls from {d['risk_tot'][0]} to {d['risk_tot'][1]}.</p>
{T_risk}
<p>The controls work in different ways. Patching and MFA mainly reduce <i>likelihood</i>. Backups and encryption mainly reduce <i>impact</i>: a laptop with full-disk encryption is still lost, but the data on it remains unreadable. No score reaches zero. The remaining, or <i>residual</i>, risk must be accepted openly by someone with the authority to do so.</p>
<h3>2. Password Policy</h3>
<p>The campus must also set a password rule. Table 2 and Figure 5 compare six types of random password using Equation (3). Eight lowercase letters can all be tried in {PW[0]['fast']} at the assumed fast rate, and eight mixed characters last only {PW[1]['fast']}. Twelve mixed characters would need about {PW[3]['fast']}, and six randomly chosen words, which are easier to remember, about {PW[5]['fast']}.</p>
{T_pw}
{fig(5, fig_pw(), 'Effect of length and variety on password search time (fast hash)')}
<p>Two lessons follow. Length adds strength quickly, and the method of storage matters as much as the password: a slow hash makes every guess a million times more expensive in this comparison. However, these figures describe <i>random</i> passwords. A name followed by a birth year may have twelve characters and still be guessed almost immediately. The campus policy should therefore require long passphrases, block leaked passwords, encourage password managers, and add MFA.</p>
<h3>3. Case Check: What Was Missing?</h3>
<p>The model can also be checked against the two real incidents from the introduction. In the WannaCry case, an available update had not been applied everywhere, and the health service had not rehearsed a national response to such an attack (National Audit Office, 2017): a weakness in both <i>prevent</i> and <i>respond</i>. In the Equifax case, a known weakness was missed during scanning, and an expired certificate meant that encrypted traffic was not being inspected, so the attackers remained unnoticed for about 76 days (U.S. Government Accountability Office, 2018): a failure of <i>prevent</i> and <i>detect</i>. In both cases several layers were weak at the same time, which is exactly the situation the next section examines.</p>

<h2>V. Illustrative Evaluation</h2>
<p>This section tests the logic of the model with two computer simulations. <b>Important note:</b> all data in this section are <i>simulated</i> with a fixed random seed for teaching purposes. No real people or systems were involved, and the effectiveness values are assumptions rather than measurements.</p>
<h3>1. Simulation 1: Do Layers Help?</h3>
<p>In each of two scenarios, {L['n']:,} attacks met four layers: an email filter (assumed to stop 80% of attacks), a trained user (60%), multi-factor login (90%), and monitoring (50%). In the first scenario the layers failed independently. In the second, 5% of attacks involved a <i>shared weakness</i>, such as a stolen administrator account, that cut the effectiveness of every layer by half.</p>
{T_lay}
{fig(6, fig_layers(), 'Share of simulated attacks passing each added layer (log scale)')}
<p>With independent layers, the best single layer would still let 10% of attacks through, but all four together let through only {pc(L['sim'][-1],2)} (Table 3 and Figure 6), matching the {pc(L['theory'][-1])} predicted by Equation (2). The second scenario is less comfortable. Although only one attack in twenty exploited the shared weakness, the overall breach rate rose to {pc(L['sim_dep'][-1],2)} in the simulation ({pc(L['theory_dep'][-1],2)} by formula), about {f(L['ratio'],1)} times the independent value. Adding layers helps most when the layers do not depend on the same account, vendor, or person.</p>
<h3>2. Simulation 2: Does Training Help?</h3>
<p>The second simulation follows a common experimental design. Sixty simulated students were divided into a <b>training group</b> (<i>n</i> = 30) and a <b>control group</b> (<i>n</i> = 30). Before and after a study period, each judged 20 messages as genuine or phishing. The simulation assumed that training raises the chance of a correct judgment by 16 percentage points, compared with 3 points from practice alone. Independent-samples <i>t</i>-tests were used at α = 0.05.</p>
{T_st}
{fig(7, fig_study(), 'Mean scores before and after training (error bars = 1 SD)')}
<p>Before training, the training group was already {f(pr['diff'])} points higher by chance, but the difference was not statistically significant (<i>t</i>(58) = {f(pr['t'])}, <i>p</i> {pv(pr['p'])}). After training, the gap grew to {f(po['diff'])} points and was significant (<i>t</i>(58) = {f(po['t'])}, <i>p</i> {pv(po['p'])}, 95% CI [{f(po['lo'])}, {f(po['hi'])}], Cohen’s <i>d</i> = {f(po['d'])}).</p>
<p>Because the groups did not start exactly equal, comparing only the final scores would overstate the effect of training. The fairer comparison is the <i>gain</i> of each student. The training group improved by {f(S['gain_t'])} points and the control group by {f(S['gain_c'])}; this difference of {f(ga['diff'])} points was also significant (<i>t</i>(58) = {f(ga['t'])}, <i>p</i> {pv(ga['p'])}, 95% CI [{f(ga['lo'])}, {f(ga['hi'])}], <i>d</i> = {f(ga['d'])}), but smaller than the final gap.</p>
<h3>3. Interpretation</h3>
<p>The two simulations support each other. Training improved judgment, but the trained group still missed about {f(20-S['post_t']['mean'],0)} of 20 messages on average, so training cannot be the only defense. Layers reduced breaches sharply, but only when they were independent. It should be remembered that both results partly reflect the assumptions that were built in: the training effect, for example, was set in advance. The simulations show how to reason about such evidence, not how large the effects are in real life.</p>

<h2>VI. Discussion and Conclusion</h2>
<h3>1. Common Misconceptions</h3>
<p><b>“We are too small to be a target.”</b> Much malicious software spreads automatically; WannaCry did not choose its victims by importance. <b>“Encryption solves everything.”</b> Encryption protects data in storage and transit, but it cannot help when an authorized account is stolen. <b>“A padlock icon means the site is safe.”</b> It shows that the connection is encrypted, not that the owner is honest. <b>“Secret designs are safer.”</b> Saltzer and Schroeder (1975) recommended open design: security should depend on protecting the key, not on hiding the method. Finally, <b>“Users are the weakest link”</b> is only half true; people who can report problems easily are also an important detection layer (Adams &amp; Sasse, 1999).</p>
<h3>2. Practical Lessons</h3>
<p>For students, five habits cover much of the everyday risk: use a password manager with long unique passwords, turn on MFA, install updates promptly, keep a backup that is not always connected, and pause before acting on urgent messages. For organizations, the lessons are to know which assets matter most, to treat the largest risks first, to keep layers independent, and to practice the response before an incident occurs. Anderson (2020) adds an economic point: security often fails because the people who could prevent a problem are not the ones who pay for it. Clear responsibility is therefore a control in its own right.</p>
<h3>3. Limitations and Future Study</h3>
<p>This paper has several limits. The campus is hypothetical, the effectiveness values were assumed, and real attackers adapt to defenses, whereas simulated ones do not. The training study also ignores forgetting over time. Future work could collect real data with proper ethical approval, measure how long training effects last, and examine new challenges such as messages written by artificial intelligence and the move to encryption that resists quantum computers.</p>
<h3>4. Conclusion</h3>
<p>This paper reviewed the foundations of information security and presented a layered model that links the CIA triad, risk management, and the combined strength of people, processes, and technology. The review showed that the central principles have been known for decades, while the two real incidents showed the cost of not applying them. The simulations showed that several imperfect layers can be strong together, that shared weaknesses quietly remove much of this strength, and that training helps without being sufficient. Information security is therefore not a product to buy once but a continuous process, and every person who uses information has a part in it.</p>

<h2>Acknowledgements</h2>
<p>The author thanks the course instructor and classmates for their support. The simulated data in this paper were generated by computer solely for teaching purposes.</p>

<h2>References</h2>
<ol class="refs">
<li>Adams, A., &amp; Sasse, M. A. (1999). Users are not the enemy. <i>Communications of the ACM, 42</i>(12), 40–46.</li>
<li>Anderson, R. (2020). <i>Security engineering: A guide to building dependable distributed systems</i> (3rd ed.). Wiley.</li>
<li>Bell, D. E., &amp; LaPadula, L. J. (1973). <i>Secure computer systems: Mathematical foundations</i>. MITRE Corporation.</li>
<li>Dhamija, R., Tygar, J. D., &amp; Hearst, M. (2006). Why phishing works. In <i>Proceedings of the SIGCHI Conference on Human Factors in Computing Systems</i> (pp. 581–590). ACM.</li>
<li>Diffie, W., &amp; Hellman, M. E. (1976). New directions in cryptography. <i>IEEE Transactions on Information Theory, 22</i>(6), 644–654.</li>
<li>Grassi, P. A., et al. (2017). <i>Digital identity guidelines: Authentication and lifecycle management</i> (NIST Special Publication 800-63B).</li>
<li>International Organization for Standardization. (2022). <i>ISO/IEC 27001:2022 Information security management systems — Requirements</i>.</li>
<li>Kumaraguru, P., Sheng, S., Acquisti, A., Cranor, L. F., &amp; Hong, J. (2010). Teaching Johnny not to fall for phish. <i>ACM Transactions on Internet Technology, 10</i>(2), Article 7.</li>
<li>Morris, R., &amp; Thompson, K. (1979). Password security: A case history. <i>Communications of the ACM, 22</i>(11), 594–597.</li>
<li>National Audit Office. (2017). <i>Investigation: WannaCry cyber attack and the NHS</i> (HC 414, Session 2017–2019). London: NAO.</li>
<li>National Institute of Standards and Technology. (2001). <i>Advanced Encryption Standard (AES)</i> (FIPS 197).</li>
<li>National Institute of Standards and Technology. (2012). <i>Guide for conducting risk assessments</i> (Special Publication 800-30 Rev. 1).</li>
<li>National Institute of Standards and Technology. (2015). <i>Secure Hash Standard (SHS)</i> (FIPS 180-4).</li>
<li>National Institute of Standards and Technology. (2024). <i>The NIST Cybersecurity Framework (CSF) 2.0</i>.</li>
<li>Rivest, R. L., Shamir, A., &amp; Adleman, L. (1978). A method for obtaining digital signatures and public-key cryptosystems. <i>Communications of the ACM, 21</i>(2), 120–126.</li>
<li>Rose, S., Borchert, O., Mitchell, S., &amp; Connelly, S. (2020). <i>Zero trust architecture</i> (NIST Special Publication 800-207).</li>
<li>Saltzer, J. H., &amp; Schroeder, M. D. (1975). The protection of information in computer systems. <i>Proceedings of the IEEE, 63</i>(9), 1278–1308.</li>
<li>Schneier, B. (2000). <i>Secrets and lies: Digital security in a networked world</i>. Wiley.</li>
<li>Shannon, C. E. (1949). Communication theory of secrecy systems. <i>Bell System Technical Journal, 28</i>(4), 656–715.</li>
<li>Spafford, E. H. (1989). The Internet worm program: An analysis. <i>ACM SIGCOMM Computer Communication Review, 19</i>(1), 17–57.</li>
<li>U.S. Government Accountability Office. (2018). <i>Data protection: Actions taken by Equifax and federal agencies in response to the 2017 breach</i> (GAO-18-559).</li>
<li>Ware, W. H. (Ed.). (1970). <i>Security controls for computer systems</i>. RAND Corporation.</li>
<li>Whitten, A., &amp; Tygar, J. D. (1999). Why Johnny can’t encrypt: A usability evaluation of PGP 5.0. In <i>Proceedings of the 8th USENIX Security Symposium</i>.</li>
</ol></div></body></html>"""
open(os.path.join(HERE, 'paper.html'), 'w', encoding='utf-8').write(html)
print('paper.html written; body words ~', len(html.split('<body>')[1].split()))
