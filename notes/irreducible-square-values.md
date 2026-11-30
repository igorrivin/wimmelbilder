# Irreducible polynomials with square-valued corrections

The correction factors in the shared-determinant construction can all
be literal integer squares. The auxiliary irreducible polynomial is
sampled after choosing those squares. The complete expected trial count
is at most $2d$, even when the number of prescribed value classes is
as large as the degree.

This is a finite-field sampling theorem. It does not assert that the
resulting product is a square in the number field.

## 1. Inputs and sampling theorem

Let $q$ be an odd prime, $d\ge2$, and $0\le m\le d$, with

$$
                             q\ge144d^2.
$$

Supply distinct $t_1,\ldots,t_m\in\mathbb F_q$ and nonzero
$A_1,\ldots,A_m\in\mathbb F_q$. There is an algorithm using
polynomial expected work in $(d,\log q)$ that returns a monic
irreducible polynomial $h\in\mathbb F_q[T]$ of degree $d$ and
nonzero $s_i\in\mathbb F_q$ satisfying

$$
                              h(t_i)=A_i s_i^2.
$$

Its polynomial output is uniform among the monic irreducibles
satisfying these quadratic-character conditions. One trial needs
only polynomial work and succeeds with probability at least
$1/(2d)$.

## 2. The implemented distribution

Draw the $s_i$ independently and uniformly from $\mathbb F_q^\times$.
Put

$$
 L(T)=\prod_{i=1}^m(T-t_i).
$$

Interpolate the unique polynomial $R$ of degree below $m$ with

$$
                         R(t_i)=A_i s_i^2-t_i^d.
$$

Draw $f$ uniformly among polynomials of degree below $d-m$, and set

$$
                            h=T^d+R+Lf.
$$

When $m=0$, take $R=0$; when $m=d$, take $f=0$.
Test $h$ for irreducibility and repeat a failed trial.

For each allowed nonzero value at a node, exactly two choices of
$s_i$ give that value. Interpolation and the free polynomial
therefore sample uniformly the complete allowed monic family

$$
 \mathcal H=\{h:\deg h=d,\ h\text{ monic},\
                    h(t_i)/A_i\in\mathbb F_q^{\times2}\}.
$$

Its cardinality is exactly

$$
                 |\mathcal H|
                    =q^{d-m}\left(\frac{q-1}{2}\right)^m
                    \le\frac{q^d}{2^m}.
$$

The algorithm samples this family directly. It does not reject
unrestricted polynomials until $m$ character tests happen to pass.

## 3. Counting irreducibles in that family

Write $Q=q^d$, let $\chi_q,\chi_Q$ be the quadratic characters
extended by zero, and put $\varepsilon_i=\chi_q(A_i)$.
For an element $\alpha\in\mathbb F_Q$ of exact degree $d$, its
monic minimal polynomial $h_\alpha$ satisfies

$$
 h_\alpha(t_i)
        =\mathrm{Nm}_{\mathbb F_Q/\mathbb F_q}(t_i-\alpha),
 \qquad
 \chi_q(h_\alpha(t_i))=\chi_Q(t_i-\alpha).
$$

The character identity follows directly from
$\mathrm{Nm}(z)=z^{(Q-1)/(q-1)}$. Thus the required condition on
$h_\alpha$ is $\chi_Q(t_i-\alpha)=\varepsilon_i$ for every $i$.

Consider the nonnegative weight

$$
 W(\alpha)=2^{-m}\prod_{i=1}^m
                      (1+\varepsilon_i\chi_Q(t_i-\alpha)).
$$

It lies between zero and one. Away from the $t_i$, it is the
indicator of the required complete character pattern.
Expand the product and apply the quadratic Weil bound to each
nonempty subset of linear factors. Each such product is squarefree
and is not a scalar times a square. The resulting estimate is

$$
 \sum_{\alpha\in\mathbb F_Q}W(\alpha)
                  \ge\frac Q{2^m}-\frac m2\sqrt Q.
$$

