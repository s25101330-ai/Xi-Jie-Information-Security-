"""Every number used in the Information Security paper, slides, quiz and site comes from here.
Password and hash figures are exact calculations. The attack runs and the training study are
SIMULATED with a fixed seed, for teaching purposes only."""
import hashlib, json, math, os
import numpy as np


def _betacf(a, b, x):
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny); h = d
    for m in range(1, 301):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c; c = tiny if abs(c) < tiny else c
        d = 1.0 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c; c = tiny if abs(c) < tiny else c
        d = 1.0 / d; de = d * c; h *= de
        if abs(de - 1) < 3e-14: break
    return h


def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    return bt * _betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - bt * _betacf(b, a, 1 - x) / b


def t_p(t, df): return betainc(df / 2, 0.5, df / (df + t * t))


def t_crit(df, alpha=0.05):
    lo, hi = 0.0, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_p(mid, df) > alpha: lo = mid
        else: hi = mid
    return lo


def ttest(a, b):
    n1, n2 = len(a), len(b); df = n1 + n2 - 2
    sp = math.sqrt(((n1 - 1) * a.var(ddof=1) + (n2 - 1) * b.var(ddof=1)) / df)
    se = sp * math.sqrt(1 / n1 + 1 / n2); diff = a.mean() - b.mean(); t = diff / se; tc = t_crit(df)
    return dict(diff=diff, t=t, df=df, p=t_p(t, df), d=diff / sp, lo=diff - tc * se, hi=diff + tc * se)


def desc(x): return dict(n=len(x), mean=float(x.mean()), sd=float(x.std(ddof=1)), min=float(x.min()), max=float(x.max()))


RATE = 1e10      # assumed offline guesses per second against a fast hash
SLOW = 1e4       # assumed guesses per second against a deliberately slow password hash
LAYERS = [('Email filter', .80), ('Trained user', .60), ('Multi-factor login', .90), ('Monitoring', .50)]
SHARED = .05     # share of attacks in which one weakness hurts every layer at once
N_ATT = 100_000


def human(sec):
    y = sec / 31557600
    if sec < 60: return f'{sec:.0f} seconds'
    if sec < 3600: return f'{sec/60:.0f} minutes'
    if sec < 86400: return f'{sec/3600:.1f} hours'
    if y < 1: return f'{sec/86400:.1f} days'
    if y < 1000: return f'{y:,.0f} years'
    if y < 1e6: return f'{y/1e3:,.0f} thousand years'
    if y < 1e9: return f'{y/1e6:,.1f} million years'
    return f'{y/1e9:,.0f} billion years'


def build():
    d = {}
    pw = []
    for lab, n, L in [('8 lowercase letters', 26, 8), ('8 mixed characters', 95, 8), ('12 lowercase letters', 26, 12),
                      ('12 mixed characters', 95, 12), ('4 random words', 7776, 4), ('6 random words', 7776, 6)]:
        space = n ** L
        pw.append(dict(label=lab, n=n, L=L, bits=L * math.log2(n), space=float(space), fast=human(space / RATE), slow=human(space / SLOW),
                       log10sec=math.log10(space / RATE)))
    d['pw'] = pw

    m1, m2 = 'Pay Alice 100 yuan', 'Pay Alice 900 yuan'
    h1, h2 = (hashlib.sha256(m.encode()).hexdigest() for m in (m1, m2))
    d['hash'] = dict(m1=m1, m2=m2, h1=h1, h2=h2, diff=bin(int(h1, 16) ^ int(h2, 16)).count('1'))
    d['hash']['pct'] = d['hash']['diff'] / 256 * 100

    rng = np.random.default_rng(2026)
    # layered defence: an attack succeeds only if every layer misses it
    eff = np.array([e for _, e in LAYERS])
    shared = rng.random(N_ATT) < SHARED
    draws = rng.random((N_ATT, len(eff)))
    ind = np.cumprod(draws >= eff, axis=1).mean(0)
    dep = np.cumprod(draws >= np.where(shared[:, None], eff / 2, eff), axis=1).mean(0)
    th_i = np.cumprod(1 - eff); th_d = (1 - SHARED) * th_i + SHARED * np.cumprod(1 - eff / 2)
    d['layers'] = dict(names=[n for n, _ in LAYERS], eff=eff.tolist(), n=N_ATT, shared=SHARED, theory=th_i.tolist(), sim=ind.tolist(),
                       theory_dep=th_d.tolist(), sim_dep=dep.tolist(), ratio=float(th_d[-1] / th_i[-1]))

    # simulated awareness-training study: messages judged correctly out of 20
    n = 30
    def score(p): return rng.binomial(20, np.clip(p, .05, .98)).astype(float)
    skill_t, skill_c = rng.normal(.58, .09, n), rng.normal(.58, .09, n)
    pre_t, pre_c = score(skill_t), score(skill_c)
    post_t, post_c = score(skill_t + .16), score(skill_c + .03)
    d['study'] = dict(pre_t=desc(pre_t), pre_c=desc(pre_c), post_t=desc(post_t), post_c=desc(post_c),
                      pre=ttest(pre_t, pre_c), post=ttest(post_t, post_c), gain=ttest(post_t - pre_t, post_c - pre_c), gain_t=float((post_t - pre_t).mean()), gain_c=float((post_c - pre_c).mean()))

    # hypothetical campus risk register, 1-5 scales, before and after controls
    reg = [('Student records', 'Phishing of staff accounts', 4, 5, 2, 5, 'Training, multi-factor login'),
           ('Exam and grade system', 'Unauthorized change', 2, 5, 1, 5, 'Least privilege, audit logs'),
           ('Campus file server', 'Ransomware', 3, 5, 2, 3, 'Patching, offline backups'),
           ('Course website', 'Denial of service', 3, 3, 2, 3, 'Traffic filtering, spare capacity'),
           ('Staff laptops', 'Loss or theft', 4, 3, 4, 1, 'Full-disk encryption')]
    d['risk'] = [dict(asset=a, threat=t, l0=l, i0=i, r0=l * i, l1=l1, i1=i1, r1=l1 * i1, ctl=c) for a, t, l, i, l1, i1, c in reg]
    d['risk_tot'] = [sum(r['r0'] for r in d['risk']), sum(r['r1'] for r in d['risk'])]
    return d


if __name__ == '__main__':
    d = build()
    json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stats.json'), 'w', encoding='utf-8'), indent=1, default=float)
    print(json.dumps(d, indent=None, default=float))
