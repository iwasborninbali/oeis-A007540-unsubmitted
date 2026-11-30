# OEIS A007540: the power-sum criterion for Wilson primes is Lerch's formula (not yet submitted)

<!-- oeis-status:begin -->
**OEIS status: not submitted** (lab registry, 30 Nov 2026).

- [A007540](https://oeis.org/A007540), the Ordowski-Resta power-sum line is Lerch's formula (1905), stated in Sondow's linked paper: **not-for-oeis** (2026-11-29: 29 Nov 2026: literature search (LITERATURE-SEARCH.md), verdict known-present: Lerch's congruence (1905) is stated as a theorem in A197632 and A308963 and proved in A197630; A007540's line is a stale label. Nothing is submitted). Certificate: complete.

Rules and the full registry: [athanor-oeis](https://github.com/iwasborninbali/athanor-oeis/blob/main/REGISTRY.md).
<!-- oeis-status:end -->

## Outcome of the literature search (29 Nov 2026)

**Nothing is submitted from this repository.** The search found that the OEIS already states the congruence as a theorem
(A197632, A308963) and proves it (A197630); see [PRIOR-ART.md](PRIOR-ART.md). The repository stays as the record of the check.

## Definition

A007540 lists the Wilson primes: primes p with (p-1)! == -1 (mod p^2). The known terms are 5, 13, 563.

## Terms / result

No terms change. The live [A007540](https://oeis.org/A007540), read 2026-11-29 (revision #157), has the line
"Conjecture: Odd primes p such that 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1) == p-1 (mod p^2). - Thomas Ordowski and
Giovanni Resta, Jul 25 2018". This is a theorem: for every odd prime p,
1^(p-1) + ... + (p-1)^(p-1) == p + (p-1)! (mod p^2) (Lerch, 1905), so the sum is p - 1 modulo p^2 exactly when p is a
Wilson prime.

## How it was obtained

Lerch's formula is stated as formula (3) in Jonathan Sondow, *Lerch Quotients, Lerch Primes, Fermat-Wilson Quotients,
and the Wieferich-non-Wilson Primes 2, 3, 14771* ([arXiv:1110.3113](https://arxiv.org/abs/1110.3113);
[doi:10.1007/978-1-4939-1601-6_17](https://doi.org/10.1007/978-1-4939-1601-6_17)), a paper the entry already links.
The step from it to the entry's line is in [proof.md](proof.md).

## Verification

The source statement was read; the derivation is one line; a program checks the formula and the criterion for the
429 odd primes below 3000 (the sum is p - 1 modulo p^2 exactly at 5, 13, 563). See [CERTIFICATE.md](CERTIFICATE.md).

## Prior art and credit

The mathematics is Lerch's (1905), in Sondow's presentation. Nothing new is claimed. See [PRIOR-ART.md](PRIOR-ART.md).

## Reproduce

`python3 verification/check.py 3000` (a few seconds). No paper is bundled.

## Provenance

Lab registry record `A007540-reference` (idea of 12 Nov 2026 from the conjecture checks of `athanor-oeis`); written
and checked by the lab's guide on 29 Nov 2026.

## Author, licence

Aleksei Kudriashov (ORCID 0009-0006-8885-5338), Athanor lab, with AI assistance (Claude Code as the lab's guide).
Code: MIT; data and text: CC BY 4.0 (see LICENSE.md).