Here the deliberately loose factor $m/2$ follows from summing the
subset degrees; the number of terms is used only in the proof.
The character estimate is stated, with precisely these hypotheses,
in Babai--Gál--Wigderson,
[Theorem 3.7, p.14](https://people.cs.uchicago.edu/~laci/papers/span1.pdf).
The original theorem is due to
[Weil, 1948](https://doi.org/10.1073/pnas.34.5.204).

Every element of degree below $d$ lies in a proper subfield.
There are at most $d-1$ possible proper subfield degrees, each
at most $d/2$, so their union has size at most
$(d-1)\sqrt Q$. This includes every $t_i$, because $d\ge2$.
Since $0\le W\le1$, deleting that union leaves at least

$$
                  \frac Q{2^m}
                         -\left(d+\frac m2\right)\sqrt Q
$$

elements of exact degree $d$ with the required pattern.
Each allowed irreducible has exactly $d$ such roots. If $I$ is
the number of allowed irreducibles, then

$$
 I\ge\frac Q{d2^m}
                  -\frac{d+m/2}{d}\sqrt Q.
$$

Our numerical hypothesis gives

$$
 \sqrt Q\ge(12d)^d
                  \ge2^{m+1}(d+m/2).
$$

Consequently

$$
                 I\ge\frac Q{d2^{m+1}},
 \qquad
                 \frac I{|\mathcal H|}\ge\frac1{2d}.
$$

## 4. Complete work and literal square corrections

Sampling field elements, interpolation, multiplication and
irreducibility testing have polynomial bit cost in $(d,\log q)$.
No extension field of size $Q$ is enumerated or constructed by
the sampling algorithm. It appears only in the counting proof.
The expected number of trials is at most $2d$.

For primitive integer points $P_i=(a_i,b_i)$ whose reductions
have distinct slopes, let

$$
 D_i=\left|\prod_{j\ne i}(a_i b_j-a_j b_i)\right|,
 \qquad A_i=D_i b_i^{-d}\pmod q.
$$

Choose $q$ avoiding all denominators and determinants.
Lift each returned $s_i$ to an integer in $\{1,\ldots,q-1\}$ and
set $c_i=s_i^2$ as an integer, rather than reducing its square
back to a least residue. Then

$$
 1\le c_i<q^2,\qquad
              b_i^d h(a_i/b_i)\equiv D_i c_i\pmod q.
$$

All correction values have known square roots. In the source
application the numerical value of $q$ is polynomial in the written
input length, so trial division of $s_i<q$ and doubling its
exponents supplies the factor records in polynomial work.
The determinant-product identity gives

$$
 \prod_i(D_i c_i)
   =\left(\prod_{i<j}|a_i b_j-a_j b_i|\ \prod_i s_i\right)^2.
$$

The shared-determinant completion can therefore impose its exact
integer target values while preserving the chosen irreducible
reduction. Its further degree restriction $m\le d-1$ belongs
to that completion, rather than to the finite-field sampler.
Call a rational prime good when it divides neither the raw content,
the primitive leading coefficient, nor the primitive defining
polynomial discriminant. This also excludes primes dividing the
index of the written order. At good
primes, square corrections contribute even valuations to each
corresponding linear atom. The shared determinant factors pair
the remaining good-prime contributions. The excluded primes and
the global squareclass still require their own arithmetic analysis.

The finite symmetric-product identity is checked in
[SharedDeterminantProduct.lean](../formalization/Wimmelbilder/SharedDeterminantProduct.lean).
[SquarePatternCount.lean](../formalization/Wimmelbilder/SquarePatternCount.lean)
checks the literal mask, powerset expansion and selected-set count
with character-sum and exceptional-set bounds as explicit hypotheses.
Its rational bound is $|A|/2^m-mH-|B|$, which is weaker than the
constant in Section 3 and still sufficient at $q\ge144d^2$.
One may take $H=\lceil\sqrt Q\rceil$.
Weil's bound, the proper-subfield estimate, the
extension-field/minimal-polynomial correspondence and the complete
sampling complexity are ordinary proofs above.
