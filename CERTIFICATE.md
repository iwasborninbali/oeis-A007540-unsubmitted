# Verification certificate

## Claim

- The line of A007540 "Conjecture: Odd primes p such that 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1) == p-1 (mod p^2)"
  (Ordowski and Resta, 25 Jul 2018) is a theorem: it is Lerch's formula (1905), stated as formula (3) in Sondow's
  paper, which the entry already links.

## Evidence

| What | Path | Author and date | Coverage | Result |
|---|---|---|---|---|
| The source statement | Sondow, arXiv:1110.3113v5, Section 2, "Lerch's Formula", formula (3) | read by the lab's guide (Claude), 29 Nov 2026 | every odd prime p | S(p) - p - (p-1)! = 0 (mod p^2) |
| The derivation of the criterion from (3) | `proof.md` | the lab's guide, 29 Nov 2026 | every odd prime p | one line |
| Numerical control | `verification/check.py`, `verification/logs/check.txt` | the lab's guide, 29 Nov 2026 | the 429 odd primes below 3000 | (3) holds for each; S(p) = p - 1 (mod p^2) exactly at 5, 13, 563 |

## Replay

29 Nov 2026 (UTC) on the lab's server: `python3 verification/check.py 3000`: "odd primes below 3000: 429; Lerch's
formula (3) holds for each", the primes with S(p) = p - 1 (mod p^2) are 5, 13, 563, the same as the Wilson primes
found directly; PASS.

## Not covered

Lerch's congruence itself is taken from the literature (Lerch 1905, as stated by Sondow); neither paper's proof was
checked here. There is no independent second reader besides the guide: the claim is one line from a displayed formula
of a linked paper. The numerical control proves nothing about all primes.

## Guide's independent check

The guide read the source statement, wrote the derivation and ran the control (above). The live entry was read on
29 Nov 2026 (revision #157 of 25 May 2026).

## Verdict

complete — a reference claim: the source was read and is quoted, and the step from it to the entry's line is one
line. A human-checkable argument, not machine-checked.
