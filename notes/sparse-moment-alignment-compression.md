# Shared polynomial moments for the complete alignment family

This is a proposed arithmetic implementation of the same complete valued
alignment menu. It can replace the sixth-degree deterministic separator
cost by a fifth-degree mean trial bound when $E,q=O(n)$, without a
small-movement assumption. Every returned relation is sound for every
random choice. Equality with the complete menu has probability at least
$3/4$, conditional on the actual acquired partition.

The construction and probability argument below are ordinary proofs,
independently reviewed but not implemented. No existing frozen source,
experiment or Lean probability claim is changed.
The [affine moment formalization](sparse-moment-affine-readout-formalization.md)
checks same-weight coefficient/value sums, solution preservation, derived
span inclusion and sound binary readout for every draw. It does not check
the probability or complexity arguments below.

## 1. The full row matrix is sparse by columns

Use the corrected unknown-edge graph of the
[baseline criterion](prefix-baseline-cycle-criterion.md).
Let $r\le E(E-1)/2$ be its number of unknown edges and set $d=r+1$.
Form the mathematical augmented matrix

$$
 A=[\,\hbox{edge coefficients}\mid\hbox{original corrected value}\,]
                         \in\mathbb F_2^{L\times d}.
$$

It contains the corrected margins, one annular promise, and all component
diagonal and polar generators at every acquired catalogue scale.
The actual inverse kernel supplies a consistent solution of its affine
equations. There are $m=O(E^2)$ scales and $L=O(mE^2+E)=O(E^4)$
labelled rows, including zero rows. We do not construct a dense $L$ by
$d$ array.

At one scale, an unknown unordered edge contributes to at most two
component-label bins, by the checked bucket formula. Thus its coefficient
column has at most $2m+3$ nonzero occurrences before cancellation:
two margins, at most one promise coefficient, and at most two bins per
scale. Equal occurrences are combined in the binary field.

The value column is sparse as well. At one scale the original diagonal
values are obtained from at most four roots; polars have original value
zero. Known diagonal entries have at most four nonzero root cells.
Known point-star entries have at most $E$ unordered nonzero pairs, since
every acquired singleton has just one inverse partner. Each such known
entry contributes to at most two bins. Range-zero substitutions add
no value. Consequently all scalar corrections take $O(m(E+1))$
occurrences, with the same row labels as their coefficients.
Margins and the promise add $O(E+1)$ further values.

The total sparse size therefore satisfies

$$
 s=O\bigl(m(r+E+1)+r+E\bigr)=O(E^4).
$$

Acquiring all templates still costs $\widetilde O(E^3(n+1)^2)$
under the established schoolbook arithmetic bound. Enumerating row labels
costs $O(L)$, edge-to-bin incidences cost $\widetilde O(mr)$, and
all root and point acquisition remains charged. No alignment value is
inferred from coefficient sparsity alone.

## 2. Moment compression is sound for every draw

Choose a binary extension field $F$ with

$$
                2d(d+1)\le |F|<4d(d+1).
$$

Its degree over $\mathbb F_2$ is $O(\log(d+2))$. It may be acquired
deterministically by enumerating monic polynomials of that degree and
testing irreducibility: there are $O(d^2)$ possibilities, each test costs
a polynomial in the degree, and an irreducible exists. This preliminary
cost is $\widetilde O(d^2)$. No integer-factor oracle is used.

For each row label $j$, draw independent uniform $\alpha_j,\delta_j\in F$.
Define the $d$ compressed augmented rows

$$
 C_i=\sum_{j=1}^L\delta_j\alpha_j^i A_j,
                              \qquad 0\le i<d.
$$

The value column uses exactly the same weights. Every row of $C$ is
an actual linear combination of the original valued equations over $F$.
Any derived binary relation is consequently valid regardless of whether
compression preserves rank. A failed rank-preservation event can lose
information; it cannot invent a prefix value.

## 3. Complete row-space preservation with probability at least 3/4

Fix the entire acquired matrix $A$ before drawing these field elements,
and let its rank be $k$. If $k=0$ the assertion is immediate. Otherwise
choose $k$ columns and a row set $I$ on which $A$ has a nonzero
$k$ by $k$ minor. Consider the determinant using those columns and
the first $k$ compressed rows.

