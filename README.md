# A proof of the Zhou–Wang conjecture on 3121-avoiding revised ascent sequences

**Result.** This folder contains a complete proof of **Conjecture 7.3** of

> R. D. P. Zhou and C. Wang, *Revised ascent sequences avoiding a pattern of length 4*,
> Australasian Journal of Combinatorics **95**(2) (2026), 335–363.
> [PDF](https://ajc.maths.uq.edu.au/pdf/95/ajc_v95_p335.pdf)

> **Conjecture 7.3.** For n ≥ 1, |B̂ₙ₊₁(3121)| = |Âₙ(221)|.

In words: the number of revised ascent sequences of length n+1 that avoid the pattern 3121
equals the number of modified ascent sequences of length n that avoid 221. The common values
are 1, 1, 2, 5, 14, 44, 155, 607, 2617, 12306, 62587, … (OEIS [A368636](https://oeis.org/A368636)).

* Full proof: [`proof/proof.pdf`](proof/proof.pdf) (LaTeX source: [`proof/proof.tex`](proof/proof.tex)), 7 pages.
* Computer checks of every step: `sh code/run_all.sh` (about a minute; needs only `python3` and `cc`).
  Saved output: [`data/verification_output.txt`](data/verification_output.txt).

---

## 1. The objects

A **Cayley permutation** is a word x₁⋯xₙ of positive integers that uses every value between
1 and max(x). Let Nub(x) be the set of positions of leftmost occurrences. Let

* Ascbot(x) = {1} ∪ { i : xᵢ < xᵢ₊₁ } (ascent bottoms),
* Asctop(x) = {1} ∪ { i : xᵢ₋₁ < xᵢ } (ascent tops).

| family | definition | counted by |
|---|---|---|
| revised ascent sequences B̂ₙ (Zhou 2025) | Cayley, Ascbot(x) = Nub(x) | Fishburn number F(n−1) |
| modified ascent sequences Âₙ (BCDK 2010; Cerbai–Claesson) | Cayley, Asctop(x) = Nub(x) | Fishburn number F(n) |

Pattern avoidance is the usual classical containment of Cayley-permutation patterns.
For example, B̂₄ = {1111, 2121, 2122, 2212, 3123}.

## 2. Why this conjecture

The task was a little-known conjecture that had not been resolved, and that is a single
statement for all n rather than a numeric case. This one fits.

* It was stated in a 2026 journal paper. The authors checked it only up to n = 11 and gave
  no proof strategy.
* **Open-status check (28 Nov 2026).**
  * arXiv: the only paper with "revised ascent" in its title or abstract is Zhou's original
    2025 paper. None of the titles of more recent arXiv papers on ascent sequences or Cayley
    permutations points to it.
  * Web search: no proof found.
  * OEIS A368636: does not mention it.
  * GitHub: a keyword search of the large open-problem tracker `the-omega-institute/trureturing`
    finds no issue on it.
  * Private or unpublished work cannot be ruled out, of course.
* The right-hand side has a closed form due to Cerbai (Electron. J. Combin. 32(3), 2025,
  Prop. 6.6):

  |Âₙ(221)| = Σ_{k=1..n} Σ_{i=1..k} S(k−1, i−1) · C(n−1−k+i, i−1),

  with S the Stirling numbers of the second kind. Proving the conjecture therefore means
  enumerating the left-hand side exactly.

## 3. The theorem

**Theorem.** Conjecture 7.3 is true. Equivalently,

$$\sum_{n\ge0}\bigl|\hat{\mathcal B}_{n+1}(3121)\bigr|\,t^n \;=\; 1+\sum_{i\ge1}\Bigl(\frac{t}{1-t}\Bigr)^{i}\prod_{j=1}^{i-1}\frac{1}{1-jt},$$

which is exactly the generating function of Cerbai's numbers.

## 4. Proof in one page

**Step 1: delete the maximum (Section 2 of the PDF).**

1. In a revised ascent sequence, x₁ is the maximum m (Zhou).
2. Hence x contains 3121 if and only if the word y, obtained by deleting every copy of m,
   contains 121.
3. Write x = m^{r₀} y₁ m^{r₁} y₂ ⋯ y_L m^{r_L}. Checking the definition position by position
   shows that x is a 3121-avoiding revised ascent sequence exactly when:
   * y is a Cayley word on [d] (d = m−1) avoiding 121;
   * every ascent bottom of y is a letter that occurs only once in y;
   * the run lengths satisfy r₀ ≥ 1, rⱼ ≥ 0 at ascent bottoms, rⱼ ≥ 1 at the other leftmost
     occurrences, and rⱼ = 0 at repeated letters.

Call the set of such words 𝒱_d, and put e(y) = |y| + d − asc(y). Then

$$\sum_{N}|\hat{\mathcal B}_N(3121)|\,t^N=t\sum_{d\ge0}\frac{W_d(t)}{(1-t)^{d+1}},\qquad W_d(t)=\sum_{y\in\mathcal V_d}t^{e(y)} .$$

**Step 2: decompose the words at their largest letter (Section 3).**
Splitting y at the copies of its largest letter d gives factors Y₀ d Y₁ d ⋯ d Y_s. These
factors use pairwise disjoint alphabets, each factor is again in 𝒱, and each factor before a
d ends in a letter that occurs once. Because the alphabets interleave, this calls for
exponential generating functions in the alphabet size. Give y the weight
w(y) = t^{|y|−asc(y)}(1−t)^{−d} and let Φ, γ be the EGFs (γ for words ending in a singleton).
Then

$$\gamma'=\frac{t+\gamma}{1-t-\gamma},\quad\gamma(0)=0,\qquad \Phi=\exp\!\Big(\frac{\gamma}{1-t}\Big),$$

and the count from Step 1 equals (t/(1−t))·Λ[Φ]. Here Λ is the formal Borel–Laplace
transform Λ[Σ f_d u^d] = Σ d! f_d t^d. Solving gives the tree function:
(t+γ)e^{−(t+γ)} = t e^{−t} e^{ζ}.

**Step 3: change variables (Sections 4–5).** Two purely formal facts do the rest.

* *Integration by parts:* Λ[f − t f′] = f(0).
* *Change of variables:* if ω(u) = u + tρ(u) with ρ(0) = 0, then
  Λ[f] = Λ[f(ω) · ω′ · e^{−ρ}]. The proof is three lines and uses only integration by parts.

Take ω(u) = u − t(eᵘ − 1). The ODE gives γ(ω(u)) = t(eᵘ − 1), and therefore

$$\Lambda[\Phi]=\Lambda\big[(1-te^u)\,e^{(e^u-1)/(1-t)}\big]=(1-t)+t\,\Lambda\big[e^{(e^u-1)/(1-t)}\big] .$$

The last transform is Σₖ (1−t)^{−k} Σ_d S(d,k) t^d = Σₖ tᵏ / ((1−t)ᵏ ∏_{j≤k}(1−jt)), which
is Cerbai's Stirling-number generating function. ∎

## 5. Verification (independent of the proof)

| check | script | range | result |
|---|---|---|---|
| generators match the definitions (brute force) | `ras.py`, `mas.py` | n ≤ 7 | ✔ |
| conjecture, three ways: \|B̂ₙ₊₁(3121)\|, \|Âₙ(221)\|, Cerbai's formula | `verify_counts.py` | n ≤ 9 | ✔ |
| direct C enumeration of B̂_N(3121) vs A368636 | `enum3121.c` | **N ≤ 15** (80,587,935 sequences; the authors checked n ≤ 11) | ✔ |
| Lemma 7, Lemma 8, Proposition 10 (the bijection x ↔ (y, r)) | `verify_structure.py` | exhaustive, N ≤ 9 (Lemma 8: all Cayley words, N ≤ 6) | ✔ |
| Proposition 13 (EGF system) vs brute-force counts of 𝒱_d | `verify_words.py` | d ≤ 4, up to t¹⁰ | ✔ |
| Lemmas 15–17 and Λ[Φ] = (1−t) + tΛ[E] on truncated series | `verify_laplace.py` | up to t⁸ (Lemma 16 on random inputs) | ✔ |
| the final identity, coefficient by coefficient | `verify_identity.py` | t¹ … t³⁰ | ✔ |

## 6. How the proof was found (research log)

1. **Choosing a target.** I read the conjectures in Section 7 of Zhou–Wang (7.2: four
   Wilf-equivalences; 7.3: this one; 7.4: an equinumerosity with a barred-pattern class). I
   chose 7.3 because its target count has a known closed form.
2. **Data.** I wrote generators and confirmed all three conjectures numerically. Along the
   way I noticed that **Conjecture 7.4 as printed is off by one**: the data give
   |B̂ₙ₊₁(1233)| = |Sₙ(315̄4̄2)| = A137550(n). For example, |B̂₄(1233)| = 5, whereas
   |S₄(315̄4̄2)| = 14.
3. **Dead end: mimic Cerbai.** Cerbai's proof strips flat steps to get Stirling-counted
   "primitive" cores. Here the cores are counted by 1, 0, 1, 2, 5, 16, 56, 221, … These are not
   Stirling numbers, so no term-by-term match is possible.
4. **Dead end: Zhou's generating tree.** It gives a neat two-label succession rule for the
   avoiders. But the class is not closed under the parent map, which can create a 3121, so
   the tree undercounts and produces the Catalan numbers.
5. **Dead end: the obvious bijection.** Composing the hat maps through ascent sequences fails
   at n = 4. No simple statistic has the same distribution on both sides either.
6. **Breakthrough.** I deleted the maximum letter instead of the minimum. The x₁ = max
   property turns "avoid 3121" into "y avoids 121". The remaining revised-ascent conditions
   decouple into independent choices of run lengths, which produce the factor
   (1−t)^{−(d+1)}.
7. **Analysis.** The EGF in the alphabet size satisfies an autonomous ODE (tree function).
   Turning the EGF into the needed ordinary sum Σ_d (1−t)^{−(d+1)}W_d is a Laplace transform.
   The decisive observation is that, in the variable u = log(H/t), the Laplace kernel picks up
   only the harmless factor e^{eᵘ−1}. This yields Bell/Stirling exponentials, exactly Cerbai's
   form. The heuristic integral computation was then made into the two formal lemmas
   (Lemmas 15–16), and every step was checked numerically.

All scripts for the dead ends are kept in [`code/exploration/`](code/exploration/NOTES.md).

## 7. What is left open

* A **bijective proof** of Conjecture 7.3. The proof here is a generating-function argument.
* Conjectures **7.2** (the Wilf-equivalences 1112∼1121, 2122∼2212, 1223∼2123, 2331∼4231) and
  **7.4** (corrected to |B̂ₙ₊₁(1233)| = A137550(n)) were not attempted. Both are confirmed
  numerically for n ≤ 10.

## 8. Files

```
README.md                  this summary
proof/proof.tex, .pdf      the complete proof (7 pages)
code/run_all.sh            runs every check below, writes data/verification_output.txt
code/ras.py, mas.py        generators for revised / modified ascent sequences (with brute-force self-test)
code/enum3121.c            fast direct enumeration of B_N(3121), N <= 15
code/verify_counts.py      conjecture checked three ways (+ data for Conjectures 7.2, 7.4)
code/verify_structure.py   Lemma 7, Lemma 8, Proposition 10 (the bijection)
code/verify_words.py       Proposition 13 (EGF system) vs brute force
code/verify_laplace.py     Lemmas 15-17 (formal Laplace calculus) on truncated series
code/verify_identity.py    the final identity to t^30
code/exploration/          the approaches that did not work, with NOTES.md
data/verification_output.txt   output of the last full verification run
```
