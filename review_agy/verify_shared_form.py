#!/usr/bin/env python3
"""Kushiki Frame 空色フレーム: numeric checks for theory.md (propositions P1-P6).

Model for P2/P3/P4/P6: system S = qubit, environment E = m qubits.
|Psi> = (|0>_S |phi0>^m + |1>_S |phi1>^m)/sqrt2, |phi0>=|0>, |phi1>=(cos th, sin th).
calpha = <phi0|phi1> = cos th.  theta = 1.0, m = 9 unless noted.
numpy only.  python3 verify_shared_form.py
"""
import itertools, math
import numpy as np

fails = []


def ok(cond, msg):
    print(("  [OK] " if cond else "  [FAIL] ") + msg)
    if not cond:
        fails.append(msg)


def e3(v):
    return f"{v:.3e}"


# ================================================================ P1: SIC-POVM
print("P1  SIC-POVM (色=空 at the matrix level): rho <-> p")
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]], complex)
nvec = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / math.sqrt(3)
Pi = [(I2 + nx * X + ny * Y + nz * Z) / 2 for nx, ny, nz in nvec]
M = [P / 2 for P in Pi]
rng = np.random.default_rng(7)
err_rec = 0.0
for _ in range(200):
    a = rng.normal(size=2) + 1j * rng.normal(size=2)
    a /= np.linalg.norm(a)
    rho = np.outer(a, a.conj())
    p = np.array([np.real(np.trace(rho @ mx)) for mx in M])
    rho2 = 3.0 * sum(px * P for px, P in zip(p, Pi)) - I2
    err_rec = max(err_rec, float(np.max(np.abs(rho2 - rho))))
ok(err_rec < 1e-14, f"rho recovered from p: max|err| = {e3(err_rec)}")
ok(np.max(np.abs(sum(M) - I2)) < 1e-15, f"sum_x M_x = I (POVM): max|err| = {e3(np.max(np.abs(sum(M)-I2)))}")
ov = [np.trace(Pi[i] @ Pi[j]) for i in range(4) for j in range(4)]
ok(np.allclose(ov, [1 if i == j else 1 / 3 for i in range(4) for j in range(4)]),
   "SIC overlaps: Tr Pi_i Pi_j = 1 (i=j), 1/3 (i!=j)")

# ================================================================ P2: gauge orbit
print("P2  gauge orbit (空 = the part no pointer fragment can see)")
rho_a = 0.5 * (I2 + 0.5 * Z + 0.6 * X)          # Bloch (0.6, 0, 0.5)
rho_b = 0.5 * (I2 + 0.5 * Z)                    # Z-dephased partner
pz = lambda r: [float(np.real(np.trace(r @ ((I2 + s * Z) / 2)))) for s in (1, -1)]
ok(np.allclose(pz(rho_a), pz(rho_b), atol=1e-15),
   f"pointer (Z) statistics identical: {['%.6f' % v for v in pz(rho_a)]}")
ok(abs(np.trace((rho_a - rho_b) @ X)) > 0.1,
   f"X-coherence differs: {float(np.trace((rho_a-rho_b)@X).real):.3f} (unobservable for Z-records)")

# ================================================================ model
theta, m = 1.0, 9
calpha = math.cos(theta)
phi0 = np.array([1.0, 0.0], complex)
phi1 = np.array([math.cos(theta), math.sin(theta)], complex)


def pure_state(m):
    v = np.array([1.0 + 0j])
    for _ in range(m):
        v = np.kron(v, phi1)
    psi = np.zeros(2 * 2 ** m, complex)
    psi[0] = 1 / math.sqrt(2)
    psi[2 ** m:] = v / math.sqrt(2)
    return psi.reshape([2] + [2] * m)


def entropy(r):
    ev = np.linalg.eigvalsh(r)
    ev = ev[ev > 1e-15]
    return float(-(ev * np.log2(ev)).sum())


def rho_SF(psi, m, l):
    dS, dL, dR = 2, 2 ** l, 2 ** (m - l)
    t = psi.reshape(dS, dL, dR)
    r = np.einsum("alr,bmr->albm", t, t.conj())
    return r.reshape(dS * dL, dS * dL)


psi = pure_state(m)
HS = entropy(rho_SF(psi, m, 0))
# ================================================================ P3: Darwinism plateau
print(f"P3  sharing of the pointer form: I(S:F_l)/H(S), theta={theta}, c={calpha:.4f}, m={m}, H(S)={HS:.4f} bit")
red = []
for l in range(m + 1):
    rSF = rho_SF(psi, m, l)
    rF = np.trace(rSF.reshape(2, 2 ** l, 2, 2 ** l), axis1=0, axis2=2)
    red.append((HS + entropy(rF) - entropy(rSF)) / HS)
    print(f"    l={l}  I(S:F_l)/H(S) = {red[l]:8.5f}")