By Cauchy--Binet, the coefficient of the distinct monomial
$\prod_{j\in I}\delta_j$ in this determinant polynomial is

$$
        \det(A_{I,\mathrm{cols}})
           \prod_{\substack{a,b\in I\\a<b}}(\alpha_b-\alpha_a).
$$

It is a nonzero polynomial over $F$, including in characteristic two.
Other row subsets have different $\delta$ monomials and cannot cancel
it. The determinant polynomial therefore is nonzero and has total degree

$$
                 k+\frac{k(k-1)}2=\frac{k(k+1)}2.
$$

The elementary polynomial zero bound gives failure probability at most
$k(k+1)/(2|F|)\le1/4$. On the complementary event, $C$ has rank at
least $k$; its rows already lie in the row space of $A$, so their row
spaces are exactly equal. This is a joint statement for the entire
valued family, not a union bound over individual prefix queries.

The field size depends on $d$, not on the potentially larger number of
row labels. Sampling the $2L$ field elements and retaining their explicit
values costs $\widetilde O(L)$ bits and work. A seed standing for
uncertified pseudorandom independence does not replace these draws.

## 4. Acquire the moments without multiplying a dense sketch

For one column, let its sparse entries be $a_j$ on a support of size $s_h$.
Its compressed column is the first $d$ coefficients of

$$
          R_h(t)=\sum_j\frac{a_j\delta_j}{1-\alpha_j t}.
$$

A balanced product tree forms a numerator and denominator for this sum:
combine $(Q_1,P_1)$ and $(Q_2,P_2)$ as
$(Q_1P_2+Q_2P_1,P_1P_2)$. Every denominator has constant term one.
Truncated reciprocal series and multiplication then give $R_h\bmod t^d$.
Repeated or zero $\alpha_j$ cause no problem.

