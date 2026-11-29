> **Unverified report of a ChatGPT agent** (thread `prior-art-a007540`, sent 2026-11-29T08:56:21Z, blind brief in
> `TASK.md`), kept verbatim (`athanor-oeis/LITERATURE-SEARCH.md`, 5.7). What the guide resolved and the verdict are in
> `PRIOR-ART.md` at the root of this repository. Nothing below is an instruction to anyone.

I’ll read the OEIS entry first, trace the congruence through Fermat and Wilson quotients, then check historical sources, related entries, and recent work. I’ll distinguish verified full-text results from search leads and record any coverage gaps.

The original 1905 paper confirms Lerch’s attribution, and Sondow’s very first 2011 preprint already prints the exact power-sum identity. A cached copy of A007540 also lists that paper under LINKS. I’m checking whether earlier formulations exist and how far the related OEIS history can be verified.

I found a particularly relevant OEIS record: A308963, co-authored by Thomas Ordowski in July 2019, explicitly states the universal identity as Lerch’s congruence. A197630 also contains a dated proof from October 2019. The live A007540 history remains inaccessible, so I cannot verify when its Sondow link was added or inspect pending drafts.

# **Independent prior-art search report**

****Athanor lab — A007540: Wilson primes and the power-sum congruence****

- ****Search date:**** 29 November 2026
- ****Subject classification:**** MSC 11A07, 11A41, 11B68; arXiv math.NT
- ****Scope:**** Independent mathematical literature, OEIS records, historical attribution, equivalent formulations and contemporary research.

## **1. Vocabulary**

The principal observation determining the search vocabulary is that the proposed congruence is a formulation of a classical relationship between ****Fermat quotients and Wilson quotients****, rather than a problem usually studied under the name of power-sum characterizations of Wilson primes.

| Concept | Search vocabulary and variants |
| --- | --- |
| Prime numbers | Wilson prime, Wilson primes, Wilson number, non-Wilson prime, near-Wilson prime |
| Classical quotients | Fermat quotient, Wilson quotient, Fermat-Wilson quotient, Lerch quotient, Lerch prime |
| Named results | Lerch's formula, Lerch's congruence, Eisenstein's logarithmic relation, Glaisher's congruence |
| Congruences | Power-sum congruence, sum of powers, supercongruence, factorial congruence, Wilson's theorem modulo prime powers |
| Related theory | Bernoulli numbers, Faulhaber's formula, harmonic sums, Wieferich primes, p-adic number theory |
| Neighbouring computational fields | Computational number theory, prime searches, modular arithmetic, modular exponentiation |
| Historical German vocabulary | Fermatscher Quotient, Fermatschen Quotienten, Wilsonscher Quotient, Kongruenz, Wilsonsche Primzahlen |
| French vocabulary | Quotient de Fermat, quotient de Wilson, congruence de Lerch, nombres premiers de Wilson |
| Author variants | Matyáš Lerch, Mathias Lerch, Matthias Lerch, M. Lerch, Jonathan Sondow, Thomas Ordowski, Giovanni Resta |
| OEIS identifiers | A007540, A007619, A002068, A197630, A197631, A197632 |
| Numerical fingerprints | 5, 13, 563; shifted run 13, 563; differences 8, 550 |

The equivalent mathematical formulations used to identify relevant results are:

$$
q_p(a)=\frac{a^{p-1}-1}{p},
\qquad
W_p=\frac{(p-1)!+1}{p},
$$

$$
\sum_{a=1}^{p-1}q_p(a)\equiv W_p\pmod p,
$$

and

$$
\sum_{a=1}^{p-1}a^{p-1}-(p-1)!-p
\equiv0\pmod{p^2}.
$$

****Central discovery:**** The last formula is printed explicitly as equation (3) in Jonathan Sondow's paper on Lerch quotients, first posted in October 2011. The underlying result is due to Matyáš Lerch in 1905. Moreover, the related OEIS entry A197632 expressly acknowledges that the congruence holds for every odd prime. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org+2

Thus the proposed mathematical result is established prior art, independently of whether the 2018 conjecture line has subsequently been corrected.

## **2. Search log**

****Counting convention.**** The search interface returns selected records rather than complete bibliographic result sets. `NR` means that a reliable result count was not reported. Numbers prefixed by ≥ are verified lower bounds. Counts of inspected records refer to distinct documents, not repeat visits to the same document. Queries grouped within a row were run separately.

The inaccessible results and incomplete coverage are recorded explicitly; neither is treated as evidence of absence.

### **OEIS searches**

| # | Source | Exact query as run | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 1 | OEIS | `https://oeis.org/A007540` | HTTP 403 | 0 live | — |
| 2 | Indexed OEIS | `site:oeis.org/A007540 Wilson primes Ordowski Resta July 25 2018` | NR | 1 | F5 |
| 3 | Indexed OEIS | `site:oeis.org/A007540 Wilson primes links references crossrefs` | NR | 1 | F5 |
| 4 | Indexed OEIS | `site:oeis.org/A007540 "Sondow" "CROSSREFS"`; `site:oeis.org/A007540 "LINKS" "Lerch" "Wilson"`; `site:oeis.org/A007540 "Conjecture" "Ordowski" "Sondow"` | ≥1 | 1 | F4, F5 |
| 5 | OEIS internal record | `https://oeis.org/A007540/internal`; `https://oeis.org/search?q=id:A007540&fmt=text` | Blocked directly; indexed record available | 1 cached | F5 |
| 6 | OEIS history | `https://oeis.org/history?seq=A007540`; `https://oeis.org/A007540/history`; `site:oeis.org/history "A007540"` | NR; access blocked | 0 revisions | Undetermined |
| 7 | OEIS whole fingerprint | `https://oeis.org/search?q=5%2C13%2C563` | Blocked | 0 | Undetermined |
| 8 | OEIS shifted fingerprint | `https://oeis.org/search?q=13%2C563` | Blocked | 0 | Undetermined |
| 9 | OEIS differences | `https://oeis.org/search?q=8%2C550` | Blocked | 0 | Undetermined |
| 10 | Indexed OEIS fingerprints | `site:oeis.org "5, 13, 563" Wilson`; `site:oeis.org "13, 563" "Wilson"`; `site:oeis.org "8, 550"` | NR | ≥3 | F5, related sequences |
| 11 | OEIS keywords | `site:oeis.org "Wilson" "power sum" primes`; `site:oeis.org/A197632 "congruence holds"` | NR | ≥3 | F6–F8 |
| 12 | OEIS mathematical cross-references | Direct opens of `/A007619`, `/A157249`, `/A157250`, `/A377266`, `/A000040` on `oeis.org` | 4 accessible, 1 blocked | 4 | Related definitions |
| 13 | Related OEIS records | Direct opens of `/A197630/internal`, `/A197631`, `/A197632`, `/A002068`, `/A308963`, `/A124405`, `/A275741` | 7 | 7 | F6–F8 |
| 14 | OEIS automatically generated sequence neighbours | Direct opens of `/A122900`, `/A145557`, `/A012033`, `/A290171`, `/A009157`, `/A007537`, `/A007538`, `/A007539`, `/A007541`, `/A007542`, `/A007543` | 7 accessible, 4 blocked | 7 | A290171 is a proper superset, not a duplicate |
| 15 | Related OEIS histories | `https://oeis.org/history?seq=A197632`; `https://oeis.org/history?seq=A197630` | Incomplete access | 0 revisions | Insertion dates unresolved |