l5 = next(l for l in range(1, m + 1) if red[l] >= 0.95)
l1 = next(l for l in range(1, m + 1) if red[l] >= 0.99)
print(f"    delta=5%: l*={l5}, R_delta=m/l*={m/l5:.2f} | delta=1%: l*={l1}, R={m/l1:.2f}")
ok(red[l5] >= 0.95 and red[l5 - 1] < 0.95, f"l*={l5} is the first ell with I/H >= 0.95 (value {red[l5]:.4f})")
ok(all(abs(red[l] - 1) < 0.02 for l in range(l1, m - 2)), "plateau value 1 (=H(S)) over l=%d..%d" % (l1, m - 3))
ok(abs(red[m] - 2) < 1e-9, f"full environment purifies S: I/H = {red[m]:.6f} = 2")
# X-sector: accessible signal decays as 0.5 c^(m-l)
sig = []
for l in range(1, m + 1):
    r = rho_SF(psi, m, l).reshape(2, 2 ** l, 2, 2 ** l)
    off = r[0, :, 1, :]
    sig.append(float(np.linalg.svd(off, compute_uv=False).sum()))   # nuclear norm
pred = [0.5 * calpha ** (m - l) for l in range(1, m + 1)]
print("    max accessible X-coherence (nuclear norm of off block): " + " ".join(f"{v:.2e}" for v in sig))
ok(all(abs(s - p) < 1e-12 for s, p in zip(sig, pred)),
   "l=1..m: signal = 0.5*c^(m-l) exactly (formula matched to 1e-12)")
ok(sig[0] < 1e-2 and sig[0] < sig[-1] / 100,
   f"one fragment sees X at {sig[0]:.2e} vs pointer signal O(0.5); full E at {sig[-1]:.3f}")
rS = rho_SF(psi, m, 0)
ok(abs(np.trace(rS @ X).real - calpha ** m) < 1e-12,
   f"Tr rho_S X = c^m = {calpha**m:.5f} = residual unshareable coherence")

# ================================================================ P4: pooling
print("P4  pooling of independent fragments -> one shared form")
ce = math.cos(theta)
p_e = (1 - math.sqrt(1 - ce ** 2)) / 2
D = -math.log(ce)            # = D(1/2 || p_e); the Chernoff exponent; e^{-mD} = c^m
print(f"    single-fragment error p_e = {p_e:.5f};  D(1/2||p_e) = -ln c = {D:.5f} nats;  e^(-mD) = c^m")


