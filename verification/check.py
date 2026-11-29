#!/usr/bin/env python3
"""Numerical check (the lab's guide, 29 Nov 2026) of Lerch's formula in the form (3) of Sondow's paper and of its
consequence for A007540, for every odd prime p below the bound given as argument (default 3000):
    S(p) = 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1)  is congruent to  p + (p-1)!  modulo p^2,
so S(p) is congruent to p - 1 modulo p^2 exactly when (p-1)! is congruent to -1 modulo p^2 (p is a Wilson prime).
A finite check is a control, not a proof; the proof is Lerch's (1905), see proof.md."""
import sys
bound = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
sieve = bytearray([1]) * (bound + 1); sieve[0:2] = b'\0\0'
for i in range(2, int(bound ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
hits = []; wilson = []; n = 0
for p in range(3, bound + 1):
    if not sieve[p]: continue
    m = p * p
    S = sum(pow(a, p - 1, m) for a in range(1, p)) % m
    f = 1
    for a in range(2, p): f = f * a % m
    assert S == (p + f) % m, p                      # Lerch's formula, form (3)
    if S == p - 1: hits.append(p)
    if (f + 1) % m == 0: wilson.append(p)
    n += 1
assert hits == wilson
print(f"odd primes below {bound}: {n}; Lerch's formula (3) holds for each")
print("primes with S(p) = p - 1 (mod p^2):", hits)
print("Wilson primes found directly:      ", wilson)
print("PASS")
