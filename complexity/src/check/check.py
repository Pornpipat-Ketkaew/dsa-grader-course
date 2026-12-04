#!/usr/bin/env python3
"""Checks the numbers in the course against simulation.

    python3 check.py

Every loop is simulated literally and its count compared with the exact formula
given in the solution; every recurrence is evaluated and compared with its closed
form; constants c, n0 from the proofs are checked over a large range of n.
For Θ claims without a closed form, the ratio count / claimed growth is printed for
n = 2^10 … 2^20 and must stay inside a narrow band (it must not drift to 0 or ∞).
"""
import math
import random
import sys
from fractions import Fraction
from functools import lru_cache

sys.setrecursionlimit(100000)
fails = 0
passed = 0


def ok(cond, what):
    global fails, passed
    if cond:
        passed += 1
    else:
        fails += 1
        print("FAIL:", what)


def exact(name, f, formula, ns):
    for n in ns:
        a, b = f(n), formula(n)
        if a != b:
            ok(False, "%s at n=%d: simulated %s, formula %s" % (name, n, a, b))
            return
    ok(True, name)


def theta(name, f, g, ns=None, band=1.6):
    """f(n)/g(n) must stay within a factor `band` over the doubling range."""
    ns = ns or [2 ** k for k in range(10, 19)]
    r = [f(n) / g(n) for n in ns]
    lo, hi = min(r), max(r)
    good = hi / lo <= band
    ok(good, "%s: ratios %s" % (name, ", ".join("%.3f" % x for x in r)))
    if good:
        print("  ok  %-55s ratio %.3f .. %.3f" % (name, lo, hi))


lg = math.log2
SMALL = list(range(1, 200))

# ---------------- chapter 01 ----------------
def c01_q1(n):
    x = 0
    for i in range(n):
        for j in range(i, n):
            x += 1
    return x
