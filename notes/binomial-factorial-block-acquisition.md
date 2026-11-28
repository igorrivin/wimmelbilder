# A paid factorial-block evaluator for the binomial route

The [boundary scalar](binomial-boundary-factor-reduction.md) admits a
concrete **factor-or-value** evaluator: either return its exact value or
return a verified proper divisor. Its shared block arithmetic is
classical, not a new polynomial factoring algorithm. The bound below is
specific to this evaluator and is not the repository's best general
factoring bound. No numerical execution is reported.

Let $N=pq$ with distinct odd primes $p<q$, let
$S=\lfloor\sqrt N\rfloor$, and take a public $0\le B\le S$.
Write $n=\mathrm{bitlength}(N)$.

## 1. The denominator alone supplies a factor or the value

Acquire $D=B!\pmod N$ and $d=\gcd(D,N)$. Since $B<q$,

$$
 d=\begin{cases}1,&B<p,\\p,&p\le B.\end{cases}
$$

Indeed a prime divides $B!$ exactly when it is at most $B$. No factor
in the product is divisible by $q$, so gcd $N$ cannot occur here.

If $d=p$, return that verified factor. If $d=1$, every $1\le j\le B$
is a unit modulo $N$, and the integer product formula gives

$$
 C_N(B)=\binom{N-1}{B}
       =\prod_{j=1}^{B}\frac{N-j}{j}
       =(-1)^B\pmod N.
$$

Thus the unit branch returns the scalar immediately; it need not acquire
the numerator or invert the individual denominators. In the nonunit
branch, the factor is already sufficient and the scalar need not be
computed. This algorithm is correct for every public $B\le S$, not only
on the thin separating band. At $B=S$ it always returns $p$.

[BinomialFactorialReadout.lean](../formalization/Wimmelbilder/BinomialFactorialReadout.lean)
checks the actual factorial gcd, its invariance under reduction, the
unit-branch binomial value and a public sum-type readout returning a
scalar or a proper factor. Its
[scope note](binomial-factorial-readout-formalization.md) keeps acquisition
of the supplied factorial residue and the costs below separate from the
six checked readout statements.

## 2. Division-free shared blocks

For $B\ge1$, put $m=\lceil\sqrt B\rceil$ and write $B=mb+t$ with
$0\le t<m$ and $b\le m$. Over $\mathbb Z/N\mathbb Z$, form

$$
 Q_m(X)=\prod_{i=1}^{m}(X+i),\qquad
 B!=\left(\prod_{j=0}^{b-1}Q_m(jm)\right)
             \prod_{i=1}^{t}(mb+i)\pmod N.
$$

The same degree-$m$ polynomial supplies every full block. Build it by a
product tree and evaluate at $0,m,\ldots,(b-1)m$ with a monic remainder
tree. Monic division works over this composite ring: reversing a monic
divisor gives a series with constant coefficient one, whose reciprocal
is computed by $h\mapsto h(2-fh)$ at doubled precision. No inverse of a
possibly nonunit integer or point difference is used. Multiply the
acquired block values and the fewer than $m$ tail factors.

This is the classical factorial blocking underlying Strassen's method;
the authors' account in
[Bostan–Gaudry–Schost, pp. 1779–1780](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf)
states both the block construction and its applicability to factorials
over an arbitrary ring. The repository already spells out the
[monic-ring product/remainder primitives](projective-collision-pool.md).
Fast interpolation with nonunit point differences is not being assumed.

## 3. Bit work, retained data and early stopping

Let $\mathcal M_N(m)$ bound multiplication of length-$O(m)$
polynomials modulo $N$, including coefficient work, and let $\mu(n)$
and $g(n)$ bound scalar modular multiplication and gcd. With regular
growth of the multiplication bound, the full acquisition costs

$$
 O\!\left(\mathcal M_N(m)\log(m+1)+m\mu(n)+g(n)
                 +\mathrm{poly}(n)\right)
$$

bit operations and $O(mn\log(m+1)+\mathrm{poly}(n))$ retained bits
for a stored product/remainder-tree implementation. These bounds include
the polynomial coefficients, evaluation points, all block outputs and
tail work; neither the factorial nor a block value is a unit-cost input.
Coefficients are reduced modulo $N$ throughout.

Kronecker packing uses $O(n+\log(m+1))$ bits per convolution slot, so
integer multiplication of $O(m(n+\log(m+1)))$ bits suffices for one
polynomial multiplication, with coefficient extraction and reduction
charged. Quasi-linear integer multiplication consequently gives the
coarser bound

$$
              \widetilde O((\sqrt B+1)n+\mathrm{poly}(n))
$$

for work and comparable stored bits. The soft notation hides logarithmic
factors, not an exponential-size block array. A schoolbook substitution
has its corresponding larger cost; logarithmic product-tree depth alone
does not yield this bound.

Running the clipped dyadic cutoffs in increasing order and stopping at
the first nonunit factorial gcd has a further exact benefit. The first
successful cutoff is less than $2p$, and the preceding square-root
block sizes form a geometric sum. The total is therefore
$\widetilde O(\sqrt p\,n+\mathrm{poly}(n))$, with worst case
$\widetilde O(N^{1/4}n+\mathrm{poly}(n))$. This is a classical baseline,
not an improvement on stronger general factoring bounds already
discussed in the repository. Unlike the alternating scalar's zero set,
this factorial-gcd stopping predicate is monotone on $[0,S]$.

## 4. The compression that remains missing

The exact shift recursion

$$
                     Q_{2m}(X)=Q_m(X)Q_m(X+m)
$$

shares the polynomial family, but its two evaluations have different
arguments. A recursive descriptor does not identify those query keys.
In the explicit block interface, choosing a block length $d$ entails a
degree-$d$ array and $\lfloor B/d\rfloor$ block values; their total
size is at least $2\sqrt B-1$. This explains the square-root scale of
this representation, not a lower bound for another contraction.

For example, with
$V_b(X)=\prod_{j=0}^{b-1}(X-jm)$, the full-block product is the
resultant $\mathrm{Res}(V_b,Q_m)$. Merely naming this resultant does
not acquire it: the paid algorithm above still forms its degree-sized
data. A stronger route would contract that scalar or its proper-gcd
event while preserving the shifted-index dependence and avoiding both
large arrays. It must demonstrate a smaller paid readout; repeated
squaring of the descriptor supplies no such theorem by itself.
