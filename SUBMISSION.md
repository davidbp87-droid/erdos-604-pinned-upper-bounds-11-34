# Submission — Erdős Problem #604, finite partial result

Explicit triangular-lattice locally k-distance sets proving
L(5)>=12, L(6)>=13, L(7)>=16, L(8)>=19, L(9)>=21, L(10)>=24,
L(11)>=27, L(12)>=28, L(13)>=31, L(14)>=34, hence pinned-distance
upper bounds f(n)<=5,5,6,7,7,7,8,8,8,9,9,10,10,10,11,11,11,12,13,13,
13,14,14,14 for n=11..34 (nonzero-distance convention). Finite partial
only: not a complete solution of #604 ($500), not prize-eligible, no
exact value or optimality claimed for n>=11, f(11) in {4,5} not
decided. Most sets are k-distance sets essentially known from
Erdős–Fishburn (1996); this is declared in the README. The weak form
of #604 was proved by OpenAI in 2026; the strong form remains open.

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes.
AI disclosure: this work was produced with Muse (Meta) Spark 1.3.
David authorised this submission and did not personally check the
mathematics. No peer review.

Verification: verify.py (exact integer axial distances, table asserted,
4 negative controls rejected) and verify2.py (independent exact
Fraction Cartesian implementation, mutation control rejected) both
PASS on all 10 sets; clean-copy run of ./run.sh PASS; SHA256SUMS
included.
