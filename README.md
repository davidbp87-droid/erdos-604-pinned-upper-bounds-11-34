# Erdős Problem #604 — explicit pinned-distance upper bounds f(n), n=11..34

**Finite partial result only.** This does not solve Erdős Problem #604
($500 prize, pinned distance problem), is not a complete solution, and
is not prize-eligible. The weak form (some pin sees n^(1-o(1)) distinct
distances) was proved by OpenAI in 2026 (Lean-verified; Erdős Problem
a Day, 14 Oct 2026); the strong n/sqrt(log n) form remains open.
No complete claim is made or duplicated here.

## Definitions

For an n-point planar set A, a pin x in A sees
#{|x-y| : y in A, y != x} distinct nonzero distances. Let

  f(n) = min over n-point sets A of max over pins x of that count,
  L(k) = max size of a locally k-distance set (every pin sees <= k).

Then f(n) = min{k : n <= L(k)}, since subsets of locally k-distance
sets are locally k-distance. (The problem page counts d(x,x)=0 as well;
add 1 to every f-value below for that convention.)

Known before this note (Erdős Problem a Day report on #604, wave w002,
accessed 2026-12-28): exact f(n) through n=10, with f(10)=4 via a
proper locally 4-distance 10-point set (two regular pentagons) and the
published L(3)=8; f(11) in {4,5} is the next unresolved case. We do
not decide f(11).

## Finite result

Explicit triangular-lattice sets (axial coordinates in `sets.json`;
point (q,r) = q(1,0) + r(1/2, sqrt(3)/2), squared distance
dq^2+dq*dr+dr^2) proving L(k) >= n for

  (k,n) = (5,12), (6,13), (7,16), (8,19), (9,21), (10,24),
          (11,27), (12,28), (13,31), (14,34),

hence the upper bounds

  n:    11 12 13 14 15 16 17 18 19 20 21 22 23 24
  f(n)<= 5  5  6  7  7  7  8  8  8  9  9 10 10 10
  n:    25 26 27 28 29 30 31 32 33 34
  f(n)<=11 11 11 12 13 13 13 14 14 14

No exact value, lower bound, or optimality is claimed for n>=11.
For comparison the regular n-gon gives only f(n) <= floor(n/2).

Honesty about novelty: most of these sets are in fact k-distance sets
(total distinct distances = k, checked by verify.py), and
Erdős–Fishburn (1996) already exhibited triangular-lattice
k-distance sets with (k,n) = (7,16), (8,19), (9,21), (10,25), (11,27),
(13,31), with g(5)=12 and g(6)=13 exact (g(k) = largest k-distance
set); g(7)=16 was proved in 2026 (Hexagon 2610.00534). So the
individual (k,n) pairs above are essentially known constructions;
what is collected here is the explicit coordinate list, the exact
verification, and the resulting f(n) upper-bound table for n=11..34,
which we did not locate stated in this form. The n=28 set is proper
locally 12-distance (13 total distances). Attempts that did not
succeed (no claim): locally 4-distance 11 points, locally 5-distance
13 points, locally 6-distance 14 points, and locally 7-distance
17 points were searched by simulated annealing in triangular/square
lattices and by CP-SAT (triangular patch, (n,k)=(14,6), UNKNOWN after
110 s) and by two-ring symmetric families; nothing beating the table
was found. That is evidence about the search, not a proof.

## Novelty check (2026-12-28, before computing and before publishing)

- OEIS: searches for "pinned distance problem", "pinned distances",
  "locally distance set maximum", "k-distance set maximum points" and
  the sequence 1,1,2,2,3,3,3,4,4 returned no relevant sequence; hence
  there is no OEIS b-file or Links section for f(n)/L(k) to check.
- Zenodo: web search located only asymptotic #604 records (e.g.
  polylogarithmic-loss mean pinned distances, 16 Dec 2026); the Zenodo
  API returned 403. DataCite API query "Erdos 604 pinned distances"
  returned 0 records.
- Erdős Problem a Day: #604 submissions located are asymptotic
  (bs82cv and h4zaos, JOrmazabal, 27 Dec 2026; 2j4j9t, Lean replay of
  OpenAI's weak-form proof) plus the wave-w002 report giving exact
  f(n) through n=10 and f(11) in {4,5}. No f(n) table for n>=11 located.
- teorth/erdosproblems: problems.yaml lists #604 open, prize $500;
  issue search for "604 pinned" / "locally four-distance" returned
  nothing relevant.
- Literature: Nozaki–Shinohara (arXiv:0906.0199) define locally
  k-distance sets and LDS_d(k); Erdős–Fishburn (1996) give g(k) above.
  This is a negative search, not a priority proof.

## Method

Simulated annealing (`search_sa.c`, run with `nice -n 10`) over subsets
of a triangular-lattice hexagonal patch (and, for comparison, a square
patch, which was worse at every n), minimising max pin count then the
sum of squared pin counts; n=11..24 and n=25..34 runs. The published
sets are the best found at the listed (n,k); coordinates are exact
integers, so verification is exact and does not depend on the search.

## Verification

- `verify.py`: exact integer axial squared distances; pin counts and
  total distances for all 10 sets; derives the f(n) table from subsets
  and asserts it; 4 negative controls, all rejected.
- `verify2.py`: independent second implementation in Cartesian
  coordinates with exact Fraction arithmetic; mutation control rejected.
- `./run.sh` runs both. Clean-copy test: PASS (see SUBMISSION.md).
- `SHA256SUMS` covers all package files.

## Signature and disclosure

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes.
AI disclosure: this work was produced with Muse (Meta) Spark 1.3.
David authorised this submission and did not personally check the
mathematics. No peer review.