exact("01 q1 triangle", c01_q1, lambda n: n * (n + 1) // 2, SMALL)

def insertion_tj_reverse(n):
    a = list(range(n, 0, -1))
    checks = 0
    for j in range(1, n):
        key, i = a[j], j - 1
        while True:
            checks += 1
            if not (i >= 0 and a[i] > key):
                break
            a[i + 1] = a[i]
            i -= 1
        a[i + 1] = key
    return checks
exact("01 insertion sort worst Σt_j", insertion_tj_reverse, lambda n: n * (n + 1) // 2 - 1, range(2, 80))

ok(next(n for n in range(2, 5000) if 100 * lg(n) < n) == 997, "01 100 n lg n < n^2 from n=997")
ok(all(not (100 * lg(n) < n) for n in range(2, 997)), "01 B faster for 2..996")
ok(max(n for n in range(1, 2000) if n ** 3 <= 1e8) == 464, "01 n^3 budget 464")
ok(max(n for n in range(1, 60) if 2 ** n <= 1e8) == 26, "01 2^n budget 26")
ok(abs(4.5e6 * lg(4.5e6) - 9.95e7) < 1e6, "01 n log n budget 4.5e6")

def bubble_flag(a):
    a = list(a); n = len(a); comps = 0
    for k in range(1, n):
        sw = False
        for i in range(n - k):
            comps += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]; sw = True
        if not sw:
            break
    return comps
exact("01 bubble best n-1", lambda n: bubble_flag(range(n)), lambda n: n - 1, range(2, 60))
exact("01 bubble worst n(n-1)/2", lambda n: bubble_flag(range(n, 0, -1)), lambda n: n * (n - 1) // 2, range(2, 60))

# ---------------- chapter 02: constants in proofs ----------------
R = range(1, 300000)
ok(all(3*n*n + 10*n + 5 <= 18*n*n for n in R), "02 3n^2+10n+5 <= 18n^2, n>=1")
ok(all(3*n*n + 10*n + 5 <= 4*n*n for n in range(11, 300000)) and not (3*100 + 100 + 5 <= 400), "02 <= 4n^2 from n=11 (fails at 10)")
ok(all(0 <= 5*n**3 - 2*n*n + 7 <= 12*n**3 for n in R), "02 5n^3-2n^2+7")
ok(all(Fraction(n*n, 2) - 3*n >= Fraction(n*n, 4) for n in range(12, 300000)), "02 n^2/2-3n >= n^2/4 from 12")
ok(all(Fraction(n*n, 14) <= Fraction(n*n, 2) - 3*n <= Fraction(n*n, 2) for n in range(7, 300000)), "02 Θ(n^2) c1=1/14 n0=7")
ok(Fraction(49, 2) - 21 == Fraction(49, 14), "02 n=7 tight")
lf = 0.0; good = True
for n in range(1, 200000):
    lf += lg(n)
    if n >= 4 and lf < 0.25 * n * lg(n) - 1e-9:
        good = False
ok(good, "02 log2 n! >= n log2 n / 4 for n>=4")
ok(all(n*n <= 2*n*n - 5*n + 1 <= 3*n*n for n in range(5, 300000)), "02 2n^2-5n+1 c1=1 c2=3 n0=5")
ok(all(7*n <= 7*n + 3 <= 10*n for n in R), "02 7n+3")
ok(math.log2(65536) == 16 and lg(16) == 4 and lg(4) == 2 and lg(2) == 1, "02 log* 65536 = 4")

# ordering exercise (q 2.8): check adjacent pairs by log-ratio at huge n
def L(fname, ln):  # natural-log value of each function at n = e^ln (ln = ln n)
    l2 = ln / math.log(2)  # log2 n
    return {
        "1": 0.0, "loglog": math.log(math.log2(l2)), "ln": math.log(ln), "log^2": 2 * math.log(l2),
        "2^sqrt(2log)": math.sqrt(2 * l2) * math.log(2), "sqrt": ln / 2, "n": ln, "nlogn": ln + math.log(l2),
        "n^2": 2 * ln, "n^loglog": ln * math.log2(l2), "2^n": math.exp(ln) * math.log(2),
        "n2^n": ln + math.exp(ln) * math.log(2), "3^n": math.exp(ln) * math.log(3),
    }[fname]
order = ["1", "loglog", "ln", "log^2", "2^sqrt(2log)", "sqrt", "n", "nlogn", "n^2", "n^loglog", "2^n"]
for n in (100, 200, 400):  # the exponential tail, compared exactly with integers
    ok(2**n < n * 2**n < 3**n < math.factorial(n), "02 ordering 2^n < n2^n < 3^n < n! at n=%d" % n)
for ln in (200.0, 400.0):  # n = e^200, e^400
    vals = [L(f, ln) for f in order]
    ok(all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)), "02 ordering at n=e^%d" % ln)

