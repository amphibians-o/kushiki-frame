# Final confirmation pass (v4.2) — fixes from your pass on v4.1

Read ONLY `paper.md`, `verify_shared_form.py`, `RESULTS.txt`, `Kushiki.lean` here. No shell.

Since your last pass:
1. Discord direction (§5.9 warning): now says the projective grid on F_1 reaches J = 0.6003 (0.6003 in RESULTS), so D(S|F_1) <= 0.1775 IS an upper bound; explicitly says no lower bound is claimed; states the two coincide only if a measurement on F_1 saturates J = H(F_1) = 0.77774 = the S-measurement value.
2. Numbers now in RESULTS: `conv deviation` lines: m=2: 1.1e-13, m=3: 4.4e-16, m=4: 3.3e-16, m=9: 3.3e-16 -> 4 new [OK]; total 78 [OK] / 0 [FAIL] (P12 = 32).
3. (b)/(c) confusion: all mentions now say the identification epsilon = e^{-mD} is Conjecture 5.7 (c); §9 item 2 rewritten (no "derived from pooling", no "em evidence").
4. Lean docstring: "Theorem 5.4 / 5.8 (pooling = entrywise power)".
Answer: for each of 1-4 yes/no + any remaining error; 判定 A or B. Japanese, <= 400 chars.