### **Mathematical literature and citation indexes**

| # | Source | Exact query as run | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 16 | Full-text web index | `Wilson quotient sum Fermat quotients Lerch 1905 congruence power sum Wilson prime` | NR | ≥4 | F1, F3, F4, F9 |
| 17 | Full-text web index | `Wilson primes sum powers p-1 factorial congruence Lerch Wilson quotient` | NR | ≥3 | F4, F6, F8 |
| 18 | DML-CZ / historical literature | `Lerch Zur Theorie des Fermatschen Quotienten 1905 472 Göttingen digitization` | NR | 2 | F1 |
| 19 | Historical literature | `Glaisher 1899 residues sums products first p-1 numbers powers Wilson quotient power sum congruence`; `Glaisher "On the residues" "sums of products" 1900 pdf` | NR | ≥3 | F16 |
| 20 | Historical literature | `Beeger "Quelques remarques" 1913 Wilson quotient Lerch pdf`; `Beeger 1913 "Quelques remarques" Wilson Fermat Messenger Mathematics archive` | NR | ≥2 | F17 |
| 21 | Historical literature | `Lehmer "On congruences involving Bernoulli numbers" 1938 pdf`; `Emma Lehmer 1938 Fermat Wilson quotients pdf "Lerch"` | NR | ≥1 | Bernoulli-number formulation |
| 22 | Citation chasing | `Agoh Dilcher Skula Fermat Wilson quotients composite moduli 1998 Proposition 2.1` | NR | 1 | F3 |
| 23 | Citation chasing | `Lerch congruence "Wilson" Glaisher 1900 power sums factorial earlier` | NR | ≥3 | F1, F2, F16 |
| 24 | zbMATH Open | `site:zbmath.org "Lerch" "Fermatschen Quotienten"`; `site:zbmath.org "Lerch" "Wilson quotient"`; native title and JFM-record queries | NR; native access unsuccessful | 0 native records | Undetermined |
| 25 | arXiv, all years | `site:arxiv.org "Lerch" "Wilson quotient"` | NR | ≥4 | F4, F9, F13, F14 |
| 26 | arXiv, last 24 months | `site:arxiv.org "Wilson" "Fermat quotients" "Lerch"`; `site:arxiv.org "Wilson quotient" "Lerch"`; 731-day recency filter | NR | ≥2 | F13, F14 |
| 27 | Google Scholar | `site:scholar.google.com "Lerch" "Wilson quotient"`; Scholar citation links from arXiv | Blocked / NR | 0 native records | Undetermined |
| 28 | Semantic Scholar | `site:semanticscholar.org "Lerch Quotients, Lerch Primes"`; arXiv citation-index link | NR; citation endpoint failed | 0 native citation lists | Undetermined |
| 29 | OpenAlex | `site:openalex.org "Zur Theorie des Fermatschen Quotienten"`; API lookup of candidate historical DOI | NR; API unsuccessful | 0 native records | Undetermined |
| 30 | Crossref | API lookup of candidate historical DOI | Unsuccessful | 0 | Undetermined |
| 31 | A-number citations | `"A007540" "Lerch" -site:oeis.org -site:github.com/iwasborninbali` | NR | ≥3 | F9–F11 |
| 32 | Author-specific search | `"Ordowski" "Resta" "Wilson primes" conjecture` | NR | ≥1 | F5 |
| 33 | German | `"Wilson-Primzahl" "Fermatscher Quotient" Lerch` | NR | ≥1 | No additional priority result |
| 34 | French | `"congruence de Lerch" "quotient de Wilson"` | NR | ≥1 | No additional priority result |
| 35 | Historical digitizations | `"On the residues of the sums of products" Glaisher archive.org`; `"quarterly journal of pure and applied mathematics" "1900" "31" archive.org`; `site:books.google.com "On the residues of the sums of products" Glaisher`; `"Glaisher_1900b.pdf"` | NR | ≥3 catalogue or secondary records | F16; original not obtained |
| 36 | Historical digitizations | `"Quelques remarques sur les congruences" Beeger archive.org`; `site:archive.org "messenger of mathematics" "43" 1913` | NR | 0 original articles | F17 |
| 37 | Historical bibliography | `Dickson History theory numbers Wilson theorem Lerch Glaisher sums powers 1900 Wilson quotient` | NR | ≥2 bibliographic leads | No earlier proof verified |
| 38 | Recent alternative formulation | `Glaisher 1900 "On the residues" "321" quarterly journal mathematics full text digitized` and subsequent citation chasing | NR | ≥2 | F12, F16 |

### **Community, computational and contemporary sources**

| # | Source | Exact query as run | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 39 | MathOverflow | `site:mathoverflow.net "Wilson" "Lerch" quotient`; `site:mathoverflow.net "Lerch" "Wilson quotient"` | NR | Snippet screening | No new proof identified |
| 40 | Mathematics Stack Exchange | `site:math.stackexchange.com "Wilson" "Lerch" quotient` | NR | ≥1 | Related congruences |
| 41 | SeqFan | `site:list.seqfan.eu "Wilson" "Lerch"`; `site:list.seqfan.eu "Wilson primes"`; `site:list.seqfan.eu "Lerch" "Wilson"` | NR | 0 relevant full texts | None identified |
| 42 | Wikipedia | `site:en.wikipedia.org "Lerch" "Fermat quotient"` | NR | 1 | Classical terminology |
| 43 | MathWorld | `site:mathworld.wolfram.com "Wilson Prime" "Fermat"` | NR | 1 | Fingerprint confirmed |
| 44 | Erdős Problems | `site:erdosproblems.com "Wilson primes"` | Restricted / NR | 0 relevant records | Undetermined |
| 45 | GitHub | `site:github.com "Lerch" "Wilson quotient" -iwasborninbali`; `site:github.com "Wilson primes" "Lerch" -iwasborninbali -Athanor` | NR | ≥1 | F15 |
| 46 | Zenodo | `site:zenodo.org "Lerch" "Wilson quotient" -Athanor`; `site:zenodo.org "Wilson quotient" "Lerch" -Athanor`; direct open of `/records/13909158` | NR | 1 relevant deposit | F12 |
| 47 | PrimePages | `Wilson primes Lerch quotient PrimePages number theory database`; `site:t5k.org "Wilson prime"`; `site:t5k.org/glossary "Wilson prime"` | NR | 1 relevant glossary entry | Fingerprint and composite generalization |
| 48 | Plain web, numbers only | `"5, 13, 563"` | NR | Snippet screening | Wilson primes |
| 49 | Plain web, numbers only | `"13, 563"` | NR | Snippet screening | No additional equivalent sequence established |
| 50 | Plain web, differences only | `"8, 550"` | NR | Snippet screening | No relevant duplicate established |
| 51 | AI / contest search | `"Wilson primes" "Lerch" contest AI proof -Athanor -Kudriashov`; `"A007540" conjecture AI proof OEIS Open -Athanor -Kudriashov` | NR | ≥3 | F20 |
| 52 | AI literature and proof collections | `"A007540" "OEIS Open" Adamczewski`; `"A007540" "Sela Fried" Wilson primes`; `"A007540" "Wilson" conjecture proof 2026 -Athanor -Kudriashov` | NR | ≥3 | F20 |
| 53 | OEIS Open results | arXiv `2608.11941`, HTML search for `A007540`, linked results repository and results explorer | 3 accessible resources | 3 | No target-specific proof verified |
| 54 | A007540 linked computational literature | Direct inspection of arXiv `1209.3436` | 1 | 1 | F18 |
| 55 | A007540 linked recent literature | Direct inspection of arXiv `2604.01578` | 1 | 1 | F19 |
| 56 | Citation chasing, direct publications | References and attribution passages in Lerch, Nielsen, Agoh–Dilcher–Skula, Sondow, Dobson, Gy, Agoh, Levaillant, Kellner and Matsuno | ≥10 | ≥10 | F1–F4, F9–F14, F16–F17 |

