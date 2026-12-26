# Erdős Problem #236: f(n) = #{k ≥ 0 : n − 2^k prime} for all n < 4·10^12 — no n has f(n) ≥ 26

Erdős #236 asks whether f(n) = o(log n). This is finite data, not progress on the asymptotic question. It extends our
verified computations to 10^11 (jmg4aa) and 10^12 (backlands420/erdos-236-first-occurrences-1e12) by a factor of 4.

**Results (odd n with 10^12 < n < 4·10^12, exhaustive; even n have f(n) ≤ 2):**

- **max f(n) = 25**, attained exactly at **n = 1,609,691,792,775** and **n = 3,707,213,622,255**. Together with the 10^12
  run, the only n < 4·10^12 with f(n) = 25 are 479,434,718,685 (= a(25)), 1,609,691,792,775 and 3,707,213,622,255.
- **No n < 4·10^12 has f(n) ≥ 26, so the next term a(26) of OEIS A109926 is greater than 4·10^12.**
- Counts in (10^12, 4·10^12) with f(n) = m: 18: 679,414 · 19: 150,815 · 20: 30,879 · 21: 5,546 · 22: 964 · 23: 167 ·
  24: 17 · 25: 2. All 6,696 n with f ≥ 21 are listed in `logs/hits_f_ge_21_1e12_4e12.txt` (the 19 with f ≥ 24 below).
- Every n with f(n) ≥ 23 and n < 4·10^12 is divisible by 3 (proof below); all 6,696 listed n are.

| n | f(n) |
|---|---|
| 1,609,691,792,775 | 25 |
| 3,707,213,622,255 | 25 |
| 1,145,299,797,015 · 1,179,281,397,405 · 1,233,231,413,865 · 1,319,988,601,035 · 1,330,030,336,635 · 1,493,590,760,805 · 2,216,428,367,835 · 2,238,546,451,515 · 2,321,644,317,135 · 2,370,216,054,135 · 2,385,136,989,345 · 2,480,616,560,565 · 2,488,206,232,545 · 3,370,869,008,205 · 3,601,983,407,895 · 3,724,705,335,195 · 3,853,700,705,385 | 24 |

Small bound (re-proved by the reviewer): for n < 4·10^12 only k = 1…41 can count; if n ≡ 1 (mod 3) every even k gives a
multiple of 3, so f ≤ 21 + 1; if n ≡ 2 (mod 3) every odd k does, so f ≤ 21. Hence f(n) ≥ 23 forces 3 | n.

## Method

`code/f236r.cpp` is the verified program `code/f236s_original.cpp` (primesieve 12.6, blocks of 2^32 odd n, 41 shifted
prime bitsets added into bit-sliced counters) with a start-of-range argument: the first block starts at or before the
first index and smaller n are filtered out. Run in three chunks of 10^12 (`logs/R_1.txt`, `R_2.txt`, `R_3.txt`; about
35 minutes each on 4 cores). On [9·10^11, 10^12] it reproduces the verified 10^12 log exactly
(`logs/test_9e11_1e12_f236r.txt`).

## Checks

- **Second program over the whole range:** `check_second/rv.cpp` (written by the blind reviewer of the 10^12 submission;
  own segmented Eratosthenes sieve, no primesieve, different memory layout), run on 750 windows of 4·10^9 covering
  (10^12, 4·10^12) (`check_second/runrv.sh`, outputs packed in `check_second/rvout.tar.gz`, 750 window files). `check_second/cmp_rv.py` (output in `check_second/cmp_rv_output.txt`): **identical** histograms for every m = 12…25 (e.g. 917,480,806 n with f = 12) and identical lists of the 6,696 n with f ≥ 21.
- **Second session** (before publishing): recomputed f(n) with its own Miller–Rabin test for all 19 n with f ≥ 24 and 60 random listed n (0 mismatches), and checked that the list has 6,696 entries, all divisible by 3.
- **Blind reviewer** (separate Claude instance, verdict CORRECT; files in `check_reviewer/`):
  - audited the f236s → f236r diff (start alignment, the n ≥ N0 filter, chunk edges at even 2·10^12 and 3·10^12, the
    range of k with K = 40 or 41, 6-bit counters, the m ≥ 12 candidate filter);
  - recomputed f(n) with its own deterministic Miller–Rabin for all 19 n with f ≥ 24 and 200 random n with f = 21…23:
    0 mismatches;
  - wrote its own brute force (`bf.c`, own segmented sieve, one pass per k) and compared every odd n on 7 windows
    (4.5·10^9 numbers: around both f = 25 values, across the chunk boundaries 2·10^12 and 3·10^12, at 10^12, just below
    4·10^12 and across 2^41): identical f values, histograms and f ≥ 21 lists.

Reproduce: `g++ -O3 -march=native -std=c++17 -I primesieve/include -o f236r code/f236r.cpp libprimesieve.a -lpthread &&
./f236r 1000000000000 2000000000000 > R_1.txt` (and the two other chunks).

Tools: Claude Opus wrote and ran the programs. No human check is claimed.
