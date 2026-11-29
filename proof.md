# The power-sum criterion for Wilson primes is Lerch's formula

Written by the lab's guide on 29 Nov 2026. Nothing here is new: the statement is Lerch's theorem of 1905.

**Statement.** For an odd prime p, put S(p) = 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1). Then
S(p) = p - 1 (mod p^2) if and only if p is a Wilson prime, that is, (p-1)! = -1 (mod p^2).

**Proof.** Lerch's formula, in the form (3) of Sondow's paper (Section 2): for every odd prime p,

    S(p) - p - (p-1)! = 0 (mod p^2).

So S(p) = p + (p-1)! (mod p^2), and S(p) = p - 1 (mod p^2) holds exactly when (p-1)! = -1 (mod p^2). QED

**Where the formula comes from** (as Sondow recalls it). With the Fermat quotient q_p(a) = (a^(p-1) - 1)/p and the
Wilson quotient w_p = ((p-1)! + 1)/p, Lerch proved in 1905 that q_p(1) + ... + q_p(p-1) = w_p (mod p). Since
a^(p-1) = 1 + p q_p(a), summing over a gives S(p) = (p - 1) + p (q_p(1) + ... + q_p(p-1)) = (p - 1) + p w_p
= p + (p-1)! (mod p^2), which is (3). The guide did not re-derive Lerch's congruence itself; Sondow sketches it from
Eisenstein's relation q_p(ab) = q_p(a) + q_p(b) (mod p) and refers to Lerch's paper.

**In the entry.** A007540 has the line "Conjecture: Odd primes p such that 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1) ==
p-1 (mod p^2). - Thomas Ordowski and Giovanni Resta, Jul 25 2018". By the above this is a theorem, and its source,
Sondow's paper with Lerch's formula, is already among the entry's links.
