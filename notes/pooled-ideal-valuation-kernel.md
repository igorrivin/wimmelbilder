# Acquiring the valuation kernel of a partial row pool

Partially descended rows need not be discarded or completed one at a
time. Their **entire** space of integer combinations with no residual
prime-ideal valuations can be acquired by factoring pairwise point
determinants instead of their potentially much larger norms. This
note gives that exact construction and charges every factorization.
It does not prove that the resulting space contains enough independent
odd combinations, or improve the complete factoring bound.

The stronger [gcd-free ideal refinement](gcd-free-ideal-refinement.md)
now acquires the same kernel in polynomial work in the written pool,
without any determinant factorization. The construction below remains
an elementary alternative and supplies the common rank-defect analysis.

The acquired Ge/Lenstra–Silverberg algorithm already computes exact
relations for any supplied atom system, including unfinished rows,
without factoring its norms. The construction here adds something
different: the **outside-$S$ valuation kernel** and an acquired public
rank measure of progress. It is not required merely to run Ge on the
same atoms.

The field and atom conventions are those of
[the S-unit readout](s-unit-relation-readout.md) and source Lemma E.1
in [the reviewed multilevel descent](https://crypto.sjtu.edu.cn/factoring.pdf).
The [checked finite companion](pooled-valuation-kernel-formalization.md)
proves the stated integer-kernel compression from its explicit label
properties; all determinant, ideal-acquisition and cost claims here
are ordinary.

## 1. Normalize the actual atoms

First work in one fixed field. Let $f\in\mathbb Z[T]$ be primitive
and irreducible of degree $d\ge2$, with leading coefficient $A\ne0$.
Write $F(a,b)=b^df(a/b)$, $K=\mathbb Q(\alpha)$, and

$$
 \xi_P=a-b\alpha,\qquad D=eA\mathrm{disc}(f)\ne0.
$$

The positive integer $e$ is the source's raw-form content. Declare
every prime dividing $D$, and every rational prime at most the public
base bound $B$, terminal. Let $S$ contain all field prime ideals over
those rational primes. In particular it contains every possible
denominator prime of the atoms.

The supplied point list consists of primitive integer pairs
$P=(a,b)$ with $b>0$ and $|a|,b\le V$. The source already has
$a,b>0$. Normalize and merge repeated copies of the same point within
this field, summing their signed exponents in every row. Because the
pairs are primitive and $b>0$,

$$
                         ab'-a'b=0\quad\Longleftrightarrow\quad P=P'.
$$

Thus distinct retained points have nonzero pair determinants, of
absolute value at most $2V^2$. Different field indices are treated
separately even if their point coordinates coincide. After merging,
write the distinct atoms as $\xi_1,\ldots,\xi_s$ and put
$n_i=|F(P_i)|\ge1$. Irreducibility of degree at least two excludes
$F(P_i)=0$.

For a good prime $p\nmid D$ dividing $n_i$, the atom has one
nonzero valuation above $p$. Its label is

$$
                  (p,r_i),\qquad r_i=a_i b_i^{-1}\pmod p,
$$

and the valuation is $v_p(n_i)$. The denominator $b_i$ is invertible
modulo $p$: otherwise primitiveness and $p\nmid A$ contradict
$p\mid F(P_i)$. These are the actual good-ideal statements of source
Lemma E.1, without an assumption that the whole norm has been factored.

## 2. Common labels are detected by small determinants

If two distinct points have the same good prime-ideal label, then

$$
               p\mid a_i b_j-a_j b_i.
$$

This follows by clearing their invertible denominators modulo $p$.
In particular, a good prime-ideal label above $p>2V^2$ can occur at
only one distinct point in the list. A rational prime may occur in
many atoms at **different** roots; that does not supply cancellation
between those prime ideals.

Factor the absolute value of every nonzero pair determinant in this
field. Let $T$ be the set of rational primes obtained. This is an
acquired finite set: there are at most $\binom s2$ factorizations,
each on an integer at most $2V^2$. Determinants of absolute value one
have an empty factor list. It is harmless that $T$ also contains primes
which never divide an atom norm.

Define the positive, explicitly constructible integer

$$
        Z=|D|\left(\prod_{p\le B}p\right)\left(\prod_{p\in T}p\right).
$$

The small prime base and its product are paid as part of the input
construction; no polynomial cost in $\log B$ is asserted for writing
that base. Factoring $D$ is unnecessary.

For each point choose $E_i=\mathrm{bitlength}(n_i)$ and compute

$$
                G_i=\gcd(n_i,Z^{E_i}),\qquad U_i=n_i/G_i.
$$

Every prime valuation of $n_i$ is at most $E_i$. Consequently $G_i$
is exactly its full part supported on primes dividing $Z$, and $U_i$
has none of those prime factors. Compute the gcd using
$Z^{E_i}\bmod n_i$ by binary modular exponentiation; the large
integer $Z^{E_i}$ is not written. The case $n_i=1$ gives $U_i=1$.

If $U_i>1$, choose any prime divisor $p$ of $U_i$ **for the proof
only**. It is good, exceeds $B$, and is not in $T$. Its ideal label
at $P_i$ therefore occurs at no other retained point. Hence any
integer combination with no valuations outside $S$ must have total
exponent zero at this point. No factorization of $U_i$ is needed to
acquire that exact constraint. One such private label suffices even
if $U_i$ contains several unknown primes or powers.

## 3. An exact finite kernel matrix

Build an integer matrix $V_{\mathrm{res}}$ with one column per distinct
point and the following rows.

* For every $p\in T$ with $p>B$ and $p\nmid D$, and every root label
  $r$ actually occurring at a norm divisible by $p$, include the row
  whose $i$th entry is $v_p(n_i)$ if $r_i=r$, and zero otherwise.
  The valuations and labels are computed by repeated exact division
  and the extended Euclidean algorithm.
* For each $i$ with $U_i>1$, include one row equal to the $i$th unit
  coordinate vector. This is an opaque singleton constraint, not a
  claimed numerical valuation at an unidentified prime.

Then, for every integer vector $u\in\mathbb Z^s$,

$$
 V_{\mathrm{res}}u=0
 \quad\Longleftrightarrow\quad
 \prod_i\xi_i^{u_i}\in\mathcal O_{K,S}^{\times}.
$$

For the forward direction, consider any nonterminal prime-ideal
label. If its rational prime belongs to $T$, the corresponding known
row sets its summed valuation to zero. Otherwise every atom carrying
that label has $U_i>1$ and hence exponent zero by its singleton row.
The denominator primes were included in $S$.

For the reverse direction, every known row is a genuine summed
valuation. At a singleton point, the proof-only prime above supplies
a unique nonzero valuation $v_p(n_i)>0$. Its sum is
$u_i v_p(n_i)$, so vanishing forces $u_i=0$ over the integers.
This proves both implications. Replacing all unknown unique labels
by a unit-coordinate row changes their values but **not their kernel**.

For several fields take the block diagonal union of these matrices.
Rational correction atoms already supported on the rational base and
$Q$ have zero columns in this residual matrix. If the saved signed
row matrix is $C$, compute

$$
                  \mathcal L_S=\ker_{\mathbb Z}(V_{\mathrm{res}}C).
$$

This is precisely the set of integer combinations of the original
partial rows which are S-units in every field. Integer kernel
generation is polynomial in the explicit matrix size and entry bit
lengths, by [Lenstra, §14](https://library.slmath.org/books/Book44/files/06hwl.pdf).
It requires neither expansion of signed atom powers nor a supplied
factorization of their norms. Duplicate physical occurrences enter
through their summed entries in $C$.

## 4. Paid cost and the actual progress test

Let $s_j,V_j$ denote the distinct-point count and coordinate bound in
field $j$, and let $\mathcal F(b)$ be a fixed-input upper bound for
complete factorization of integers of at most $b$ bits by the chosen
available algorithm. Determinant acquisition costs at most

$$
 \sum_j\binom{s_j}{2}\,
       \mathcal F\bigl(\mathrm{bitlength}(\lceil2V_j^2\rceil)\bigr)
$$

in expectation, plus the exact arithmetic. Every actual input is
known before its factorization call; fresh call coins and the tower
property justify this bound without an average-input assumption.
Primality and factor-list verification are included in the chosen
complete factorization routine. The remaining operations are
polynomial in the field descriptions, point and row lists, norm bit
lengths, and the written prime base. For example

$$
 \log Z\le \log|D|+\sum_{p\le B}\log p
                    +\binom s2\log(2V^2).
$$

There are at most polynomially many known rows in these input sizes;
all dense matrix dimensions and integer-kernel outputs are charged.

In the retained source, $V_j\le V_0=Y_0^6$ and
$\log Y_0=(1/(2\kappa d)+o(1))\log N$. Thus the pair determinants
have bit length $O((\log N)/d)$, while the original raw norm envelope
has bit length $O(\log N)$. This replaces a specific residual-norm
factorization charge by an explicitly smaller-input charge at the
price of all pair comparisons. It does not assert that the resulting
total work is better than the current complete algorithm. Any
factorizations already used to acquire the partial trees remain paid.

## 5. An acquired monotone rank defect

Fix the public fields and terminal support, and let $m$ be the number
of actual partial rows. Assume their rational corrections are already
supported on the source's rational base and $Q$, as in the source
construction. Otherwise their rational outside-support valuations
must also be included. Compute

$$
       r_V=\mathrm{rank}_{\mathbb Q}(V_{\mathrm{res}}C),
       \qquad \nu=m-r_V.
$$

This is the rank of the **true** outside-$S$ valuation image: equality
of the integer kernels implies equality of their rational kernels by
clearing denominators. If $H$ is the subgroup generated by the row
tuples in $\mathbb Q^\times\times\prod_jK_j^\times$, its valuation
image is free of rank $r_V$, while the kernel lies in the product of
the terminal S-unit groups. With $r_*$ the public S-unit free-rank
bound from the readout note,

$$
                       \mathrm{rank}H\le r_V+r_*.
$$

Its torsion still embeds in $\{\pm1\}^{J+1}$. Thus the explicit
sufficient stopping test

$$
                              \nu>r_*+J+1
$$

forces an odd exact relation among the **original** row indices.
The atom-relation algorithm and integer pullback acquire such a
relation, whether or not this sufficient test is used. They may also
succeed earlier; the criterion is not necessary.

There is no finite-index parity loss in using the valuation kernel.
Indeed $\mathcal L_S=\ker_{\mathbb Z}(V_{\mathrm{res}}C)$ is
saturated in $\mathbb Z^m$, because its quotient embeds in a free
abelian group. Hence its reduction modulo two has dimension exactly
$\nu$. Equivalently, a basis extends to an integer basis of
$\mathbb Z^m$. This special property justifies passing from integer
valuation rank to independent parity combinations.

When one new genuine row is appended, the true valuation rank grows
by zero or one. Consequently $\nu$ never decreases, and it increases
by one exactly when the new valuation vector lies in the rational
span of the old vectors. New points may reveal that a former opaque
label is shared, changing the compressed matrix presentation. The
theorem above still gives the same true kernel on the old columns,
so this does not invalidate the rank statement. The fields and base
are fixed here; changing them also changes the terminal-rank threshold.

For the factor readout, each counted row must carry a **fresh** private
square root with the source's conditional square-fiber law. Appending
public products of old rows and multiplying their saved roots does
not supply such new independent roots and cannot be counted as factor
progress. With genuine rows, all determinant, rank and relation
choices are public, so the source's proper-factor probability of at
least $1/2$ applies when an odd relation is obtained.

No fixed-input positive drift bound for $\nu$ is proved here. If every
distinct point has an opaque singleton pivot, the residual kernel on
those atom coordinates is zero. The construction makes shared
residual cancellation available, measures it exactly, and gives a
valid stopping test; a complete gain still needs a proved acquisition
law which increases this statistic fast enough after all work is paid.