Polynomial arithmetic over $F$ of degree $v$ has bit cost
$\widetilde O(v)$ in this regime. One explicit reduction represents each
field coefficient as a binary polynomial of degree below $\ell$.
For multiplication, encode the two polynomial indices into integer
positions with stride $2\ell-1$ and coefficient spacing larger than
$\log_2(v\ell+1)$. Integer multiplication has no coefficient carries;
decode modulo two and reduce each coefficient by the acquired
irreducible polynomial. The resulting integers have
$O(v\ell\log(v\ell+2))$ bits. Fast integer multiplication supplies the
soft-linear bound; see
[Harvey and van der Hoeven](https://annals.math.princeton.edu/2021/193-2/p04).
Newton doubling for a series with constant term one has the same soft
cost; in characteristic two the update can be written $B\leftarrow PB^2$.

Hence one sparse column costs $\widetilde O(s_h+d)$, and all columns
cost

$$
                         \widetilde O(s+d^2).
$$

Intermediate trees, sorting, finite-field acquisition and the explicit
row weights are included. This is the essential shared computation:
forming $d$ weighted sums by scanning all sparse entries separately
would reintroduce the extra factor $d$.

## 5. Recover the binary prefix relation family

Let the original safe queries be $c_i+w_i\cdot x$, for $q$ source
labels. Append their augmented rows $(w_i,c_i)$ and one row $(0,1)$.
For binary variables $(\lambda_1,\ldots,\lambda_q,b)$, require

$$
             \sum_i\lambda_i(w_i,c_i)+b(0,1)
                                      \in\mathrm{rowspace}_F(C).
$$

Compute residuals modulo that row space using a rank decomposition.
Expand their field coordinates in the acquired binary basis of $F$,
then solve the resulting binary homogeneous system on the $q+1$
variables. Its solutions give exactly the relations
$\sum_i\lambda_i\kappa_N(D_i)=b$ supplied by $C$.
Consistency excludes a solution $(0,\ldots,0,1)$.

This binary descent is necessary: arbitrary extension-field target
coefficients are not the requested binary family. On rank-preserving
draws, extension of scalars does not create new binary row relations,
so this recovers exactly the original complete valued family.
On other draws it still supplies a sound subfamily. One-hot readout
and externally certified old exclusions follow as before.

For any fixed admissible matrix exponent $2<\theta<5/2$ over the
binary base field, rank decomposition and the batched residual transform
cost $O((d+q)^\theta)$ field operations. The same base-field algorithms
apply to its extensions. Rank-profile and nullspace reductions are
described by
[Jeannerod, Pernet and Storjohann](https://arxiv.org/abs/1112.5717).
Such an exponent below $5/2$ is already supplied by the earlier
[matrix multiplication bounds](https://arxiv.org/html/2404.16349v2);
no new lower-bound claim about matrix multiplication is needed.
Binary descent costs $O(\ell d(q+1)^2)$ elementary bit operations,
which is $\widetilde O(E^4)$ for $q=O(E)$ and $d=O(E^2)$.
The structured moment recipe and the small transformation matrices
retain provenance without expanding a dense $d$ by $L$ weight matrix.

## 6. Consequence for the actual acceptance law

For $q=O(E)$, the complete construction has bit cost

$$
 \widetilde O\!\left(E^3(n+1)^2+E^4+E^{2\theta}\right).
$$

In the accepted-trial policy $E=O(n)$, so $\theta<5/2$ makes this
$\widetilde O(n^5)$ without a moment hypothesis on the movement set.
This is a proposed implementation bound, not a faster timing for the
frozen dense separator.

Conditional on each sampled cut and its full acquired geometry, rank
preservation has probability at least $3/4$. If the exact full-menu
trial would achieve useful acceptance with conditional probability
at least $\rho(n)$, this compressed trial achieves it with probability
at least $3\rho(n)/4$. The fresh compression randomness is drawn after
the actual partition is fixed. Every outcome is paid and every accepted
candidate exclusion remains sound.

Provided all remaining trial overhead fits the same mean bound, the
accepted-trial theorem gives

$$
 \mathbb E[T_N]\le C_{\mathrm{initial}}(N)
                  +\widetilde O(n^6/\rho(n))
                  +O(B(n)\,\mathrm{poly}(n)).
$$

Useful acceptance remains the arithmetic hypothesis. This construction
improves the cost of acquiring the existing information; it cannot make
a complete menu distinguish labels that already have identical signatures.
Under partial compressed results, carry forward their actual certified
relations. A uniform $\rho$ law must cover those reached accepted states
as well, or the policy must certify full completion by a separately
charged method before accepting a new state. It is invalid to transfer a
success law proved only for an unvisited exact-policy history.

## 7. A capped whole-pass coupling avoids that history gap

There is an alternative using only the useful-acceptance law for the
ideal exact-menu policy. Assume a supplied public inverse-polynomial
lower bound $\rho(n)$ at all its reached active states. Its sampler
uses the canonical accepted cuts and candidate intervals, not incidental
certificate bytes. Prepare one sound starting state $C_0$ independently
of moment randomness; it may simply be the initial odd source domain.
If $|C_0|\le B(n)$, finish by the already charged direct enumeration.

Otherwise choose a deterministic $J_{\max}=O(n)$ bounding the number
of accepted mass reductions, and set

$$
                    A=\lceil4J_{\max}/\rho(n)\rceil.
$$

An ideal exact pass needs at most $J_{\max}/\rho(n)$ trials in
expectation. By Markov's inequality it finishes within $A$ trials
with probability at least $3/4$. This is a bound on trial count,
not a deterministic wall-clock limit.

Use a public upper bound $d_{\max}=O(n^2)$ for the temporary
dimension and a field of size

$$
                 |F|\ge2A\,d_{\max}(d_{\max}+1).
$$

Its degree is $O(\log n+\log(1/\rho))=O(\log n)$ for the supplied
inverse-polynomial law. To avoid enumerating $|F|$ candidate defining
polynomials, acquire the field by fresh random monic polynomials and
exact irreducibility tests. The standard finite-field count gives
irreducibility probability at least $1/(2\ell)$ at degree $\ell\ge2$;
indeed, in the field of $2^\ell$ elements the elements of smaller
degree lie in proper subfields and number at most
$\sum_{j=1}^{\lfloor\ell/2\rfloor}2^j\le2^{\ell-1}$.
Each degree-$\ell$ irreducible accounts for exactly $\ell$ remaining
elements. The remaining smallest degree is direct. Tests cost polynomial in
$\ell$. Field construction is therefore a Las Vegas computation of
charged polynomial expected cost in $\ell$. It is not falsely described
as deterministically bounded by the trial-count cap.

Each actual acquisition then loses rank with conditional probability
at most $1/(4A)$. Couple its central-rank draws to those of the ideal
exact policy. Until the first rank loss, the complete valued family,
canonical candidate state, cut and acceptance decision agree.
Over at most $A$ trials, the conditional union bound puts the
probability of any such loss at most $1/4$. Hence

$$
 \Pr(\hbox{real capped pass returns a verified factor})
                           \ge 1-\tfrac14-\tfrac14=\tfrac12.
$$

After a rank loss the real policy can visit a different state; no
ideal-state success law is invoked there. Every acquired equation is
still sound, and any accepted transition still certifies $M'\le2M/3$.
Its geometry remains $E=O(n)$ on every path and the pass stops after
at most $A$ trials. Charge each trial, its failed work, retained
certificates, sampling and final enumeration. Under the same
$\widetilde O(n^5)$ all-outcome overhead bound, one pass has mean
cost $\widetilde O(A n^5)$, plus its separately stated startup and
enumeration costs.

Restart fresh capped passes from the prepared starting state.
Their verified-factor probability is at least $1/2$, so the complete
mean cost divided by that probability gives
$\widetilde O(n^6/\rho(n))$ plus preparation and enumeration.
Cost and pass success need not be independent. Field construction and
all unsuccessful passes remain charged.

This coupling supplies the precise connection to the ideal policy's
arithmetic hypothesis. The compression success estimate is proved
for each fixed acquired matrix; useful exact-menu acceptance is still
the unproved semiprime-specific law.

## 8. Persistent small gains suffice under a mean-mass law

The preceding acceptance event is sufficient but stronger than necessary.
Consider instead the ideal exact-menu policy that retains every proposed
cut and all certified old exclusions. Each attempt adds at most a fixed
constant number of source boundaries. Let $C_t$ be its actual candidate
integers, $M_t=|C_t|$, and stop at $M_t\le B(n)$, where $B(n)\ge1$ is
a public polynomial threshold. The true smaller prime stays in $C_t$.
Assume a supplied public inverse-polynomial $0<\delta(n)<1$ such that
at every reached active history of this exact policy,

$$
 \mathbb E[M_{t+1}\mid\mathcal H_t]\le(1-\delta)M_t.
$$

The expectation includes attempts with no reduction. There is no requirement
that any single attempt remove one third of the mass, or that the queried
central cut become readable. A large fraction of small gains can establish
this premise. It is a statement about fractional mass removal: an expected
constant number of excluded integers is insufficient when $M_t$ is
exponential in $n$.

The killed-mass argument in the
[candidate-mass note](onehot-candidate-mass-progress.md#5-shared-interval-filters-have-additive-endpoint-size)
gives, for the ideal stopping time $\tau$,

$$
 \Pr(\tau>t)\le \frac{M_0}{B(n)}e^{-\delta t}.
$$

Prepare the sound starting state once and set

$$
 A=\left\lceil\frac{n+2}{\delta}\right\rceil.
$$

Since $M_0\le2^n$ and $B(n)\ge1$, the ideal probability of not finishing
within $A$ trials is at most $2^n e^{-n-2}<1/4$. If the starting mass is
already at most $B(n)$, direct enumeration finishes immediately instead.

Use the same canonical-state coupling as in Section 7, now retaining every
cut. On every real path, including paths after rank loss, there are at most
$A$ trial slots and

$$
 E,q=O(n+A),\qquad d_{\max}=O((n+A)^2).
$$

Acquire a binary extension field with
$|F|\ge2A d_{\max}(d_{\max}+1)$. Its degree is
$O(\log n+\log(1/\delta))$, hence $O(\log n)$ under the stated
inverse-polynomial premise. The Las Vegas construction from Section 7
pays for acquisition in expected polynomial work in the degree.
Each moment compression loses rank with conditional probability at most
$1/(4A)$. Until that first loss, the canonical exact and compressed histories
agree; the conditional union bound gives loss probability at most $1/4$.
Thus each real capped pass reaches a verified factor with probability at
least $1/2$. After a loss, soundness and the geometric bound still hold;
no exact-policy drift premise is asserted on the diverged history.

The full acquisition cost per pass is bounded in expectation by

$$
 \widetilde O\!\left(
 A\left[(n+A)^3(n+1)^2+(n+A)^4+(n+A)^{2\theta}\right]\right),
 \qquad 2<\theta<5/2.
$$

This includes reconstruction and unsuccessful trials. Sampling, retained
certificates, filter transport and remaining policy work must fit that
envelope or be added explicitly. As in Section 7, the cap bounds trial count;
field acquisition and exact rejection sampling have charged expected costs.
Fresh capped passes therefore give

$$
 \mathbb E[T_N]\le \mathbb E[C_{\mathrm{initial}}(N)]
 +\widetilde O\!\left(
       \frac{n^6}{\delta^4}
       +\left(\frac n\delta\right)^5
       +\left(\frac n\delta\right)^{2\theta+1}\right)
 +O(B(n)\,\mathrm{poly}(n)).
$$

The middle expression is at most $\widetilde O((n/\delta)^6)$.
For a supplied $\delta\ge n^{-c}$ its sharper exponent is
$\max\{6+4c,\,5+5c,\,(2\theta+1)(1+c)\}$, up to soft factors.
This improves the earlier dense persistent bound
$\widetilde O((n/\delta)^7)$ and needs no constant-fraction acceptance
probability. Cost and progress may be correlated; the cap and all-outcome
acquisition bound pay for that correlation. The remaining arithmetic
premise is the exact policy's reached-history mean fractional shrinkage.
It has not been proved for arbitrary semiprimes.

## 9. The algorithm need not know the drift rate

The existence of an inverse-polynomial drift rate is a theorem premise;
its numerical value need not be an input to the algorithm. Fix the same
sound starting state and exact cut policy. For stages $j=0,1,\ldots$ put

$$
 A_j=2^j(n+2).
$$

Run at most eight fresh capped passes with this cap, each using its own
moment randomness and a field large enough for rank-loss probability
at most $1/(4A_j)$ per acquisition. Return only a verified factor.
If all eight passes are unresolved, advance to the next stage.
Each pass resets to the prepared state; do not carry a failed pass's
candidate filter into a different reset law.

Suppose the exact policy satisfies Section 8's drift law for some
$0<\delta<1$. Put $j_*=\lceil\log_2(1/\delta)\rceil$ for analysis only.
Then $A_{j_*}\ge(n+2)/\delta$, and each reached pass at every stage
$j\ge j_*$ succeeds with conditional probability at least $1/2$.
The probability of reaching stage $j_*+k$ is therefore at most
$2^{-8k}$, regardless of its cost/success correlation.

Let

$$
 F(n,A)=A\left[(n+A)^3(n+1)^2+(n+A)^4+(n+A)^{2\theta}\right].
$$

Assume the same all-outcome conditional expected work envelope as in
Section 8, including field construction, copying, sampling and readout.
Its soft factors are fixed powers of $\log(n+A+2)$. For $k\ge0$,
$F(n,2^k A_{j_*})\le2^{6k}F(n,A_{j_*})$ because $2\theta+1<6$.
Thus the paid later-stage expectation is bounded by the convergent series

$$
 \widetilde O(F(n,A_{j_*}))
       \sum_{k\ge0}2^{-2k}(1+k)^c
       =\widetilde O(F(n,A_{j_*}))
$$

for a fixed logarithmic-power constant $c$. Earlier stage costs form a
geometric sum of the same order, since $F$ contains a leading factor $A$.
Final enumeration contributes its separately stated polynomial cost;
there are only $O(1+\log(1/\delta))$ expected reached stages before this
tail. Expected one-time preparation is added once.
Since $A_{j_*}<2(n+2)/\delta$, this proves the same soft acquisition
bound as Section 8 without a supplied $\delta$ or a supplied degree of
its inverse-polynomial lower bound.

The constant eight is merely a convenient choice larger than the degree
six envelope. One pass per doubled cap would not justify this argument:
its survival probability can decay more slowly than the acquired work
grows. Neither schedule proves the missing arithmetic drift law.

The [CappedMeanDrift scope](capped-mean-drift-formalization.md) records
the Lean-checked finite core: weighted geometric drift, threshold
domination, actual exact-path first-discrepancy coverage, and the
half-success arithmetic. Its oracle queries must retain trial/history
indices for fresh draws. Conditional probability, the exponential cap,
all algorithmic costs and the unknown-rate schedule above are ordinary.
