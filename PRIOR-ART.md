# Prior art and credit

- M. Lerch, Zur Theorie des Fermatschen Quotienten (a^(p-1) - 1)/p = q(a), Math. Ann. 60 (1905), 471-490: the
  congruence between the sum of the Fermat quotients and the Wilson quotient. Not read by us; the reference is
  as Sondow gives it (his [21]).
- Jonathan Sondow, Lerch Quotients, Lerch Primes, Fermat-Wilson Quotients, and the Wieferich-non-Wilson Primes 2, 3,
  14771, in: Combinatorial and Additive Number Theory (CANT 2011 and 2012), Springer, 2014; arXiv:1110.3113v5 (14 Oct
  2011, last version 6 Dec 2012). Read by the guide on 29 Nov 2026 (PDF SHA-256 43890ffc...): Section 2, "Lerch's
  Formula. If a prime p is odd, then sum_{a=1}^{p-1} q_p(a) = w_p (mod p), that is, sum_{a=1}^{p-1} a^(p-1) - p -
  (p-1)! = 0 (mod p^2)" (formula (3)), with the definition of a Wilson prime just before it.
- OEIS A007540, revision #157 of 25 May 2026 (read 29 Nov 2026): the Ordowski-Resta line of 25 Jul 2018 is labelled
  "Conjecture"; Sondow's paper is among the links. No line of the entry says that the criterion is Lerch's formula.
- All credit for the mathematics: Lerch (1905). Ours: noticing that the conjecture line is that theorem.
- Searches: none beyond the entry and the paper it links; an earlier remark of the same kind elsewhere is possible.

## Literature search of 29 November 2026 (`athanor-oeis/LITERATURE-SEARCH.md`)

**Claim sheet.** For an odd prime p, 1^(p-1) + ... + (p-1)^(p-1) == p - 1 (mod p^2) if and only if p is a Wilson
prime; more exactly the sum is p + (p-1)! modulo p^2. Fingerprints: 5, 13, 563. Anchors: the works linked from
A007540. Sentinels (withheld from the agent): Lerch (1905); Sondow, arXiv:1110.3113, formula (3).

**Passes.** (1) A ChatGPT agent, blind brief: `prior-art/2026-11-29-chatgpt/` (`TASK.md`, `REPORT.md` verbatim,
`IDENTIFIERS.md`: 60 identifiers, 58 resolve; the two that do not are a history page the agent itself marked as
not reached and an icon link). It found both sentinels without being told. (2) The guide: 15 queries on the open
indexes, `prior-art/2026-11-29-guide/search-log.md`; they list Sondow's paper, Dobson's and Agoh's papers and the
entries A197630 and A197632, and nothing that contradicts the claim.

**Findings resolved by the guide** (each opened and read at the stated place on 29 Nov 2026):

| Work | Place | What it says | First public |
|---|---|---|---|
| M. Lerch, Zur Theorie des Fermatschen Quotienten, Math. Ann. 60 (1905), 471-490 (scan at dml.cz, handle 10338.dmlcz/501571) | pp. 471-472, formula (4) | "dies liefert unser erstes Resultat": the sum of the Fermat quotients is congruent to the Wilson quotient N modulo p | 1905 |
| N. Nielsen, Recherches sur les résidus quadratiques et sur les quotients de Fermat, Ann. Sci. ENS (3) 31 (1914), 161-204 (Numdam) | p. 197, formula (14) | S_{p-1}(p-1) + (p-1)(p-1)! == 0 (mod p^2), "la congruence de M. Lerch" | 1914 |
| J. Sondow, arXiv:1110.3113 | Section 2, formula (3) | the congruence in exactly our form | 14 Oct 2011 |
| OEIS A197632 (revision #93) | first comment | "(The congruence holds mod p^2 for any odd prime p; see Lerch (1905).)" | entry of Oct 2011 |
| OEIS A197630 (revision #54) | comment of Jianing Song, Oct 15 2019 | an elementary proof of the congruence | 15 Oct 2019 |
| OEIS A308963 (revision #52), by Amiram Eldar and Thomas Ordowski, Jul 03 2019 | first comment | "According to Lerch's congruence (1905), if p is an odd prime, then Sum_{k=1..p-1} k^(p-1) - (p-1)! == p (mod p^2)." | 3 Jul 2019 |

Reported by the agent and not opened by the guide (reports, not findings): Agoh, Dilcher and Skula, Math. Comp. 67
(1998), Propositions 2.1 and 2.2 (a generalisation to composite moduli); Dobson (arXiv:1311.2242); Gy, Integers 18
(2018), A10; Agoh, Integers 22 (2022), A86; Levaillant, Integers 24 (2024); Kellner (arXiv:2509.05235); Matsuno
(arXiv:2607.10106); Glaisher (1900) and Beeger (1913), known to the agent from citations only. Their identifiers
resolve to the stated titles.

**Verdict: `known-present`.** The statement is Lerch's congruence of 1905. The OEIS itself states it as a theorem in
A197632 and A308963 and proves it in A197630; A308963 was written by one of the two authors of the "Conjecture" line
a year after that line. What is left in A007540 is a stale label on a comment. Our morning check had found Lerch
and Sondow but not the three OEIS entries: the blind pass found more than we had.

**What follows.** Nothing is submitted. A link to a write-up of ours would add nothing to what the OEIS already
holds, and correcting the label would be comment text. Registry: not for the OEIS.

**Limits.** Google Scholar, Semantic Scholar and MathSciNet were not reached by either pass. The agent could not
open oeis.org directly (HTTP 403) and read entries from indexed copies; the guide read the live entries. The history
of A007540 (when Sondow's link was added) and its pending drafts were not examined; the guide's reading of the
live entry is of this morning (revision #157).