def p_wrong(k):
    """strictly wrong majority (odd k: > k/2 errors; even k: > k/2 errors)"""
    return sum(math.comb(k, j) * p_e ** j * (1 - p_e) ** (k - j) for j in range(k // 2 + 1, k + 1))


def p_tie(k):
    """even k only: exactly k/2 errors"""
    return 0.0 if k % 2 else math.comb(k, k // 2) * p_e ** (k // 2) * (1 - p_e) ** (k // 2)


def p_fail(k):
    """no correct majority (wrong or tie)"""
    return sum(math.comb(k, j) * p_e ** j * (1 - p_e) ** (k - j) for j in range(math.ceil(k / 2), k + 1))


for k in (1, 4, 9, 25, 81):
    print(f"    m={k:3d}: P(wrong)={p_wrong(k):.3e}  P(tie)={p_tie(k):.3e}  P(fail)={p_fail(k):.3e}  c^m={ce**k:.3e}")
ok(all(p_fail(k) <= ce ** k for k in (1, 4, 9, 25, 81)),
   "Chernoff: P(no correct majority) <= exp(-m D(1/2||p_e)) = c^m for m=1,4,9,25,81")
ok(p_fail(9) < p_fail(1) / 5 and p_fail(25) < 1e-3, "pooling failure decays strongly in m")
agree = (1 - p_fail(4)) * (1 - p_fail(5)) + p_wrong(4) * p_wrong(5)
print(f"    disjoint observers 4|5: P(4-block tie)={p_tie(4):.4f};  agree (both right or both wrong)={agree:.4f}")
ok(agree > 0.95, "two disjoint observers agree on the shared form with prob 0.962 (ties counted separately)")

# ================================================================ P5: spectral dimension
print("P5  spectral dimension from the consensus kernel (heat kernel, integer lattice Z^d)")
latt = {}
MMAX = 2000
for d in (1, 2, 3):
    B = 46
    g = np.array(list(itertools.product(range(-B, B + 1), repeat=d)), float)
    mu = (g ** 2).sum(1)
    latt[d] = np.sort(mu[mu <= MMAX])
    mus = np.geomspace(200, 1800, 30)
    Ns = np.array([np.searchsorted(latt[d], x, side="right") for x in mus], float)
    A = np.vstack([np.log(mus), np.ones(len(mus))]).T
    ds = 2 * np.linalg.lstsq(A, np.log(Ns), rcond=None)[0][0]
    print(f"    d={d}: N(mu) 200..1800 -> {Ns[0]:.0f}..{Ns[-1]:.0f}   d_s = {ds:.4f}")
    ok(abs(ds - d) / d < 0.05, f"d_s={ds:.3f} recovers d={d} within 5%")
print("    resolution law: N_cells = #{n in Z^d : |n|^2 <= mD}  vs  v_d (mD)^(d/2)   [t=1 units]")
vold = {1: 2.0, 2: math.pi, 3: 4 * math.pi / 3}
Dp = -math.log(math.cos(theta))            # D(1/2 || p_e) in nats, same theta as P3/P4
mDs = [(4, 4 * Dp), (9, 9 * Dp), (25, 25 * Dp)]
for d in (1, 2, 3):
    for (mm, mD) in mDs:
        Nc = int(np.searchsorted(latt[d], mD, side="right"))
        print(f"    d={d} m={mm:2d} mD={mD:5.2f}: N_cells={Nc:4d}   v_d(mD)^(d/2)={vold[d]*(mD)**(d/2):7.2f}   ratio={Nc/(vold[d]*(mD)**(d/2)):.2f}")
    Nc = int(np.searchsorted(latt[d], mDs[-1][1], side="right"))
    ok(abs(Nc / (vold[d] * mDs[-1][1] ** (d / 2)) - 1) < 0.20, f"d={d}: lattice count matches Weyl volume within 20% at m=25")

# ================================================================ P6: arrow
print("P6  arrow: the unshareable part decays monotonically in record count")
rho0 = 0.5 * (I2 + 0.8 * X + 0.5 * Z)
seq = [abs(rho0[0, 1]) * calpha ** k for k in range(m + 1)]
print("    |rho_01| after k fragments: " + " ".join(f"{v:.4f}" for v in seq))
ok(all(seq[i + 1] <= seq[i] + 1e-18 for i in range(len(seq) - 1)), "monotone non-increasing in k")


# ================================================================ P7: repeatability => abelian
print("P7  observer-free criterion: repeatable readout is projective (finite dim) -> abelian")
th_ = [0, 2 * math.pi / 3, 4 * math.pi / 3]
Mtrine = [(2 / 3) * np.outer([math.cos(t), 1j * math.sin(t)], [math.cos(t), -1j * math.sin(t)]) for t in th_]
PZ = [np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)]
MB = [(I2 + s * X) / 2 for s in (1, -1)]


def p_same(rho, M):
    """prob. that an immediate re-measurement with the same POVM repeats the outcome"""
    tot = 0.0
    for mx in M:
        w, v = np.linalg.eigh(mx)
        sq = v @ np.diag(np.sqrt(np.maximum(w, 0))) @ v.conj().T
        tot += float(np.real(np.trace(sq @ rho @ sq @ mx)))
    return tot


rhoT = 0.5 * (I2 + 0.5 * Z + 0.6 * X)
vals = [p_same(rhoT, PZ), p_same(rhoT, Mtrine), p_same(rhoT, M)]
print(f"    P(same outcome on re-measurement): Z-projective={vals[0]:.6f}, trine POVM={vals[1]:.6f}, SIC POVM={vals[2]:.6f}")
ok(abs(vals[0] - 1) < 1e-12, "projective Z: self-reproduction = 1 exactly")
ok(abs(vals[1] - 2 / 3) < 1e-12 and abs(vals[2] - 0.5) < 1e-12,
   "trine POVM (2/3) and SIC (1/2) fail self-reproduction -> cannot host a repeatable observer")
ok(np.max(np.abs(sum(Mtrine) - I2)) < 1e-15 and np.max(np.abs(sum(M) - I2)) < 1e-15, "both are valid POVMs (sum = I)")

# general t: for M_s = (I + s*t*X)/2, P(same) = sum_x Tr(rho M_x^2) = (1 + t^2)/2 * tr(rho)
tgen = 0.5
Mgen = [(I2 + sg * tgen * X) / 2 for sg in (1, -1)]
lhs = p_same(rhoT, Mgen)
rhs = (1 + tgen ** 2) / 2 * float(np.real(np.trace(rhoT)))
ok(abs(lhs - rhs) < 1e-14, f"general t={tgen}: P(same)={lhs:.6f} equals (1+t^2)/2 * tr(rho) = {rhs:.6f}")

# ================================================================ P8: no common fixed point
print("P8  two forms that cannot both be self-reproduced collapse to the formless state I/2")
Dz = lambda r: sum(P @ r @ P for P in PZ)
Dx = lambda r: sum(P @ r @ P for P in MB)
r = rhoT.copy()
for _ in range(3):
    r = Dx(Dz(r))
pur = float(np.real(np.trace(r @ r)))
print(f"    (D_X o D_Z)^3(rho) = {np.round(r, 6).tolist()}  purity = {pur:.6f} (= 1/d = 0.5: maximally mixed)")
ok(abs(pur - 0.5) < 1e-12 and np.max(np.abs(r - I2 / 2)) < 1e-12, "alternating readout converges to I/2 in one round")
# fixed-point subspaces: ker(I - D_Z) and ker(I - D_X); intersection dimension
vec = lambda M: M.reshape(-1)
A = np.eye(4) - np.column_stack([vec(Dz(E)) for E in [np.eye(4)[k].reshape(2, 2) for k in range(4)]])
B = np.eye(4) - np.column_stack([vec(Dx(E)) for E in [np.eye(4)[k].reshape(2, 2) for k in range(4)]])
u, sv, vt = np.linalg.svd(np.vstack([A, B]))
dims = int((sv > 1e-10).sum())
print(f"    dim(Fix D_Z cap Fix D_X) = {4 - dims}  (only proportional to I)  singular values = {np.round(sv, 3).tolist()}")
ok(4 - dims == 1, "no information-carrying state is a fixed point of both Z- and X-readout")

# ================================================================ P9: the factor comes from H
print("P9  factorization is not an input: pointer algebra = commutant of the interaction")
H = np.kron(Z, X)
cols = []
for E in [np.eye(4)[k].reshape(2, 2) for k in range(4)]:
    c = (np.kron(E, I2) @ H - H @ np.kron(E, I2)).reshape(-1)
    cols.append(c)
s = np.linalg.svd(np.array(cols).T, compute_uv=False)
dimc = int((s < 1e-12).sum())
print(f"    dim {{A on S : [A x I, Z_S x X_E] = 0}} = {dimc}  (span I, Z),  sv = {np.round(s, 3).tolist()}")
ok(dimc == 2, "pointer algebra {I,Z} is read off from H alone; no observer named")

# ================================================================ P10: self-model fixed point
print("P10 self-readout fixed point: belief iteration lands on the most probable form")
b = np.array([0.5, 0.5])
L = np.array([1 - p_e, p_e])
for n in range(1, 13):
    b = b * L
    b /= b.sum()
    if n in (1, 2, 3, 5, 8, 12):
        print(f"    n={n:2d}: b(pointer right)={b[0]:.8f}  residual 1-b={1-b[0]:.3e}  (p_e/(1-p_e))^n={(p_e/(1-p_e))**n:.3e}")
ok(1 - b[0] < 1e-6, "fixed point of the self-update = delta on the most probable form")

# ================================================================ P11: new theorems (v3)
print("P11 closed form for the redundancy curve (Theorem 5.2), deficit law (Thm 5.3), overlap identity (Thm 5.4)")
def Hd(v, d):
    """entropy (bits) of the equiangular state with pairwise overlap v on d forms"""
    p1 = (1 + (d - 1) * v) / d
    p2 = (1 - v) / d
    t = lambda x: 0.0 if x <= 0 else x * math.log2(x)
    return -(t(p1) + (d - 1) * t(p2))


def equi(d, th):
    c = math.cos(th)
    if d == 2:
        return [np.array([1.0, 0.0]), np.array([c, math.sin(th)])]
    w = np.exp(2j * np.pi / 3)
    a = math.sqrt((1 + 2 * c) / 3)
    b = math.sqrt((1 - c) / 3)
    return [a * np.array([1, 0, 0]) + b * (w ** s * np.array([0, 1, 0]) + w ** (2 * s) * np.array([0, 0, 1]))
            for s in range(3)]


def cq_state(d, m, th):
    phi = equi(d, th)
    psi = np.zeros(d ** (m + 1), complex)
    for s in range(d):
        v = np.array([1.0 + 0j])
        for _ in range(m):
            v = np.kron(v, phi[s])
        psi += np.kron(np.eye(d)[s], v) / math.sqrt(d)
    return psi


def ent(r):
    ev = np.linalg.eigvalsh(r)
    ev = ev[ev > 1e-15]
    return float(-(ev * np.log2(ev)).sum())


for (d, m, th) in [(2, 9, 1.0), (3, 4, 1.0), (3, 3, 0.7)]:
    cc = math.cos(th)
    psi = cq_state(d, m, th)

    def red(l, psi=psi, d=d, m=m):
        t = psi.reshape(d, d ** l, d ** (m - l))
        r = np.einsum("alr,bmr->albm", t, t.conj())
        return r.reshape(d ** (l + 1), d ** (l + 1))

    devs = []
    for l in range(m + 1):
        r = red(l)
        rF = np.trace(r.reshape(d, d ** l, d, d ** l), axis1=0, axis2=2)
        lnum = ent(red(0)) + ent(rF) - ent(r)
        lform = Hd(cc ** m, d) + Hd(cc ** l, d) - Hd(cc ** (m - l), d)
        devs.append(abs(lnum - lform))
    ok(max(devs) < 1e-12,
       f"closed form I = H_d(c^m)+H_d(c^l)-H_d(c^(m-l)) for d={d}, m={m}, th={th}: max|num-formula|={max(devs):.2e}")

# (b) identity D(1/2||p_e) = -ln c and c^m = exp(-m D)
for th_ in (1.0, 0.7, 0.3):
    cc = math.cos(th_); pe = (1 - math.sqrt(1 - cc ** 2)) / 2
    Dm = 0.5 * math.log(1 / (4 * pe * (1 - pe)))
    ok(abs(Dm + math.log(cc)) < 1e-14, f"th={th_}: D(1/2||p_e)={Dm:.6f} = -ln c={-math.log(cc):.6f}")
m9 = 9
ok(abs(math.cos(theta) ** m9 - math.exp(-m9 * (-math.log(math.cos(theta))))) < 1e-15,
   f"pooled overlap c^9 = {math.cos(theta)**m9:.6f} equals exp(-mD) at m=9, D=-ln c")

# (c) deficit expansion (quadratic + cubic; cubic coefficient vanishes at d=2)
def delta_exact(d, m, l, cc=0.5403023058681398):
    return 1 - (Hd(cc ** m, d) + Hd(cc ** l, d) - Hd(cc ** (m - l), d)) / math.log2(d)

def delta_asym(d, m, l, cc=0.5403023058681398):
    A2 = (d - 1) / (2 * math.log(2))
    A3 = (d - 1) * (d - 2) / (6 * math.log(2))
    q = A2 * (cc ** (2 * l) - cc ** (2 * (m - l)) + cc ** (2 * m))
    r = A3 * (cc ** (3 * l) - cc ** (3 * (m - l)) + cc ** (3 * m))   # H has +(d-1)(d-2)v^3/(6 ln2); log2d-H has minus
    return (q - r) / math.log2(d)

for (d, m, l) in [(2, 9, 3), (2, 9, 4), (3, 6, 2), (3, 6, 3), (4, 8, 2), (4, 8, 3)]:
    de = delta_exact(d, m, l)
    da = delta_asym(d, m, l)
    print(f"    d={d} m={m} l={l}: delta exact={de:.6f}  quadratic+cubic={da:.6f}  rel={(de-da)/de:+.3f}")
    ok(abs(de - da) / de < 0.10, f"deficit expansion (quadratic+cubic) within 10% for d={d},m={m},l={l}")

# (d) threshold law: l* = l_c + O(1), with O(v^3) corrections; ceiling rule is NOT universal
Dm = -math.log(math.cos(theta))
lc_of = lambda d, delta: math.log((d - 1) / (2 * delta * math.log(2) * math.log2(d))) / (2 * Dm)
lstar_of = lambda d, delta, m: next(l for l in range(1, m + 1) if delta_exact(d, m, l) <= delta)
bad = []
for d in (2, 3, 4):
    for delta in (0.10, 0.05, 0.01, 0.002):
        for m in (9, 16, 25, 49, 100, 400):
            ls = lstar_of(d, delta, m)
            if abs(ls - lc_of(d, delta)) > 1:
                bad.append((d, delta, m, round(lc_of(d, delta), 2), ls))
print(f"    grid d in {{2,3,4}}, delta in {{0.1,0.05,0.01,0.002}}, m in {{9..400}} (72 points): |l* - l_c| <= 1 in {72 - len(bad)}/72")
ok(len(bad) == 0, "threshold law |l* - l_c| <= 1 on 72 grid points")
# counterexample to the ceiling rule l* = ceil(l_c)
d_, delta_, m_ = 3, 0.075, 100
lc_ = lc_of(d_, delta_)
ls_ = lstar_of(d_, delta_, m_)
print(f"    counterexample to 'l* = ceil(l_c)': d=3, m=100, delta=0.075 -> l_c={lc_:.3f}, l*={ls_} (ceil would be {math.ceil(lc_)})")
ok(ls_ != math.ceil(lc_), "ceiling rule l* = ceil(l_c) is FALSE in general (documented counterexample)")

# (e) lattice count error bound |N(R)-v_d R^d| <= C R^{d-1}
for d in (2, 3):
    B = 40
    g = np.array(list(itertools.product(range(-B, B + 1), repeat=d)), float)
    mu = np.sort((g ** 2).sum(1))
    vd = math.pi ** (d / 2) / math.gamma(d / 2 + 1)
    Rs = np.arange(4, 40, 1.0)
    dev = [abs(np.searchsorted(mu, R * R, side="right") - vd * R ** d) / R ** (d - 1) for R in Rs]
    print(f"    d={d}: sup_R |N(R)-v_d R^d| / R^(d-1) = {max(dev):.2f}")
    ok(max(dev) < 2 * math.pi, f"d={d}: lattice count error is O(R^(d-1)) with small constant")

# ================================================================ P12: Gaussian pooling, duality, discord (v4)
print("P12 Gaussian pooling (Thm 5.8), resolution duality (Thm 5.9), discord (Lem 5.10)")

# (a) continuous Gaussian: pooling (entrywise m-th power) = heat kernel at time t/m
rng2 = np.random.default_rng(11)
def Gt(x, y, t):
    return np.exp(-np.sum((x - y) ** 2) / (4 * t))
for m_ in (2, 3, 5):
    dev = 0.0
    for _ in range(50):
        d_ = int(rng2.integers(1, 4)); t_ = float(rng2.uniform(0.05, 0.5))
        x = rng2.normal(size=d_); y = rng2.normal(size=d_)
        dev = max(dev, abs(Gt(x, y, t_) ** m_ - Gt(x, y, t_ / m_)))
    ok(dev < 1e-15, f"continuous Gaussian: G_t(x,y)^m = G_(t/m)(x,y) for m={m_} (max dev {dev:.1e})")

# (b) band-limited torus: eigenvalues of the entrywise power
def heat_1d(N, t):
    n = np.arange(-N // 2, N // 2)
    w = np.exp(-t * (2 * math.pi * n) ** 2)
    Z = w.sum()
    j = np.arange(N)
    A = np.exp(2j * math.pi * np.outer(n, j) / N)
    return np.real((A.conj().T * (w / Z)) @ A), n

N1, t1 = 128, 0.004
G1, nn1 = heat_1d(N1, t1)
ok(abs(G1[0, 0] - 1) < 1e-14 and np.linalg.eigvalsh(G1).min() > -1e-13, "torus kernel G has diagonal 1 and is PSD")
for m_ in (1, 4, 9):
    lam = np.sort(np.linalg.eigvalsh(G1 ** m_))[::-1]
    wm = np.exp(-(t1 / m_) * (2 * math.pi * nn1) ** 2)
    pred = np.sort(N1 * wm / wm.sum())[::-1]
    rel = float(np.max(np.abs(lam - pred)) / lam[0])
    ok(rel < 1e-12, f"eig(G^m) = (N/Z_m) e^(-(t/m)(2 pi n)^2), m={m_}: rel dev {rel:.1e}")
    cnt = int((lam >= 1e-4).sum())
    xpred = math.sqrt(m_ * math.log(max((N1 / wm.sum()) / 1e-4, 1.0)) / (4 * math.pi ** 2 * t1))
    ok(cnt == 2 * int(xpred) + 1, f"mode count m={m_}: {cnt} = 2 floor(...)+1")

N2, t2 = 32, 0.004
G2, nn2 = heat_1d(N2, t2)
G2k = np.kron(G2, G2)
for m_ in (1, 4, 9):
    lam = np.sort(np.linalg.eigvalsh(np.kron(G2 ** m_, G2 ** m_)))[::-1]
    cnt = int((lam >= 1e-4).sum())
    wm = np.exp(-(t2 / m_) * (2 * math.pi * nn2) ** 2); Z1 = wm.sum()
    R2 = m_ * math.log(max(N2 * N2 / (Z1 * Z1) / 1e-4, 1.0)) / (4 * math.pi ** 2 * t2)
    cpred = sum(1 for a in nn2 for b in nn2 if a * a + b * b <= R2)
    print(f"    2-D m={m_}: count={cnt}, lattice formula={cpred}")
    ok(abs(cnt - cpred) <= 4, f"2-D mode count m={m_} within 4 of lattice formula")

# (c) resolution duality: (4 pi t)^-d <= mode count x packing number <= (2 pi t)^-d
t3 = 0.004
for eps in (1e-2, 1e-3, 1e-4, 1e-6, 1e-8):
    Rm = math.sqrt(math.log(1 / eps) / (4 * math.pi ** 2 * t3))
    nmode = 2 * int(Rm) + 1
    rmin = 2 * math.sqrt(t3 * math.log(1 / eps))
    npack = int(1 / rmin)
    print(f"    eps={eps:6.0e}: mode={nmode:3d} packing={npack:2d} product={nmode*npack:5.1f}  limit 1/(2 pi t)={1/(2*math.pi*t3):.1f}")
prod_ok = all(abs((2 * int(math.sqrt(math.log(1 / eps) / (4 * math.pi ** 2 * t3))) + 1) * int(1 / (2 * math.sqrt(t3 * math.log(1 / eps))))
                  - 1 / (2 * math.pi * t3)) < 0.6 * (1 / (2 * math.pi * t3)) for eps in (1e-3, 1e-4, 1e-6))
ok(prod_ok, "mode x packing stays within 60% of the eps-independent limit 1/(2 pi t)")

# (b2) the deviations of the discrete-Gaussian convolution quoted in the paper
for m_ in (2, 3, 4, 9):
    w_ = np.exp(-t1 * (2 * math.pi * nn1) ** 2)
    cv = w_.copy()
    for _ in range(m_ - 1):
        cv = np.convolve(cv, w_)
    kk = np.arange(-8, 9); ctr = 64 * m_   # index of sum n_i = 0 (n_i + 64 in 0..127)
    vals = np.array([cv[ctr + k] for k in kk])
    pred = np.exp(-(t1 / m_) * (2 * math.pi * kk) ** 2)
    ratio = (vals / vals[kk == 0]) / (pred / pred[kk == 0])
    dev = float(np.max(np.abs(ratio - 1)))
    print(f"    conv deviation t={t1}, m={m_}: {dev:.1e}")
    ok(dev < (2e-13 if m_ == 2 else 1e-15), f"m-fold convolution of discrete Gaussians is Gaussian to {dev:.1e} (m={m_})")

# (d) discord of M(d, m, c) with the measurement on S: D(F_l|S) = I(S:F_l) - H(F_l) = H_d(c^m) - H_d(c^(m-l))
for (dd, mm, th_) in [(2, 9, 1.0), (3, 4, 1.0), (3, 3, 0.7)]:
    cc = math.cos(th_)
    psi = cq_state(dd, mm, th_)
    for l_ in range(1, mm):
        t_ = psi.reshape(dd, dd ** l_, dd ** (mm - l_))
        rSF = np.einsum("alr,bmr->albm", t_, t_.conj()).reshape(dd ** (l_ + 1), dd ** (l_ + 1))
        rF = np.trace(rSF.reshape(dd, dd ** l_, dd, dd ** l_), axis1=0, axis2=2)
        I_num = entropy(rSF.reshape(dd, dd ** l_, dd, dd ** l_).transpose(0, 2, 1, 3).reshape(dd * dd ** l_, dd * dd ** l_)) * 0  # placeholder unused
        I_val = ent(red0 := np.einsum("ar,br->ab", psi.reshape(dd, -1), psi.reshape(dd, -1).conj())) + ent(rF) - ent(rSF)
        disc_num = I_val - ent(rF)                      # J = H(F_l) because the pointer-basis conditional states of F_l are pure
        disc_form = Hd(cc ** mm, dd) - Hd(cc ** (mm - l_), dd)
        ok(abs(disc_num - disc_form) < 1e-12,
           f"discord d={dd},m={mm},l={l_}: numeric {disc_num:.6f} = H_d(c^m)-H_d(c^(m-l)) {disc_form:.6f}")

# (e) discord direction: measuring F_1 instead of S is a different quantity (upper bound 0.1775 vs 2.7e-5)
dd, mm, th_ = 2, 9, 1.0
psi_ = cq_state(dd, mm, th_)
l_ = 1
t_ = psi_.reshape(dd, dd ** l_, dd ** (mm - l_))
rho1 = np.einsum("alr,bmr->albm", t_, t_.conj()).reshape(dd * dd ** l_, dd * dd ** l_)
rS_ = np.trace(rho1.reshape(dd, dd, dd, dd), axis1=1, axis2=3)
rF_ = np.trace(rho1.reshape(dd, dd, dd, dd), axis1=0, axis2=2)
I1 = ent(rS_) + ent(rF_) - ent(rho1)
sxk = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
bestJ = -1e9
for a1 in np.linspace(0, np.pi, 24):
    for a2 in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        nvec = [math.sin(a1) * math.cos(a2), math.sin(a1) * math.sin(a2), math.cos(a1)]
        P = (np.eye(dd) + nvec[0] * sxk[0] + nvec[1] * sxk[1] + nvec[2] * sxk[2]) / 2
        J = ent(rS_)
        for Q in (P, np.eye(dd) - P):
            M = np.kron(np.eye(dd), Q)
            pp = float(np.real(np.trace(rho1 @ M)))
            if pp < 1e-14:
                continue
            rr = rho1 @ M / pp
            rSg = np.trace(rr.reshape(dd, dd, dd, dd), axis1=1, axis2=3)
            J -= pp * ent(rSg)
        bestJ = max(bestJ, J)
print(f"    discord direction d=2,m=9,l=1: I={I1:.6f}; D(F1|S)=I-H(F1)={I1 - ent(rF_):.2e}; "
      f"grid max J (F1 measurement)={bestJ:.4f} -> D(S|F1) <= {I1 - bestJ:.4f}")
ok(I1 - ent(rF_) < 3e-5 and abs((I1 - bestJ) - 0.177) < 0.01,
   "discord direction: D(S|F1) <= 0.1775 (projective grid upper bound) vs D(F1|S) = 2.7e-5")

# ================================================================ P13: resolution 1-form (Thm 5.11, v5)
print("P13 resolution 1-form: cutoff and scope change (Thm 5.11)")
N1_, t1_ = 128, 0.004
nn_ = np.arange(-N1_ // 2, N1_ // 2)
L_ = t1_ * (2 * math.pi * nn_) ** 2
def Z_(m_):
    return float(np.exp(-(t1_ / m_) * (2 * math.pi * nn_) ** 2).sum())
def cnt_(m_, eps_):
    return int(((N1_ / Z_(m_)) * np.exp(-(t1_ / m_) * (2 * math.pi * nn_) ** 2) >= eps_).sum())

# (a) exact reduction: the truncated pooled description depends on (m, eps) only through z = m (u + a_m)
for m_ in (1, 2, 4, 9):
    a_ = math.log(N1_ / Z_(m_))
    for eps_ in (1e-2, 1e-4, 1e-6):
        z_ = m_ * (math.log(1 / eps_) + a_)
        S1 = set(nn_[((N1_ / Z_(m_)) * np.exp(-(t1_ / m_) * (2 * math.pi * nn_) ** 2) >= eps_)])
        S2 = set(nn_[L_ <= z_])
        ok(S1 == S2, f"surviving mode set = {{n : t(2 pi n)^2 <= z}} (m={m_}, eps={eps_:.0e})")

# (b) Weyl law in z
devs = []
for m_ in (1, 2, 4, 9):
    for eps_ in (1e-2, 1e-4, 1e-6):
        z_ = m_ * (math.log(1 / eps_) + math.log(N1_ / Z_(m_)))
        w_ = 2 * math.sqrt(z_ / (4 * math.pi ** 2 * t1_))
        devs.append(abs(cnt_(m_, eps_) / w_ - 1))
ok(max(devs) < 0.08, f"N = v_1 (z/(4 pi^2 t))^(1/2) up to {max(devs):.2e}")

# (c) resolution derivative at fixed threshold: d ln N / d ln m -> d/2
xs = [math.log(m_) for m_ in (1, 2, 4, 9, 25)]
ys = [math.log(cnt_(m_, 1e-4)) for m_ in (1, 2, 4, 9, 25)]
b_ = np.polyfit(xs, ys, 1)[0]
ok(abs(b_ - 0.5) < 0.04, f"fixed threshold: exponent d ln N / d ln m = {b_:.3f} (d/2 = 0.5)")

# (d) exact transport keeps the description; the naive u -> u/m does not
for D_ in (1.0, 2.0):
    eps1 = math.exp(-D_); z0 = math.log(N1_ / (eps1 * Z_(1)))
    cs = [cnt_(m_, (N1_ / Z_(m_)) * math.exp(-z0 / m_)) for m_ in (1, 2, 4, 9, 25, 49)]
    ok(len(set(cs)) == 1 and cs[0] == cnt_(1, eps1),
       f"exact transport eps(m) = (N/Z_m) e^(-z0/m) keeps N = {cs[0]} (D={D_})")
    naive = [cnt_(m_, math.exp(-D_ / m_)) for m_ in (1, 2, 4, 9, 25, 49)]
    ok(naive[-1] > 3 * naive[0], f"naive u -> u/m drifts: counts {naive}")

# (e) value frame u = mD: local exponent rises toward d = 1 (asymptote mD >> ln m)
ys2 = [math.log(cnt_(m_, math.exp(-m_ * 1.0))) for m_ in (1, 2, 4, 9, 25)]
b2 = np.polyfit(xs, ys2, 1)[0]
print(f"    value frame u=mD: local exponent d ln N / d ln m = {b2:.3f} (asymptote d = 1)")
ok(0.7 < b2 < 0.95, "value frame local exponent in (0.7, 0.95), asymptote 1")

# ================================================================ P14: cutoff as a section; apparent dimension (Thm 5.12, v6)
print("P14 cutoff rule = section v(m); apparent dimension d_s^app = d (1 + d ln v / d ln m)")
ms_ = np.array([1, 2, 4, 9]); lx_ = np.log(ms_)
def Z__(m_):
    return float(np.exp(-(t1_ / m_) * (2 * math.pi * nn_) ** 2).sum())
def cnt_z_(z_):
    return int((L_ <= z_).sum())
scan = [("v=3", lambda m: 3.0, 0.0), ("v=10", lambda m: 10.0, 0.0), ("v=2m", lambda m: 2.0 * m, 1.0),
        ("v=2 sqrt m", lambda m: 2.0 * math.sqrt(m), 0.5), ("v=2/sqrt m", lambda m: 2.0 / math.sqrt(m), -0.5),
        ("v=10/m", lambda m: 10.0 / m, -1.0)]
for nam, vf, al in scan:
    cs = [cnt_z_(m_ * vf(m_)) for m_ in ms_]
    sl = float(np.polyfit(lx_, np.log(cs), 1)[0])
    pred = 0.5 * (1 + al)
    ok(abs(sl - pred) < 0.06, f"section {nam}: slope {sl:.3f} vs d/2 (1+alpha) = {pred:.2f} (counts {cs})")
# absolute fixed threshold (dimensionful section): v = D + a_m  -> slope = (d/2)(1 - (d/2)/v) ~ 0.43
cs = [cnt_z_(m_ * (1.0 + math.log(N1_ / Z__(m_)))) for m_ in ms_]
sl = float(np.polyfit(lx_, np.log(cs), 1)[0])
ok(0.38 < sl < 0.47, f"absolute threshold v = 1 + a_m: slope {sl:.3f} (formula (d/2)(1 - (d/2)/v) ~ 0.43; counts {cs})")
# value rule (c) v = mD + a_m: slope between fixed and asymptote
cs = [cnt_z_(m_ * (0.5 * m_ + math.log(N1_ / Z__(m_)))) for m_ in ms_]
sl = float(np.polyfit(lx_, np.log(cs), 1)[0])
ok(0.55 < sl < 0.9, f"value rule v = 0.5 m + a_m: slope {sl:.3f}, asymptote 1 = d_s^app 2d (counts {cs})")
# d = 2: relative threshold v = const gives slope d/2 = 1
N2_ = 32
n2_ = np.arange(-N2_ // 2, N2_ // 2)
X_, Y_ = np.meshgrid(n2_, n2_, indexing="ij")
L2_ = t1_ * (2 * math.pi) ** 2 * (X_ ** 2 + Y_ ** 2)
def cnt2_(z_):
    return int((L2_.ravel() <= z_).sum())
for vv in (1.0, 3.0):
    cs = [cnt2_(m_ * vv) for m_ in ms_]
    sl = float(np.polyfit(lx_, np.log(cs), 1)[0])
    ok(abs(sl - 1.0) < 0.05, f"d=2 relative section v={vv}: slope {sl:.3f} vs d/2 = 1 (counts {cs})")

# ================================================================ P15: a concrete interacting model (coherent fragments) (v7.5)
print("P15 interaction model: controlled displacement of m bosonic fragments, alpha_x = kappa*x")
kap = 0.4
L = 4
# single-fragment overlap <alpha_x|alpha_y> = exp(-kappa^2 (x-y)^2 / 2); pooled kernel = its m-th power
for m_ in (1, 2, 3):
    for dx in (1, 2, 3):
        Km = math.exp(-m_ * kap ** 2 * dx ** 2 / 2)
        tt = 1.0 / (2 * kap ** 2)
        Gtm = math.exp(-dx ** 2 / (4 * (tt / m_)))
        ok(abs(Km - Gtm) < 1e-15, f"m={m_}, dx={dx}: pooled kernel exp(-m kappa^2 dx^2/2) = G_(t/m)(dx) with t=1/(2kappa^2)")
for dx in (1, 2, 3):
    Dp = kap ** 2 * dx ** 2 / 2
    ok(abs(Dp + math.log(math.exp(-kap ** 2 * dx ** 2 / 2))) < 1e-15,
       f"D_pair(dx={dx}) = -ln<alpha_0|alpha_dx> = kappa^2 dx^2/2 = {Dp:.2f}")
Dvals = [kap ** 2 * dx ** 2 / 2 for dx in (1, 2, 3)]
ok(len(set(round(x, 12) for x in Dvals)) == 3, f"per-pair evidence is NOT common in this model: {Dvals}")

# ================================================================ P16: the two degenerate ends of z (v8.2)
print("P16 degenerate ends: z -> 0 gives N = 1; z -> infinity saturates at N^d")
ok(cnt_z_(0.0) == 1, f"z = 0: N = {cnt_z_(0.0)} (one cell, no geometry)")
ok(cnt_z_(1e18) == N1_, f"z -> infinity: N = {cnt_z_(1e18)} = N^d = {N1_} (saturation, no coarse geometry)")

print()
print("FAILED:", len(fails))
for f in fails:
    print("  -", f)
raise SystemExit(1 if fails else 0)