# ---------------- chapter 03 ----------------
exact("03 ΣΣ j = n(n+1)(n+2)/6", lambda n: sum(j for i in range(1, n + 1) for j in range(1, i + 1)), lambda n: n*(n+1)*(n+2)//6, range(1, 60))
exact("03 Σ i/2^i", lambda n: sum(Fraction(i, 2**i) for i in range(1, n + 1)), lambda n: 2 - Fraction(n + 2, 2**n), range(1, 60))
exact("03 Σ i 2^i", lambda n: sum(i * 2**i for i in range(1, n + 1)), lambda n: (n - 1) * 2**(n + 1) + 2, range(1, 60))
exact("03 telescoping", lambda n: sum(Fraction(1, i*(i+1)) for i in range(1, n + 1)), lambda n: 1 - Fraction(1, n + 1), range(1, 60))
exact("03 Σ(2i+3) = n^2+4n", lambda n: sum(2*i + 3 for i in range(1, n + 1)), lambda n: n*n + 4*n, range(1, 60))
ok(all(math.log(n + 1) <= sum(1/i for i in range(1, n + 1)) <= 1 + math.log(n) for n in range(1, 3000)), "03 H_n bounds")
ok(all(n**4/4 <= sum(i**3 for i in range(1, n+1)) <= ((n+1)**4 - 1)/4 for n in range(1, 400)), "03 Σ i^3 integral bounds")
theta("03 Σ log2(n/i) = Θ(n)", lambda n: sum(lg(n / i) for i in range(1, n + 1)), lambda n: n, band=1.02)
theta("03 Σ floor(n/i) = Θ(n log n)", lambda n: sum(n // i for i in range(1, n + 1)), lambda n: n * lg(n), band=1.2)
def sqrt_count(e):  # exponent e of 2^e; each square root halves it, stop at 2^1
    c = 0
    while e > 1:
        e //= 2; c += 1
    return c
ok(sqrt_count(64) == 6, "03 sqrt 2^64 -> 2 takes 6 steps")
def halvings(n):
    c = 0
    while n > 1:
        n //= 2; c += 1
    return c
exact("03 halvings floor(log2 n)", halvings, lambda n: n.bit_length() - 1, range(1, 5000))
ks = [k for k in range(1, 15)]
exact("03 Σ_{i=1}^{log n} i 2^i", lambda k: sum(i * 2**i for i in range(1, k + 1)), lambda k: (k - 1) * 2**(k + 1) + 2, ks)

# ---------------- chapter 04 ----------------
def count(gen):
    c = 0
    for _ in gen:
        c += 1
    return c

def mul_loop(n, start, step):  # for (i = start; i < n; i *= step)
    i = start
    while i < n:
        yield i
        i *= step
exact("04 i*=2 < n: ceil(log2 n)", lambda n: count(mul_loop(n, 1, 2)), lambda n: math.ceil(lg(n)), range(2, 5000))
def div_loop(n):
    i = n
    while i > 0:
        yield i
        i //= 2
exact("04 i/=2: floor(log2 n)+1", lambda n: count(div_loop(n)), lambda n: n.bit_length(), range(1, 5000))
exact("04 i*i<=n: floor(sqrt n)", lambda n: count(i for i in range(1, n + 1) if i * i <= n), lambda n: math.isqrt(n), range(1, 3000))
def sq_loop(n):  # for (i = 2; i <= n; i = i*i)
    i = 2
    while i <= n:
        yield i
        i = i * i
exact("04 i=i*i <= n: floor(lglg n)+1", lambda n: count(sq_loop(n)), lambda n: ((n.bit_length() - 1).bit_length() - 1) + 1, list(range(2, 3000)) + [2**64, 2**64 - 1, 2**65])
exact("04 q n=100 i*=2 <= n -> 7", lambda n: count(i for i in (2**k for k in range(20)) if i <= n), lambda n: 7, [100])
exact("04 q3 if j>=i", lambda n: sum(1 for i in range(1, n+1) for j in range(1, n+1) if j >= i), lambda n: n*(n+1)//2, range(1, 50))
exact("04 triple i<j<k = C(n,3)", lambda n: sum(1 for i in range(n) for j in range(i+1, n) for k in range(j+1, n)), lambda n: math.comb(n, 3), range(1, 30))
exact("04 triple k<=j<=i = n(n+1)(n+2)/6", lambda n: sum(1 for i in range(1, n+1) for j in range(1, i+1) for k in range(1, j+1)), lambda n: n*(n+1)*(n+2)//6, range(1, 30))
def halving_inner(n):
    c, i = 0, n
    while i > 0:
        c += i; i //= 2
    return c
ok(all(n <= halving_inner(n) < 2 * n for n in range(1, 20000)), "04 n + n/2 + ... in [n, 2n)")
def doubling_inner(n):
    c, i = 0, 1
    while i <= n:
        c += i; i *= 2
    return c
ok(all(doubling_inner(n) < 2 * n for n in range(1, 20000)), "04 1+2+4+..<=n  < 2n")
theta("04 j=i; j>0; j/=2 nested = Θ(n log n)", lambda n: sum(i.bit_length() for i in range(1, n + 1)), lambda n: n * lg(n), band=1.15)
def jump(n):
    return sum((n - 1) // i + 1 for i in range(1, n + 1))  # j = 1, 1+i, ... <= n  -> ceil(n/i)
exact("04 j+=i from 1: Σ ceil(n/i)", jump, lambda n: sum(-(-n // i) for i in range(1, n + 1)), range(1, 300))
ok(all(n * sum(1/i for i in range(1, n+1)) - 1e-9 <= jump(n) <= n * sum(1/i for i in range(1, n+1)) + n for n in range(1, 2000)), "04 Σ ceil(n/i) in [nH, nH+n]")
def while_s(n):  # i=1,s=1; while(s<=n){i++; s+=i}
    i, s, c = 1, 1, 0
    while s <= n:
        i += 1; s += i; c += 1
    return c
theta("04 while s<=n = Θ(sqrt n)", while_s, lambda n: math.sqrt(2 * n), band=1.05)
def two_var(n):
    i, j, c = n, 0, 0
    while i > j:
        i -= 1; j += 1; c += 1
    return c
exact("04 i--, j++ : ceil(n/2)", two_var, lambda n: (n + 1) // 2, range(1, 500))
def two_var2(n):
    i, j, c = n, 0, 0
    while i > j:
        i //= 2; j += 1; c += 1
    return c
theta("04 i/=2, j++ : Θ(log n)", two_var2, lambda n: lg(n), band=1.25)
def harm_log(n):
    c = 0
    for i in range(1, n + 1):
        for j in range(i, n + 1, i):
            k = 1
            while k < j:
                c += 1; k *= 2
    return c
theta("04 harmonic + log = Θ(n log^2 n)", harm_log, lambda n: n * lg(n) ** 2, ns=[2**k for k in range(8, 16)], band=1.35)
theta("04 Σ i^2 * log = Θ(n^3 log n)", lambda n: (n*(n+1)*(2*n+1)//6) * n.bit_length(), lambda n: n**3 * lg(n), band=1.3)

# ---------------- chapter 05 ----------------
def rec(f, base):
    @lru_cache(None)
    def T(n):
        return base(n) if base(n) is not None else f(T, n)
    return T
T = rec(lambda T, n: T(n - 1) + 2*n - 1, lambda n: 1 if n == 1 else None)
exact("05 T(n-1)+2n-1 = n^2", T, lambda n: n * n, range(1, 400))
T = rec(lambda T, n: 3 * T(n // 3) + n, lambda n: 1 if n == 1 else None)
exact("05 3T(n/3)+n = n + n log3 n", lambda k: T(3**k), lambda k: 3**k + 3**k * k, range(0, 15))
T = rec(lambda T, n: 2 * T(n // 4) + n, lambda n: 1 if n == 1 else None)
exact("05 2T(n/4)+n = 2n - sqrt n", lambda k: T(4**k), lambda k: 2 * 4**k - 2**k, range(0, 12))
T = rec(lambda T, n: 4 * T(n // 2) + n, lambda n: 1 if n == 1 else None)
exact("05 4T(n/2)+n = 2n^2 - n", lambda k: T(2**k), lambda k: 2 * 4**k - 2**k, range(0, 20))
T = rec(lambda T, n: 2 * T(n - 1) + 1, lambda n: 1 if n == 1 else None)
exact("05 hanoi 2^n - 1", T, lambda n: 2**n - 1, range(1, 200))
T = rec(lambda T, n: 2 * T(n // 2) + n, lambda n: 1 if n == 1 else None)
exact("05 merge n lg n + n", lambda k: T(2**k), lambda k: k * 2**k + 2**k, range(0, 25))
ok(all(T(n) <= 2 * n * lg(n) + 1e-9 for n in range(2, 100000)), "05 floor merge T(n) <= 2 n lg n for n >= 2 (c=2)")
T = rec(lambda T, n: T(n // 2) + n, lambda n: 1 if n == 1 else None)
exact("05 T(n/2)+n = 2n-1", lambda k: T(2**k), lambda k: 2 * 2**k - 1, range(0, 25))
T = rec(lambda T, n: 2 * T(n // 2) + 1, lambda n: 1 if n == 1 else None)
exact("05 2T(n/2)+1 = 2n-1", lambda k: T(2**k), lambda k: 2 * 2**k - 1, range(0, 25))
T = rec(lambda T, n: T(n - 1) + n, lambda n: 1 if n == 1 else None)
exact("05 T(n-1)+n = n(n+1)/2", T, lambda n: n * (n + 1) // 2, range(1, 400))
ok(all(T(n) <= n * n for n in range(1, 400)), "05 T(n-1)+n <= n^2 (c=1)")
C = rec(lambda C, n: 3 * C(n // 2) + 1, lambda n: 1 if n <= 1 else None)
exact("05 calls 3C(n/2)+1", lambda k: C(2**k), lambda k: (3**(k + 1) - 1) // 2, range(0, 20))
fibs = [0, 1]
for _ in range(200):
    fibs.append(fibs[-1] + fibs[-2])
Tf = rec(lambda T, n: T(n - 1) + T(n - 2) + 1, lambda n: 1 if n <= 1 else None)
exact("05 fib calls 2F(n+1)-1", Tf, lambda n: 2 * fibs[n + 1] - 1, range(0, 150))
T = rec(lambda T, n: 2 * T(n - 2) + 1, lambda n: 1 if n <= 1 else None)
exact("05 2T(n-2)+1 = 2^(floor(n/2)+1)-1", T, lambda n: 2**(n // 2 + 1) - 1, range(0, 200))
T = rec(lambda T, n: 2 * T(n // 2) + n * (n.bit_length() - 1), lambda n: 1 if n == 1 else None)
exact("05 2T(n/2)+n lg n = n k(k+1)/2 + n", lambda k: T(2**k), lambda k: 2**k * k * (k + 1) // 2 + 2**k, range(0, 25))
def memo_calls(n):
    memo, calls = {}, [0]
    def f(m):
        calls[0] += 1
        if m <= 1:
            return m
        if m in memo:
            return memo[m]
        memo[m] = f(m - 1) + f(m - 2)
        return memo[m]
    f(n)
    return calls[0]
ok(all(memo_calls(n) <= 2 * (n + 1) + 1 for n in range(0, 500)), "05 memo fib calls <= 2(n+1)+1")

# ---------------- chapter 06 ----------------
T = rec(lambda T, n: 2 * T(n - 1) + n, lambda n: 0 if n == 0 else None)
exact("06 2T(n-1)+n = 2^(n+1)-n-2", T, lambda n: 2**(n + 1) - n - 2, range(0, 200))
T = rec(lambda T, n: 3 * T(n - 1) + 1, lambda n: 0 if n == 0 else None)
exact("06 3T(n-1)+1 = (3^n-1)/2", T, lambda n: (3**n - 1) // 2, range(0, 200))
T = rec(lambda T, n: T(n - 1) + 2 * T(n - 2), lambda n: {0: 2, 1: 1}.get(n))
exact("06 char eq 2^n + (-1)^n", T, lambda n: 2**n + (-1)**n, range(0, 200))
T = rec(lambda T, n: 5 * T(n - 1) - 6 * T(n - 2), lambda n: {0: 0, 1: 1}.get(n))
exact("06 char eq 3^n - 2^n", T, lambda n: 3**n - 2**n, range(0, 200))
def gap(k):  # T(n)=2T(n/2)+n/lg n on n=2^k with T(1)=1, T(2)=2T(1)+2
    @lru_cache(None)
    def S(j):  # T(2^j)
        if j == 0:
            return 1.0
        return 2 * S(j - 1) + 2**j / j
    return S(k)
theta("06 2T(n/2)+n/lg n = Θ(n lglg n)", lambda n: gap(int(lg(n))), lambda n: n * lg(lg(n)),
      ns=[2**k for k in (16, 32, 64, 128, 256, 512)], band=1.6)
T = rec(lambda T, n: T(n // 3) + T(2 * n // 3) + n, lambda n: 1 if n <= 2 else None)
theta("06 T(n/3)+T(2n/3)+n = Θ(n log n)", T, lambda n: n * lg(n), band=1.2)
T = rec(lambda T, n: T(n // 2) + T(n // 4) + n, lambda n: 1 if n <= 1 else None)
theta("06 T(n/2)+T(n/4)+n = Θ(n)", T, lambda n: n, band=1.1)
ok(all(T(n) <= 4 * n for n in range(1, 300000)), "06 T(n/2)+T(n/4)+n <= 4n")
T = rec(lambda T, n: T(n // 5) + T(7 * n // 10) + n, lambda n: 1 if n <= 4 else None)
ok(all(T(n) <= 10 * n for n in range(1, 300000)) and T(2**24) <= 10 * 2**24, "06 T(n/5)+T(7n/10)+n <= 10n (ratio still rising toward 10)")
print("  ok  06 T(n/5)+T(7n/10)+n / n at 2^10, 2^20, 2^30: %.2f %.2f %.2f" % (T(2**10) / 2**10, T(2**20) / 2**20, T(2**30) / 2**30))
T = rec(lambda T, n: T(n // 4) + T(3 * n // 4) + n, lambda n: 1 if n <= 3 else None)
theta("06 T(n/4)+T(3n/4)+n = Θ(n log n)", T, lambda n: n * lg(n), band=1.25)
T = rec(lambda T, n: 3 * T(n // 2) + n, lambda n: 1 if n <= 1 else None)
theta("06 3T(n/2)+n = Θ(n^lg3)", lambda n: T(n), lambda n: n ** lg(3), band=1.05)
T = rec(lambda T, n: 2 * T(n // 4) + math.isqrt(n), lambda n: 1 if n <= 1 else None)
theta("06 2T(n/4)+sqrt n = Θ(sqrt n log n)", lambda k: T(k), lambda n: math.sqrt(n) * lg(n), ns=[4**k for k in range(6, 15)], band=1.3)
def sqrt_rec(n, a, f):  # T(n) = a T(sqrt n) + f(n), T(n)=1 for n<=2, on n = 2^(2^k)
    if n <= 2:
        return 1
    return a * sqrt_rec(math.isqrt(n), a, f) + f(n)
exact("06 T(sqrt n)+1 = lglg n on n=2^2^k", lambda k: sqrt_rec(2**(2**k), 1, lambda m: 1), lambda k: k + 1, range(0, 12))
theta("06 2T(sqrt n)+1 = Θ(log n)", lambda n: sqrt_rec(n, 2, lambda m: 1), lambda n: lg(n), ns=[2**(2**k) for k in range(3, 11)], band=1.2)
theta("06 2T(sqrt n)+lg n = Θ(lg n lglg n)", lambda n: sqrt_rec(n, 2, lambda m: m.bit_length() - 1), lambda n: lg(n) * lg(lg(n)), ns=[2**(2**k) for k in range(3, 11)], band=1.4)

# ---------------- chapter 07 ----------------
def counter_flips(n):
    v, flips = 0, 0
    for _ in range(n):
        flips += bin(v ^ (v + 1)).count("1"); v += 1
    return flips
ok(counter_flips(8) == 15, "07 counter 8 increments = 15 flips")
ok(all(counter_flips(n) < 2 * n for n in range(1, 3000)), "07 counter flips < 2n")
def doubling_copies(n, factor=2):
    cap, size, copies = 1, 0, 0
    for _ in range(n):
        if size == cap:
            copies += size; cap *= factor
        size += 1
    return copies
ok(doubling_copies(17) == 31, "07 17 pushes copy 31")
ok(all(doubling_copies(n) + n <= 3 * n for n in range(1, 5000)), "07 doubling total <= 3n")
ok(all(doubling_copies(n, 3) + n < 2.5 * n for n in range(1, 5000)), "07 tripling total < 2.5n")
def potential_ok(n):
    cap, num = 0, 0
    for _ in range(n):
        phi0 = 2 * num - cap
        if num == cap:
            c = num + 1; cap = max(1, 2 * cap)
        else:
            c = 1
        num += 1
        if c + (2 * num - cap) - phi0 > 3 or 2 * num - cap < 0:
            return False
    return True
ok(potential_ok(5000), "07 dynamic array potential: every ĉ <= 3, Φ >= 0")
def queue2(ops):
    inn, out, cost = [], [], 0
    for op in ops:
        if op == "e":
            inn.append(1); cost += 1
        elif inn or out:
            if not out:
                while inn:
                    out.append(inn.pop()); cost += 2
            out.pop(); cost += 1
    return cost
random.seed(7)
ok(all(queue2(ops) <= 3 * len(ops) for ops in ([random.choice("eed") for _ in range(500)] for _ in range(200))), "07 two-stack queue <= 3 per op")

# ---------------- chapter 08 ----------------
N = {0: 1, 1: 2}
for h in range(2, 30):
    N[h] = N[h - 1] + N[h - 2] + 1
ok(N[5] == 20 and N[4] == 12 and all(N[h] == fibs[h + 3] - 1 for h in range(30)), "08 AVL N(h) = F(h+3)-1, N(5)=20")
ok(all(h <= 1.4405 * lg(N[h] + 1) for h in range(30)), "08 AVL h <= 1.44 lg(n+1)")
ok(sum(1 for i in range(100) if 2 * i + 1 >= 100) == 50 and int(lg(100)) == 6, "08 heap 100 nodes: 50 leaves, height 6")
def build_heap_swaps(a):
    a = list(a); n = len(a); s = 0
    for i in range(n // 2 - 1, -1, -1):
        j = i
        while 2 * j + 1 < n:
            c = 2 * j + 1
            if c + 1 < n and a[c + 1] < a[c]:
                c += 1
            if a[c] < a[j]:
                a[c], a[j] = a[j], a[c]; s += 1; j = c
            else:
                break
    return s
ok(all(build_heap_swaps(range(n, 0, -1)) <= n for n in range(1, 3000)), "08 build-heap sift-down steps <= n (decreasing input)")
def push_steps(seq):
    a, s = [], 0
    for x in seq:
        a.append(x); j = len(a) - 1
        while j > 0 and a[(j - 1) // 2] > a[j]:
            a[(j - 1) // 2], a[j] = a[j], a[(j - 1) // 2]; j = (j - 1) // 2; s += 1
    return s
exact("08 push decreasing: Σ floor(lg i)", lambda n: push_steps(range(n, 0, -1)), lambda n: sum(int(math.floor(lg(i))) for i in range(1, n + 1)), range(1, 400))

# ---------------- chapter 09 ----------------
a = [3, 1, 4, 1, 5, 9, 2, 6]
ok(sum(1 for i in range(8) for j in range(i + 1, 8) if a[i] > a[j]) == 8, "09 inversions = 8")
ok(math.ceil(lg(720)) == 10 and math.ceil(lg(120)) == 7 and math.ceil(lg(24)) == 5, "09 sorting lower bounds 6->10, 5->7, 4->5")
W = rec(lambda W, n: W((n + 1) // 2) + W(n // 2) + n - 1, lambda n: 0 if n <= 1 else None)
exact("09 merge sort worst comparisons", W, lambda n: n * math.ceil(lg(n)) - 2**math.ceil(lg(n)) + 1 if n > 1 else 0, range(1, 3000))
@lru_cache(None)
def QC(n):  # expected comparisons of randomized quicksort: n-1 + (2/n) Σ QC(k)
    if n <= 1:
        return Fraction(0)
    return n - 1 + Fraction(2, n) * sum(QC(k) for k in range(n))
exact("09 quicksort E[comparisons] = 2(n+1)H_n - 4n", QC, lambda n: 2 * (n + 1) * sum(Fraction(1, i) for i in range(1, n + 1)) - 4 * n, range(1, 120))
ok(Fraction(2, 11) == Fraction(2, 20 - 10 + 1), "09 Pr[10 vs 20] = 2/11")

# ---------------- chapter 11 ----------------
def c11_b1(n):
    c = 0
    for i in range(n, 0, -1):
        j = i
        while j <= n:
            c += 1; j *= 2
    return c
theta("11 j=i; j<=n; j*=2 over i = Θ(n)", c11_b1, lambda n: n, band=1.05)
theta("11 Σ floor(sqrt i) = Θ(n^1.5)", lambda n: sum(math.isqrt(i) for i in range(1, n + 1)), lambda n: n ** 1.5, band=1.05)
def c11_ab(n):
    a = b = n; c = 0
    while a > 0:
        c += 1
        if b > 0:
            b //= 2
        else:
            a -= 1; b = a
    return c
exact("11 a,b loop = Σ (floor lg a + 2)", c11_ab, lambda n: sum(a.bit_length() + 1 for a in range(1, n + 1)), range(1, 300))
T = rec(lambda T, n: 2 * T(n // 2) + n * n, lambda n: 1 if n == 1 else None)
exact("11 2T(n/2)+n^2 = 2n^2-n", lambda k: T(2**k), lambda k: 2 * 4**k - 2**k, range(0, 20))
T = rec(lambda T, n: T(n // 2) + T(n // 4) + n, lambda n: 1 if n <= 1 else None)
ok(all(T(n) <= 4 * n for n in range(1, 200000)), "11 T(n/2)+T(n/4)+n <= 4n")
ok(all(Fraction(n**3, 1000) - 100 * n * n >= Fraction(n**3, 2000) for n in (200000, 200001, 10**6, 10**7)) and
   not (Fraction(199999**3, 1000) - 100 * 199999**2 >= Fraction(199999**3, 2000)), "11 Ω proof n0 = 200000 (tight)")
T = rec(lambda T, n: T(n // 2) + n.bit_length(), lambda n: 1 if n <= 1 else None)
theta("11 T(n/2)+log n = Θ(log^2 n)", T, lambda n: lg(n) ** 2, ns=[2**k for k in range(20, 200, 20)], band=1.25)
T = rec(lambda T, n: 2 * T(n - 1) + n * n, lambda n: 0 if n == 0 else None)
theta("11 2T(n-1)+n^2 = Θ(2^n)", T, lambda n: 2.0 ** n, ns=list(range(20, 200, 20)), band=1.05)
T = rec(lambda T, n: T(n // 2) + T(n // 3) + T(n // 6) + n, lambda n: 1 if n <= 1 else None)
theta("11 T(n/2)+T(n/3)+T(n/6)+n = Θ(n log n)", T, lambda n: n * lg(n), band=1.3)
ok(all(sum(1 for i in range(1, n + 1) if (i & (i - 1)) == 0) * 0 + sum(i if (i & (i - 1)) == 0 else 1 for i in range(1, n + 1)) < 3 * n for n in range(1, 5000)), "11 power-of-two costs < 3n")

print("\n%d checks passed, %d failed" % (passed, fails))
sys.exit(1 if fails else 0)