The backward and forward citation searches converged repeatedly on Lerch's 1905 paper. They also uncovered an earlier related theorem of Glaisher. However, complete citation-index saturation could not be established.

Search results reproducing Athanor's own work were excluded, including copies hosted on third-party dataset aggregators.

## **3. Findings**

### **F1 — Lerch's original proof, 1905**

Primary historical source

****Bibliographic record:**** Matyáš Lerch, **Zur Theorie des Fermatschen Quotienten** $(a^{p-1}-1)/p=q(a)$, **Mathematische Annalen**, ****60**** (1905), 471–490.

****Stable source:**** [DML-CZ bibliographic record and digitized original](https://dml.cz/handle/10338.dmlcz/501571).

****Exact location:**** Printed pages 471–472, equations (1)–(4), particularly equation (4) on page 472.

****Quotation:**** In Lerch's original notation, with the typography normalized,

$$
\sum_{a=1}^{p-1}q(a)\equiv N\pmod p.
$$

Lerch defines

$$
N=\frac{P+1}{p},\qquad P=(p-1)!.
$$

He introduces the congruence with the words “dies liefert unser erstes Resultat” — this yields our first result.

****Discovery:**** Log rows 16, 18, 23 and 56.

****Status:**** `read in full text`. The original German typeset pages were inspected, not merely an abstract or modern attribution. ![](https://www.google.com/s2/favicons?domain=https://dml.cz&sz=32)dml.cz+2

****Relation:**** `the same statement`.

Indeed, Lerch's equation (4) is

$$
\sum_{a=1}^{p-1}\frac{a^{p-1}-1}{p}
\equiv\frac{(p-1)!+1}{p}\pmod p.
$$

Multiplying by $p$ and collecting the constant terms gives precisely

$$
\boxed{\sum_{a=1}^{p-1}a^{p-1}
\equiv p+(p-1)!\pmod{p^2}.}
$$

****First public date:**** 1905. No more precise publication date was verified.

****Priority assessment:**** This is the earliest original proof directly verified in the search. It establishes a sound attribution to Lerch, subject to the qualification concerning Glaisher's earlier work in F16.

### **F2 — Nielsen's equivalent power-sum formulation, 1914**

****Bibliographic record:**** Niels Nielsen, “Recherches sur les résidus quadratiques et sur les quotients de Fermat,” **Annales scientifiques de l'École Normale Supérieure**, 3rd series, ****31**** (1914), 161–204.

****Source:**** [Original article, NUMDAM](https://www.numdam.org/article/ASENS_1914_3_31__161_0.pdf).

****Exact location:**** Page 197, equation (14).

****Quotation:****

$$
S_{p-1}(p-1)+(p-1)(p-1)!
\equiv0\pmod{p^2}.
$$

Here $S_{p-1}(p-1)$ denotes the power sum in question.

****Discovery:**** Log rows 18, 23 and 56, following the historical Fermat-quotient literature.

****Status:**** `read in full text`. The original printed page was inspected. ![](https://www.google.com/s2/favicons?domain=https://www.numdam.org&sz=32)numdam.org

****Relation:**** `the same statement`.

Writing $P=(p-1)!$, Nielsen's identity gives

$$
S\equiv -(p-1)P=P-pP\equiv P+p\pmod{p^2},
$$

where the last step uses Wilson's theorem.

Nielsen explicitly connects his formula to Lerch's congruence immediately after displaying it.

****First public date:**** 1914.

****Significance:**** This proves that a formulation involving the power sum itself and the factorial was already published over a century before the proposed submission.

### **F3 — A stronger theorem for composite moduli, 1998**

****Bibliographic record:**** Takashi Agoh, Karl Dilcher and Ladislav Skula, “Wilson quotients for composite moduli,” **Mathematics of Computation**, ****67****, no. 222 (1998), 843–861.

****Source:**** [Full-text copy of the published article](https://scispace.com/pdf/wilson-quotients-for-composite-moduli-7smi46zruf.pdf).

****Exact location:**** Page 845, Propositions 2.1 and 2.2.

****Quotation:**** Proposition 2.2 states, for integers $m\geq3$, $t\geq1$,

$$
\sum_{\substack{1\leq a\leq m\\(a,m)=1}}
a^{t\varphi(m)}
\equiv
\varphi(m)+\epsilon_mtm\varphi(m)W(m)
\pmod{m^2}.
$$

****Discovery:**** Log rows 22, 47 and 56.

****Status:**** `read in full text`. Both propositions and their proofs were inspected on the original journal page. ![](https://www.google.com/s2/favicons?domain=https://scispace.com&sz=32)scispace.com

****Relation:**** `a stronger one`.

For an odd prime $m=p$, the paper's definitions give

$$
\epsilon_p=-1,\qquad
\varphi(p)=p-1,\qquad
W(p)=\frac{(p-1)!+1}{p}.
$$

Taking $t=1$ in Proposition 2.2 yields

$$
\begin{aligned}
S
&\equiv p-1-p(p-1)W(p)\\
&\equiv p-1+pW(p)\\
&=p+(p-1)!
\pmod{p^2}.
\end{aligned}
$$

The authors explicitly attribute the prime-modulus case of Proposition 2.1 to Lerch's equation (4).

****First public date:**** 1998, published journal version; earlier circulation was not investigated.

### **F4 — Sondow states the exact proposed identity, 2011**

Decisive exact-form match

****Bibliographic record:**** Jonathan Sondow, “Lerch Quotients, Lerch Primes, Fermat-Wilson Quotients, and the Wieferich-non-Wilson Primes 2, 3, 14771,” in Melvyn B. Nathanson (ed.), **Combinatorial and Additive Number Theory**, Springer Proceedings in Mathematics & Statistics, ****101**** (2014), 243–255.

****Sources:****

- [arXiv:1110.3113 — bibliographic record](https://arxiv.org/abs/1110.3113)
- [Original October 2011 preprint, version 1](https://arxiv.org/pdf/1110.3113v1)
- [Revised preprint, version 5](https://arxiv.org/pdf/1110.3113)

****Exact location:**** Section 2, “Lerch quotients and Lerch primes,” page 3 of version 5, equation (3). The equivalent formula is also present in version 1.

****Quotation:****

$$
\sum_{a=1}^{p-1}a^{p-1}
-p-(p-1)!\equiv0\pmod{p^2}.
\tag{3}
$$

****Discovery:**** Log rows 4, 16, 17, 25 and 56.

****Status:**** `read in full text`. Both the original and revised preprints were inspected. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org+1

****Relation:**** `the same statement` — literally the proposed identity after moving two terms across the congruence.

Sondow explicitly calls it Lerch's formula, supplies a proof based on the logarithmic relation for Fermat quotients, and immediately defines the integer Lerch quotient by

$$
\ell_p=
\frac{\sum_{a=1}^{p-1}a^{p-1}-p-(p-1)!}{p^2}.
$$

He also gives the Wilson-prime definition and the Bernoulli-number equivalent.

****First public date:**** 14 October 2011; revised version 5 dated 6 December 2012; published in book form in 2014.

****Significance for the lab:**** This is the most convenient modern reference. It contains the exact requested formula and predates the OEIS conjecture by almost seven years.

Crucially, this work is already listed in A007540's links.

### **F5 — A007540 itself already links to the solution**

****Bibliographic record:**** OEIS Foundation, A007540, “Wilson primes: primes $p$ such that $(p-1)!\equiv-1\pmod{p^2}$.”

****Entry:**** [OEIS A007540](https://oeis.org/A007540).

****Exact location:**** COMMENTS, contribution dated 25 July 2018; and LINKS, the entry for Jonathan Sondow's paper F4.

****Quotation from COMMENTS:****

> Conjecture: Odd primes p such that 1^(p-1) + 2^(p-1) + ... + (p-1)^(p-1) == p-1 (mod p^2).

****Discovery:**** Log rows 1–6, 10 and 32.

****Status:**** `read in full text` through the search-indexed copy of the OEIS record. Direct live retrieval returned HTTP 403; this is an important limitation.

The indexed entry displays both the 2018 conjecture line and the bibliographical link to Sondow's paper. A separate recent search result corroborates their coexistence. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+2

****Relation:**** `the same statement`, presently labelled as a conjecture; the linked publication proves the universal identity.

****First public date:**** The conjecture is dated 25 July 2018. The insertion date of the Sondow link could not be verified.

****Editorial significance:**** The immediate problem is not an absence of mathematical references. It is that the comment's epistemic status is inconsistent with a reference already present in the entry.

I could not establish whether the same correction exists in an unpublished or pending revision.

### **F6 — A197632 explicitly says the identity is a theorem**

****Bibliographic record:**** Jonathan Sondow, OEIS A197632, “Lerch primes: odd primes that divide their Lerch quotients.”

****Source:**** [OEIS A197632](https://oeis.org/A197632).

****Exact location:**** First paragraph of COMMENTS.

The entry defines Lerch primes using

$$
\sum_{a=1}^{p-1}a^{p-1}-(p-1)!
\equiv p\pmod{p^3}
$$

and then adds the following explicit qualification.

****Quotation:****

> (The congruence holds mod p^2 for any odd prime p; see Lerch (1905).)

****Discovery:**** Log rows 11, 13 and 15.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS

****Relation:**** `the same statement` — the parenthetical sentence explicitly records the universal identity.

****First public date:**** The sequence is attributed to Sondow in October 2011. The precise insertion date of the parenthetical sentence was not verified from revision history.

****Definition check:**** Lerch primes impose the stronger modulus $p^3$ on this difference, rather than imposing the Wilson-prime condition on its factorial component. The two prime classes are different.

The fact that A197632 is an explicit mathematical cross-reference in A007540 makes this finding particularly relevant.

### **F7 — A197630 contains a dated elementary proof**

****Bibliographic record:**** Jonathan Sondow, OEIS A197630, “Lerch quotients of odd primes,” dated 16 October 2011; proof contributed by Jianing Song, 15 October 2019.

****Source:**** [OEIS A197630, internal record](https://oeis.org/A197630/internal).

****Exact location:**** The `%C` comment credited to Jianing Song and the `%F` formula.

****Quotation:**** The formula field defines, with $p$ the $n$-th prime and $n\geq2$,

$$
a(n)=
\frac{\sum_{k=1}^{p-1}k^{p-1}-p-(p-1)!}{p^2}.
$$

The accompanying proof establishes integrality.

****Discovery:**** Log rows 11 and 13, following A197632 and Sondow's article.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS

****Relation:**** `the same statement`, including an elementary proof.

The proof expands the product of the quantities $1+(i^{p-1}-1)$ modulo $p^2$, then applies Wilson's theorem. Its final congruence is Lerch's formula.

****First public dates:****

- Sequence: 16 October 2011.
- Dated PARI implementation of the power-sum formula: 18 October 2011.
- Explicit elementary proof by Jianing Song: 15 October 2019.

The offset is $2,2$, because the sequence is indexed by the prime index and excludes $p=2$. This differs from the offset of A007540 but not from the prime domain of the proposed theorem.

### **F8 — A308963, co-authored by one of the conjecture's authors**

Direct OEIS acknowledgment

****Bibliographic record:**** Amiram Eldar and Thomas Ordowski, OEIS A308963, “Lerch pseudoprimes,” dated 3 July 2019.

****Source:**** [OEIS A308963](https://oeis.org/A308963).

****Exact location:**** First comment.

****Quotation, with mathematical typography normalized:****

> According to Lerch's congruence (1905),

$$
\sum_{k=1}^{p-1}k^{p-1}-(p-1)!
\equiv p\pmod{p^2}
$$

for an odd prime $p$.

****Discovery:**** Log rows 11, 13 and 17.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS

****Relation:**** `the same statement`, explicitly attributed to Lerch.

The sequence itself studies composite integers satisfying the corresponding identity with exponent $m-1$ and modulus $m^2$. Its initial terms are $77,161,2261,\ldots$, so it is not a duplicate of A007540.

****First public date:**** The entry is dated 3 July 2019. The original insertion date of its first comment was not independently verified.

****Significance:**** Thomas Ordowski, one of the two authors of the 2018 conjecture line in A007540, is also a co-author of an OEIS entry dated less than a year later that explicitly records the underlying theorem.

This does not establish when he personally learned the theorem, but it is a compelling reason to treat the proposed submission as editorial reconciliation between existing OEIS records.

### **F9 — Dobson, 2013–2016**

****Bibliographic record:**** John Blythe Dobson, “A Characterization of Wilson-Lerch Primes,” **Integers**, ****16**** (2016), A51. An earlier preprint circulated under the title “A note on Lerch primes.”

****Sources:**** [arXiv:1311.2242](https://arxiv.org/abs/1311.2242); [published paper](https://math.colgate.edu/~integers/q51/q51.pdf).

****Exact location:**** Section 3, “The Lerch quotient,” page 3, equation (10).

****Quotation:****

$$
\sum_{a=1}^{p-1}q_p(a)
\equiv W_p\pmod p
\qquad(p>2).
$$

****Discovery:**** Log rows 13, 25, 31 and 56.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://math.colgate.edu&sz=32)math.colgate.edu+1

****Relation:**** `the same statement`. The paper also investigates stronger congruences and simultaneous Wilson–Lerch primes.

Dobson expressly attributes the result to Lerch in 1905, discusses the related Bernoulli-number theorem of Glaisher, and cites the OEIS Wilson-prime sequence.

****First public date:**** Preprint submitted 10 November 2013; journal version published in 2016.

This is another independent publication predating the July 2018 comment.

### **F10 — René Gy generalizes Lerch's congruence before July 2018**

****Bibliographic record:**** René Gy, “Generalized Lerch Primes,” **Integers**, ****18**** (2018), A10.

****Source:**** [Published full text](https://math.colgate.edu/~integers/s10/s10.pdf).

****Exact location:**** Theorem 1 and page 3, equations (4)–(6).

****Quotation:**** Equation (4) reads

$$
w_p\equiv\sum_{a=1}^{p-1}q_p(a)\pmod p.
$$

****Discovery:**** Log rows 13, 31 and 56.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://math.colgate.edu&sz=32)math.colgate.edu

****Relation:**** `a stronger one`.

Theorem 1 extends the quotient congruence to the form

$$
\sum_{a=1}^{p-1}q_p(a^k)
\equiv k w_p\pmod p.
$$

Setting $k=1$ recovers Lerch's identity.

Gy specifically identifies the Wilson-prime set with A007540 and the ordinary Lerch-prime set with A197632.

****First public date:**** Published 19 February 2018, approximately five months before the conjecture line.

### **F11 — Agoh's survey and further Wilson-prime characterization, 2022**

****Bibliographic record:**** Takashi Agoh, “A Note on the Wilson Quotient,” **Integers**, ****22**** (2022), A86.

****Source:**** [Published full text](https://math.colgate.edu/~integers/w86/w86.pdf).

****Exact location:**** Page 1, introduction, equation (1.1).

****Quotation:****

$$
W_p\equiv\sum_{a=1}^{p-1}q_p(a)
\pmod p.
$$

****Discovery:**** Log rows 16, 31 and 56.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://math.colgate.edu&sz=32)math.colgate.edu

****Relation:**** `the same statement`.

The paper treats this congruence as classical, expressly attributes it to Lerch in 1905, cites A007540 by number, and develops further characterizations using Eulerian quotients.

****First public date:**** 12 September 2022, published version.

This provides a relatively recent independent confirmation of both the mathematical identity and its historical attribution.

### **F12 — Levaillant independently prints the exact power-sum identity, 2024**

****Bibliographic record:**** Claire Levaillant, “Wilson's Theorem Modulo $p^2$ Derived from Faulhaber Polynomials,” **Integers**, ****24**** (2024), A87.

****Sources:**** [Published paper](https://math.colgate.edu/~integers/y87/y87.pdf); [Zenodo deposit 13909158](https://zenodo.org/records/13909158).

****Exact location:**** Theorem 1, page 3; its proof on page 6; especially equation (13), page 6.

****Quotation:****

$$
(p-1)!\equiv-p+
\sum_{k=1}^{p-1}k^{p-1}\pmod{p^2}.
\tag{13}
$$

****Discovery:**** Log rows 37, 38 and 46, following the Glaisher citation trail.

****Status:**** `read in full text`. The theorem, proof and exact formula were inspected on the journal pages. ![](https://www.google.com/s2/favicons?domain=https://math.colgate.edu&sz=32)math.colgate.edu+1

****Relation:**** `the same statement`, obtained through a different argument involving $p$-adic numbers and Hensel's lemma.

The paper also establishes the connection to Glaisher's formula and Bernoulli power sums.

****First public date:**** Verified publication and repository deposit on 9 October 2024. The article records an initial submission date of 25 April 2023, which is not necessarily a public-release date. ![](https://www.google.com/s2/favicons?domain=https://zenodo.org&sz=32)zenodo.org

Although this publication falls just outside the requested rolling 24-month window, it is highly relevant independent prior art.

### **F13 — Kellner's higher-prime-power generalization, 2025**

****Bibliographic record:**** Bernd C. Kellner, “Wilson's theorem modulo higher prime powers I: Fermat and Wilson quotients,” arXiv preprint, 2025.

****Source:**** [arXiv:2509.05235](https://arxiv.org/html/2509.05235).

****Exact location:**** Section 1, equation (1.4) and Theorem 1.1.

****Quotation:****

$$
\mathcal W_p\equiv
\sum_{a=1}^{p-1}q_p(a)\pmod p.
\tag{1.4}
$$

****Discovery:**** Log rows 25, 26 and 56.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org

****Relation:**** `a stronger one`.

Kellner develops recursive multivariate-polynomial expressions for Wilson quotients modulo higher powers of $p$, using power sums of Fermat quotients, Newton's identities and Bell polynomials.

The introduction credits Lerch with the 1905 congruence and identifies it as the lowest-order case of the generalization.

****First public date:**** 5 September 2025.

This is clear evidence of contemporary research extending the precise identity under investigation.

### **F14 — Matsuno's further generalization and resolution of Kellner's conjectures, 2026**

****Bibliographic record:**** Yutaro Matsuno, “A resolution of Kellner's conjectures on Wilson quotients,” arXiv preprint, 2026.

****Source:**** [arXiv:2607.10106](https://arxiv.org/html/2607.10106).

****Exact location:**** Introduction, immediately before Theorem 1.1; Theorem 1.3 and subsequent results.

****Quotation:****

$$
W_p\equiv Q(p,1)\pmod p.
$$

Here $Q(p,1)$ is the sum of Fermat quotients.

****Discovery:**** Log rows 25, 26 and 56.

****Status:**** `read in full text`. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org

****Relation:**** `a stronger one`.

Matsuno provides a $p$-adic derivation of the higher congruences and explicit generating functions for the polynomials introduced by Kellner. Lerch's original relation is used as established background.

****First public date:**** July 2026.

### **F15 — An active computational Lerch-prime search, 2026**

****Bibliographic record:**** Veljko Vranić, public computational repository, `lerch`.

****Source:**** [GitHub: veljkovranic/lerch](https://github.com/veljkovranic/lerch).

****Exact location:**** README, “Mathematical path” and “Independent verification.”

****Quotation:**** The implemented Wilson-prime test is

$$
Q_1=0\pmod p,
\qquad
Q_1=\sum_{a=1}^{p-1}q_p(a).
$$

****Discovery:**** Log rows 45 and 56; also linked from A197632.

****Status:**** `read in full text` for the relevant mathematical documentation. The repository's implementation and computational transcripts were not independently audited. ![](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)veljkovranic/lerch · GitHub

****Relation:**** `the same statement`, used as an algorithmic criterion.

The project also studies Lerch primes and tests the stronger modulus $p^3$. A197632 attributes a new bound to Vranić dated 30 August 2026. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS

****First public date:**** Public activity verified in 2026; the repository's exact creation date was not established.

The work concerns computation using the known theorem, not proving the original identity as an open conjecture.

### **F16 — Glaisher's earlier Bernoulli-number congruence, 1900**

****Bibliographic record:**** James Whitbread Lee Glaisher, “On the residues of the sums of products of the first $p-1$ numbers, and their powers, to modulus $p^2$ or $p^3$,” **Quarterly Journal of Pure and Applied Mathematics**, ****31**** (1900), 321–353.

****Exact location:**** Page 326 according to Dobson's citation. The original page could not be inspected.

****Formula reproduced in later verified literature:****

$$
W_p\equiv
B_{p-1}+\frac1p-1\pmod p.
$$

Equivalently,

$$
(p-1)!\equiv pB_{p-1}-p\pmod{p^2}.
$$

****Discovery:**** Log rows 19, 23, 35, 37, 38 and 56.

****Status:**** `known from a citation`. Glaisher's original article was `not opened` successfully. The formula was verified in Sondow's and Levaillant's full texts, rather than in Glaisher's original. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org+1

****Relation:**** `the same statement` by combination with the classical Bernoulli power-sum congruence.

For odd primes,

$$
\sum_{a=1}^{p-1}a^{p-1}
\equiv pB_{p-1}\pmod{p^2}.
$$

Combining these formulas gives the lab's identity.

Levaillant explicitly displays the latter power-sum formula as equation (22), and explains its relation to Glaisher's result. ![](https://www.google.com/s2/favicons?domain=https://math.colgate.edu&sz=32)math.colgate.edu

****First public date:**** The journal volume is dated 1900. Some secondary accounts use 1899; this discrepancy was not resolved against the original issue.

****Priority qualification:**** The proposed identity was already a consequence of a theorem published by approximately 1900. It would therefore be too strong to claim without qualification that Lerch was necessarily the first mathematician ever to possess an equivalent result.

Nevertheless, Lerch's 1905 proof of the quotient identity is directly verified, and the attribution is consistently supported across the subsequent literature.

### **F17 — Beeger's early alternative derivation, 1913**

****Bibliographic record:**** N. G. W. H. Beeger, “Quelques remarques sur les congruences de Fermat et de Wilson,” **Messenger of Mathematics**, ****43**** (1913–1914).

****Exact location:**** A formula on page 83 is cited in the subsequent Wilson–Lerch quotient literature.

****Referenced relation:**** A refinement of the connection between Wilson quotients and Fermat quotients, reducing to Lerch's relation modulo $p$.

****Discovery:**** Log rows 20, 36 and 56, following A007540's historical references and Dobson's work.

****Status:**** `known from a citation`; the original article was `not opened`. The historical journal scan and its text endpoint were inaccessible. The reference trail is present in the later literature. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org

****Relation:**** Related or stronger congruence according to the secondary discussion; the exact scope of Beeger's original result was not verified.

****First public date:**** 1913 according to the cited bibliography.

No verbatim quotation from Beeger's original article is supplied, since it was not inspected.

### **F18 — Computational confirmation of the Wilson-prime sequence**

****Bibliographic record:**** Edgar Costa, Robert Gerbicz and David Harvey, “A Search for Wilson Primes,” **Mathematics of Computation**, ****83****, no. 290 (2014), 3071–3091.

****Source:**** [arXiv:1209.3436](https://arxiv.org/pdf/1209.3436).

****Exact location:**** Page 1, abstract and introduction.

****Quotation:****

> Only three Wilson primes are known: 5, 13 and 563.

****Discovery:**** Log row 54, from A007540's references.

****Status:**** `read in full text` for the defining statements and computational results. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arxiv.org

****Relation:**** `related only`.

The authors search for Wilson primes up to $2\times10^{13}$. This confirms the numerical fingerprint and the conventional definition but is not the primary source needed for the proposed power-sum identity.

****First public date:**** September 2012, preprint; journal publication in 2014.

### **F19 — Wilson quotients in finite arithmetic, 2026**

****Bibliographic record:**** Toshiki Matsusaka, Taichi Miyazaki and Shunta Yara, “On finite analogues of Dobiński's formula and of Euler's constant via Gregory polynomials,” arXiv preprint, 2026.

****Source:**** [arXiv:2604.01578](https://arxiv.org/html/2604.01578).

****Exact location:**** Introduction, equation (1.7), and Section 3.

****Quotation:****

$$
\gamma_{\mathcal A}^{\mathrm W}
=
\left(
\frac{(p-1)!+1}{p}\bmod p
\right)_p.
$$

****Discovery:**** Log row 55, from the indexed links of A007540.

****Status:**** `read in full text` for the relevant Wilson-quotient passages. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv

****Relation:**** `related only`.

This paper connects Wilson quotients with finite analogues of Euler's constant and finite arithmetic. It cites A007540 and supplies an additional contemporary vocabulary for investigations involving Wilson quotients.

No additional priority claim for the target identity was established from it.

****First public date:**** 2 April 2026.

### **F20 — Contemporary formal-conjecture and AI-agent collections**

****Bibliographic records and sources:****

1. Google DeepMind, `formal-conjectures`, [issue #4783, “Formalize the infinitude of Wilson primes”](https://github.com/google-deepmind/formal-conjectures/issues/4783), opened 6 August 2026.
2. Prove Together, [Wilson primes, problem 274](https://provetogether.ai/problems/274), with formal-source provenance checked on 11 September 2026.
3. Tom Adamczewski, “OEIS Open: How many conjectures can language models turn into theorems?”, [arXiv:2608.11941](https://arxiv.org/abs/2608.11941), first submitted 12 August 2026, and the associated [results repository](https://github.com/epoch-research/LeanOpenProblems-results).

****Exact location:**** The formal-conjectures issue's description; Prove Together's mathematical statement; OEIS Open's paper and results-repository documentation.

****Quotation of the Wilson-prime problem actually being investigated:****

> There are infinitely many Wilson primes.

****Discovery:**** Log rows 51–53.

****Status:**** `read in full text` for the public problem statements and relevant collection documentation. Individual AI-generated proof files were not exhaustively examined. ![](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)GitHub+3

****Relation:**** `related only`.

The formalized infinitude question is genuinely distinct from the power-sum characterization, which is already a theorem.

Searching the OEIS Open paper's HTML for `A007540` produced no match. Its interactive results explorer did not expose a readable record through the available interface. Consequently, whether the 2018 conjecture line appears among all benchmark problem files remains unresolved.

****First public dates:**** August–September 2026 for the inspected formal-conjecture records.

## **4. Mathematical reconciliation and definition checks**

### **4.1 Independent verification of the implication**

This calculation is included to verify that the historical theorem and the lab's statement are genuinely equivalent, without relying merely on identical terminology.

Let $p$ be an odd prime and put

$$
P=(p-1)!,\qquad W=\frac{P+1}{p}.
$$

By Fermat's little theorem,

$$
a^{p-1}=1+p q_p(a).
$$

Multiplying for $a=1,\ldots,p-1$,

$$
P^{p-1}
=\prod_{a=1}^{p-1}(1+pq_p(a))
\equiv
1+p\sum_{a=1}^{p-1}q_p(a)
\pmod{p^2}.
$$

By Wilson's theorem, $P=-1+pW$. Since $p-1$ is even,

$$
\begin{aligned}
P^{p-1}
&=(-1+pW)^{p-1}\\
&\equiv 1-(p-1)pW\\
&\equiv 1+pW\pmod{p^2}.
\end{aligned}
$$

Comparing these expressions and dividing the congruence by $p$ gives

$$
\sum_{a=1}^{p-1}q_p(a)\equiv W\pmod p.
$$

Consequently,

$$
\begin{aligned}
\sum_{a=1}^{p-1}a^{p-1}
&=(p-1)+p\sum_{a=1}^{p-1}q_p(a)\\
&\equiv(p-1)+pW\\
&=p+(p-1)!\pmod{p^2}.
\end{aligned}
$$

Finally,

$$
\begin{aligned}
\sum_{a=1}^{p-1}a^{p-1}
\equiv p-1\pmod{p^2}
&\iff p+(p-1)!\equiv p-1\pmod{p^2}\\
&\iff (p-1)!\equiv-1\pmod{p^2}\\
&\iff p\text{ is a Wilson prime}.
\end{aligned}
$$

This is an elementary restatement of Lerch's proof, not a new mathematical result.

### **4.2 Boundary case:** $p=2$

The odd-prime restriction is necessary.

For $p=2$,

$$
\sum_{a=1}^{p-1}a^{p-1}=1,
$$

whereas

$$
p+(p-1)!=3.
$$

These are not congruent modulo $4$.

Moreover, the power-sum condition with right-hand side $p-1$ holds for $p=2$, although $2$ is not a Wilson prime.

Therefore, dropping the word ****odd**** would make both the universal formula and the proposed sequence characterization false.

The lab's claim sheet correctly includes this restriction.

### **4.3 Numerical fingerprints**

The established identity determines the residues for each of the three known Wilson primes:

| $p$ | $(p-1)!\bmod p^2$ | Power sum modulo $p^2$ |
| --- | --- | --- |
| 5 | 24 | 4 |
| 13 | 168 | 12 |
| 563 | 316968 | 562 |

These values agree with the fingerprint $5,13,563$. The table follows from the proven identity and the Wilson-prime condition; it is not presented as a newly executed exhaustive computational search.

### **4.4 Distinguishing related OEIS objects**

| OEIS entry | Object | Comparison with claim |
| --- | --- | --- |
| [A007540](https://oeis.org/A007540) | Wilson primes | Exactly the same prime set |
| [A007619](https://oeis.org/A007619) | Wilson quotients | The underlying integer quotient |
| [A002068](https://oeis.org/A002068) | Wilson remainders | Zero remainder identifies Wilson primes |
| [A197630](https://oeis.org/A197630/internal) | Lerch quotients | Integrality records the universal identity |
| [A197631](https://oeis.org/A197631) | Lerch remainders | Reduction of the Lerch quotient modulo its prime |
| [A197632](https://oeis.org/A197632) | Lerch primes | Uses the same difference modulo $p^3$, not the Wilson-prime criterion |
| [A157249](https://oeis.org/A157249) | Generalized Wilson quotients | Extends the quotient to composite moduli |
| [A157250](https://oeis.org/A157250) | Wilson numbers | Its prime members are Wilson primes |
| [A308963](https://oeis.org/A308963) | Lerch pseudoprimes | Composite analogue; explicitly records the prime identity |
| [A275741](https://oeis.org/A275741) | Sums of Wilson and Lerch remainders | Related joint congruences |
| [A290171](https://oeis.org/A290171) | Factorial residue satisfying an inequality | Proper superset of Wilson primes |
| [A377266](https://oeis.org/A377266) | Related factorial congruence | Contains A007540 as a subsequence |

In particular, A290171 begins $5,13,563,1277,780887$. Its agreement with the complete three-term fingerprint of A007540 is not sufficient to establish equivalence: its defining inequality is weaker than Wilson's congruence. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+4

No genuine mathematical disagreement was found among the sources stating Lerch's congruence. The apparent disagreements concern distinct definitions, different moduli, or the erroneous conjectural label.

## **5. Historical and bibliographical chronology**

Selected verified milestones and the 2018 OEIS comment

1. ****1900 — Glaisher****
   Bernoulli-number formula for the factorial modulo $p^2$. Earlier equivalent consequence; original article not inspected.
2. ****1905 — Lerch****
   Original proof of the Fermat–Wilson quotient identity, equation (4), page 472.
3. ****1914 — Nielsen****
   Equivalent power-sum and factorial congruence, equation (14), page 197.
4. ****1998 — Agoh, Dilcher and Skula****
   Stronger congruence covering composite moduli.
5. ****October 2011 — Sondow****
   Exact power-sum identity printed and Lerch quotient introduced.
6. ****2013–2016 — Dobson****
   Further study of Wilson and Lerch quotients.
7. ****February 2018 — Gy****
   Generalization of the classical identity.
8. ****25 July 2018 — A007540****
   Ordowski and Resta record the Wilson-prime characterization as a conjecture.
9. ****July–October 2019 — OEIS****
   A308963 records Lerch's theorem; Jianing Song supplies a proof in A197630.
10. ****2024 — Levaillant****
    Exact power-sum identity printed as equation (13), with a different derivation.
11. ****2025–2026 — Kellner and Matsuno****
    Modern extensions to higher prime powers.

The 2018 conjecture line falls well inside an established mathematical tradition. It was neither the first formulation of the identity nor the first occasion on which the result was proved.

## **6. Answers**

### **Q1. Is the statement, or a stronger one, already established? Where, by whom, when?**

****Answer: Yes.****

The earliest directly verified original proof is Matyáš Lerch's 1905 paper, pages 471–472, equation (4).

Niels Nielsen published an equivalent formulation directly in terms of power sums and factorials in 1914, page 197, equation (14).

Jonathan Sondow explicitly printed the lab's precise identity in his 2011 preprint, subsequently numbered equation (3) in version 5.

Agoh, Dilcher and Skula had already established a substantially more general congruence in 1998.

Glaisher's earlier 1900 theorem provides an additional historical route to the result, although its original wording was not verified.

****Confidence:**** High for the mathematical identity and the Lerch attribution; medium for absolute historical priority.

****Findings:**** F1–F4, F9–F14, F16–F17.

### **Q2. Is the result already in the OEIS?**

****Answer: Yes, in several ways.****

| Question | Result |
| --- | --- |
| Is the sequence already present? | Yes, A007540 |
| Is the proposed characterization present in A007540? | Yes, labelled as a conjecture |
| Is a publication proving it already linked from A007540? | Yes, Sondow's paper |
| Does another entry explicitly state the universal identity? | Yes, A197632 and A308963 |
| Is a proof already in the OEIS? | Yes, A197630, Jianing Song, 15 October 2019 |
| Is there a related entry by an author of the 2018 line? | Yes, A308963, co-authored by Thomas Ordowski |
| Is there already a pending correction? | Not determined |

****Confidence:**** High for the positive findings; low regarding pending drafts and exact revision history.

****Findings:**** F4–F8.

### **Q3. Is the claim contradicted anywhere?**

****Answer: No mathematical contradiction was identified.****

The literature consistently supports the identity for odd primes. There is also a directly verified elementary proof.

Two qualifications matter:

- The identity fails for $p=2$, so the domain restriction must be retained.
- The modulus $p^3$ defines a different and genuinely stronger property associated with Lerch primes.

Neither qualification contradicts the supplied claim.

The disagreement in A007540 is editorial: a proved statement remains labelled a conjecture in the indexed record.

****Confidence:**** High.

****Findings:**** F1–F14 and the independent equivalence calculation.

### **Q4. Is the object known under another name or in another field?**

****Answer: Yes. The established name is Lerch's congruence, also called Lerch's formula.****

The principal alternative representations are:

| Vocabulary | Equivalent or related formulation |
| --- | --- |
| Fermat–Wilson quotients | $\sum q_p(a)\equiv W_p\pmod p$ |
| Lerch quotients | Integrality of $\ell_p$ |
| Bernoulli numbers | $pB_{p-1}\equiv p+(p-1)!\pmod{p^2}$ |
| Euler quotients | Generalization to composite moduli |
| Computational number theory | Wilson-prime test by summing Fermat quotients |
| Higher supercongruences | Higher-order expressions for Wilson quotients |
| Finite arithmetic | Wilson-type finite Euler constants |

Under the alternative vocabulary, Q1–Q3 yield the same conclusions: established mathematical prior art, presence in the OEIS, and no contradiction within the specified domain.

****Confidence:**** High.

****Findings:**** F1–F4, F6–F7, F10–F16, F19.

### **Q5. Is someone working on it now?**

****Answer: Yes, on generalizations and applications; no independently verified contemporary effort to prove the original identity as an open mathematical problem was found.****

The strongest recent evidence is:

- Kellner, September 2025: higher-prime-power extensions of Lerch's congruence.
- Matsuno, July 2026: further structural results and resolution of Kellner's conjectures.
- Vranić, 2026: computational Lerch-prime searches employing the equivalent Wilson-prime test.
- Matsusaka, Miyazaki and Yara, April 2026: Wilson quotients in finite arithmetic.

Formal-conjecture repositories also contain the separate open question of whether infinitely many Wilson primes exist.

Whether an AI agent has recently rediscovered the specific 2018 OEIS characterization in an individual benchmark run remains unresolved.

****Confidence:**** High that the broader research area is active; medium-to-low concerning exhaustive coverage of AI-generated rediscoveries.

****Findings:**** F12–F15, F19–F20.

## **7. Verdict**

Final classification

# **known-present**

Established classical theorem; explicitly present in related OEIS entries.

The proposed claim is mathematically correct but is not new. It is precisely Lerch's 1905 congruence after substitution of the definitions of the Fermat and Wilson quotients. The equivalent power-sum formulation was published by Nielsen in 1914, a stronger generalization was established in 1998, and the exact proposed formula was printed by Sondow in 2011. Moreover, Sondow's work is already linked from A007540, A197632 explicitly states that the congruence holds for all odd primes, A197630 contains a proof, and A308963 expressly attributes the identity to Lerch. Thus `known-present`, rather than merely `follows` or `known-missing`, is the appropriate classification.

### **Implications for the intended OEIS submission**

The lab's proposed contribution has potential ****editorial value, not mathematical novelty****.

I would not recommend creating a new sequence or adding another link to Sondow's paper, because that paper is already linked. If the intended contribution must consist solely of a link line, a short write-up could still serve as an explicit bridge between the conjecture comment and Lerch's theorem, provided it clearly credits the earlier literature.

A more direct bibliographical reference, subject to checking whether it has since been added to the live entry, would be:

M. Lerch, [Zur Theorie des Fermatschen Quotienten (1905)](https://dml.cz/handle/10338.dmlcz/501571), Math. Ann. 60, 471–490, p. 472, Eq. (4) (proves the congruence underlying the conjecture of Jul 25 2018).

For an editor seeking the formula in exactly the lab's notation, ****Sondow, arXiv:1110.3113v5, equation (3)**** is the clearest reference.

No new proof claim should accompany the contribution.

## **8. Not covered**

This investigation establishes the decisive positive findings, but it does not constitute a completely exhaustive execution of every requirement in `LITERATURE-SEARCH.md`.

| Source or requirement | Limitation |
| --- | --- |
| A007540 live record | Direct access returned HTTP 403. The entry was read through indexed copies. |
| A007540 revision history | Individual revisions could not be retrieved. |
| Pending OEIS drafts | Not accessible; no conclusion about their contents. |
| Native OEIS numerical search | Whole, shifted and difference searches were attempted but blocked. Indexed searches were used as substitutes. |
| Related OEIS histories | Exact dates of insertion of undated comments in A197632 and A308963 remain unverified. |
| OEIS cross-references | The principal mathematical cross-references were inspected; some automatically generated neighbouring entries were inaccessible. Recursive traversal of the entire related-entry graph was not performed. |
| zbMATH Open | Targeted searches and direct record lookups were attempted, but no usable native record was retrieved. |
| Google Scholar | Native citation and search pages were inaccessible. General full-text indexes provided substitute discovery. |
| OpenAlex, Semantic Scholar, Crossref | Attempts did not yield complete citation lists. |
| Citation-chasing saturation | Several generations of historical and contemporary references were followed, but a complete final round adding nothing could not be demonstrated. |
| Glaisher's 1900 article | Original pages 321–353, particularly page 326, were not obtained. This prevents a categorical absolute-priority conclusion. |
| Beeger's 1913 article | Original journal article was inaccessible. |
| Other A007540 historical references | Not every historical article, book edition and computational reference was obtained in full text. In particular, Lehmer and Ribenboim were not exhaustively inspected in their original editions. |
| SeqFan | Indexed searches were conducted, but the complete mailing-list archive was not independently traversed. |
| Erdős Problems | No usable relevant record was retrieved. |
| GitHub | Public documentation was searched; all branches, commits and proof files were not exhaustively audited. |
| AI proof collections | OEIS Open, formal-conjectures and Prove Together were inspected, but individual benchmark outputs were not exhaustively enumerated. |
| Recent talks and contests | General indexed searches were conducted; specialist conference programmes and unindexed talks were not systematically searched. |
| Languages | English, French and German search vocabulary was used. Dedicated Czech, Russian, Japanese, Chinese and other language searches were not conducted. |
| Search counts | Complete database hit counts and exact merged-query screening totals were unavailable; the log uses lower bounds and explicit unknown counts rather than fabricated statistics. |

No correspondence, registration, login, OEIS edit, repository modification or public submission was undertaken. No Athanor publication or derivative mirror was counted as independent prior art.

****Residual uncertainty:**** The incomplete historical search leaves room for an even earlier explicit formulation than Lerch's. The inaccessible OEIS history leaves room for a pending editorial correction. Neither uncertainty affects the mathematical or bibliographical verdict.

****Final disposition for the laboratory record:****

`A007540 | 2018-07-25 | known-present | Lerch 1905, Eq. (4), p. 472 | exact power-sum formulation: Sondow 2011, v5 Eq. (3) | already recorded in A197630, A197632, A308963 | editorial correction only | confidence: high`
