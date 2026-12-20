#!/usr/bin/env python3
"""Exploratory checks for candidate next theorems (not part of the paper yet).

Idea A  Gaussian fragment readout + pooling (entrywise / Hadamard product of the
        single-fragment overlap kernel) => the pooled kernel acts as a heat kernel at time t/m.
Idea B  mode count (#lambda >= eps) vs packing count (cells pairwise overlap < eps)
        move in OPPOSITE directions with eps for the same kernel.

only numpy/stdlib.  python3 explore_ideas.py
"""
import math
import numpy as np


def heat_1d(N, t):
    """Correlation kernel on a circle of circumference 1 sampled at N points:
    G(x_j, x_l) = sum_n e^{-t (2 pi n)^2} e^{2 pi i n (j-l)/N} / Z,  Z = sum_n e^{-t (2 pi n)^2}.
    Diagonal = 1, trace = 1; eigenvalues = e^{-t (2 pi n)^2} / Z (n = -N/2 .. N/2-1)."""
    n = np.arange(-N // 2, N // 2)
    w = np.exp(-t * (2 * math.pi * n) ** 2)
    Z = w.sum()
    j = np.arange(N)
    A = np.exp(2j * math.pi * np.outer(n, j) / N)       # (N, N): A[n, j]
    K = (A.conj().T * (w / Z)) @ A
    return np.real(K)


print("=" * 78)
print("Idea A (1-D): K1 = heat-correlation kernel at time t (diag 1); pooling of m fragments = K1 ** m (entrywise)")
N, t = 128, 0.004
K1 = heat_1d(N, t)
ev = np.linalg.eigvalsh(K1)
print("K1: diag=%.6f  min eig=%.2e  trace(N)=%.1f" % (K1[0, 0], ev.min(), np.trace(K1)))
n = np.arange(-N // 2, N // 2)
w = np.exp(-t * (2 * math.pi * n) ** 2)
Z = w.sum()
print("eig check: max |eig(K1) - (N/Z) e^{-t k^2}| = %.2e" % float(np.max(np.abs(np.sort(ev) - np.sort(N * w / Z)))))
for m in (1, 4, 9):
    Km = K1 ** m
    lam = np.sort(np.linalg.eigvalsh(Km))[::-1]
    wm = np.exp(-(t / m) * (2 * math.pi * n) ** 2)
    Zm = wm.sum()
    pred = np.sort(N * wm / Zm)[::-1]
    eps = 1e-4
    cnt = int((lam >= eps).sum())
    x = math.sqrt(m * math.log(max((N / Zm) / eps, 1.0)) / (4 * math.pi ** 2 * t))
    cnt_pred = 2 * int(x) + 1
    print("m=%d: max rel dev eig vs Gaussian(t/m) = %.2e ; count(lam>=1e-4)=%d ; lattice formula=2*sqrt(m ln((N/Zm)/eps)/(4pi^2 t))+1=%d"
          % (m, float(np.max(np.abs(lam - pred)) / lam[0]), cnt, cnt_pred))

print("=" * 78)
print("Idea A (2-D): K2 = kron(K1, K1); pooled = kron(K1**m, K1**m)")
N2, t2 = 32, 0.004
K1b = heat_1d(N2, t2)
nn = np.arange(-N2 // 2, N2 // 2)
for m in (1, 4, 9):
    K2m = np.kron(K1b ** m, K1b ** m)
    lam2 = np.sort(np.linalg.eigvalsh(K2m))[::-1]
    eps = 1e-4
    cnt = int((lam2 >= eps).sum())
    wm = np.exp(-(t2 / m) * (2 * math.pi * nn) ** 2)
    Z1 = wm.sum()
    R2 = m * math.log(max((N2 * N2) / (Z1 * Z1) / eps, 1.0)) / (4 * math.pi ** 2 * t2)
    cnt_pred = sum(1 for a in nn for b in nn if a * a + b * b <= R2)
    print("m=%d: count(lam>=1e-4)=%d ; lattice formula with R^2=%.1f gives %d" % (m, cnt, R2, cnt_pred))

print("=" * 78)
print("Idea B: mode count vs packing count, same heat kernel (1-D, t=0.004), same eps")
for eps in (1e-2, 1e-3, 1e-4, 1e-6, 1e-8):
    Rmode = math.sqrt(math.log(1 / eps) / (t * 4 * math.pi ** 2))
    nmode = 2 * int(Rmode) + 1
    dmin = math.sqrt(4 * t * math.log(1 / eps))
    npack = int(1 / dmin)
    print("eps=%6.0e: mode count=%4d (grows)   packing number=%4d (shrinks)" % (eps, nmode, npack))
