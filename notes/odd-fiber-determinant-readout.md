# Public square roots from odd-dimensional order fibers

An odd-dimensional fiber of the acquired order gives public roots of
every supplied unit image, even when the defining polynomial's
derivative is not invertible modulo the input. The construction uses
Smith normal form and determinants. It extends the dimension-one
scalar readout in the [order-fiber reader](order-fiber-square-readout.md)
to every odd common fiber dimension.

After the public roots are acquired, comparison with $k$ independent
saved roots fails with probability exactly $2^{-k}$. The theorem does
not assert that a source supplies global roots or an odd fiber at a
useful rate. All of that preparation remains charged.

## 1. Input and the actual initial fiber

Use the input and public-conditioning convention of the
[order-fiber construction](order-fiber-square-readout.md#1-actual-input-and-the-private-root-law).
Thus $N=pq$ for distinct odd primes, $F\in\mathbb Z[Y]$ is monic
irreducible of degree $d$, $F(1)\equiv0\pmod N$, and
$K=\mathbb Q(\alpha)$. Supply publicly acquired rational coordinates
of $\beta_1,\ldots,\beta_k\in K$ and integer polynomials $A_i$ with
verified identities

$$
 \beta_i^2=A_i(\alpha),\qquad
 R_i=A_i(1)\bmod N\in(\mathbb Z/N\mathbb Z)^\times.
$$

The roots $\beta_i$ are integral, since their squares are integral.
They need not be global units. The saved private roots satisfy
$X_i^2=R_i$; conditional on the entire public preparation, their
$p$-signs and $q$-signs are two independent uniform vectors of length
$k$. Publicly acquired monomial rows of full rank modulo two on
independent original seeds give this law. Root acquisition, the rows,
and the choice of their order precede all private comparisons.

Acquire the actual order and ideal

$$
 \mathcal O=\mathbb Z[\alpha,\beta_1,\ldots,\beta_k],
 \qquad I_0=N\mathcal O+(\alpha-1)\mathcal O
$$

by the existing polynomial-time lattice construction. It uses the
trace-adjugate denominator bound, repeated Hermite closure under the
supplied generators, and the actual integer multiplication table;
it needs neither a maximal order nor a factorization of the
discriminant.

The two prime fibers are nonzero because multiplication by
$\alpha-1$ has determinant $(-1)^dF(1)$. The exact index operation
therefore either factors $N$ or acquires

$$
 |\mathcal O/I_0|=N^a,
 \qquad
 \dim_{\mathbb F_p}\mathcal O/(p,\alpha-1)
 =\dim_{\mathbb F_q}\mathcal O/(q,\alpha-1)=a,
 \qquad 1\le a\le d.
$$

Explicitly, the index is $p^{a_p}q^{a_q}$. Strip exact factors of
$N$; a remaining integer greater than one has gcd with $N$ equal
to a proper factor. Otherwise the number of stripped factors is
the common dimension. This is a public operation.

## 2. Acquire a basis over the composite residue ring

Fix an integer basis of $\mathcal O$ and let $H$ be a full integer
column basis matrix of $I_0$. Compute Smith normal form with its
unimodular multiplier matrices:

$$
 UHV=\mathrm{diag}(s_1,\ldots,s_d),
 \qquad 1\le s_1\mid s_2\mid\cdots\mid s_d.
$$

Every $s_j$ divides $N$, since $N\mathcal O\subseteq I_0$.
A proper invariant $1<s_j<N$ itself gives a proper factor of $N$.
In the equal-dimension case such an invariant cannot occur: the
divisibility chain cannot contain both a $p$-only and a $q$-only
invariant, whereas either kind alone would make the prime dimensions
unequal. Thus the invariants are $d-a$ ones followed by $a$ copies
of $N$.

Put $R=\mathbb Z/N\mathbb Z$ and $\mathcal B=\mathcal O/I_0$.
The last $a$ columns of $U^{-1}$ represent an acquired $R$-basis
of $\mathcal B$. In particular $\mathcal B$ is free of rank $a$
over $R$, without factoring $N$.

Let $M_i$ be the actual integer multiplication matrix of $\beta_i$
on $\mathcal O$. Conjugate it by $U$ and take the last $a$ rows
and columns modulo $N$:

$$
             T_i=(UM_iU^{-1})_{\mathrm{last}\ a,\mathrm{last}\ a}
                       \bmod N.
$$

The first $d-a$ quotient coordinates vanish; ideal stability makes
the resulting matrix the multiplication operator on $\mathcal B$.
The actual square identity and $\alpha=1$ in this quotient give

$$
                            T_i^2=R_i I_a.
$$

No reducedness assumption is needed for this matrix identity or
the determinant argument below. Split reducedness of the actual
generated fiber, used by the
[full support-tree reader](order-fiber-support-trie.md), is a separate
stronger structural fact.

## 3. Odd rank gives a public root

Take the determinant over $R$ and write $t_i=\det T_i$. Then

$$
                   t_i^2=\det(T_i^2)=R_i^a.
$$

Suppose $a=2h+1$. The verified unit $R_i$ has an acquired inverse
modulo $N$, so define

$$
                         y_i=t_iR_i^{-h}\in R.
$$

This is an explicit public root:

$$
                  y_i^2=R_i^{2h+1}R_i^{-2h}=R_i.
$$

All needed units are derived. For example,
$t_i(t_iR_i^{-a})=1$, and $y_i(y_iR_i^{-1})=1$.
The construction works in any commutative base ring with an odd
free module rank and a unit scalar $R_i$. Squarefreeness and
oddness of $N$ are used for the subsequent private comparison law,
not for this identity.

The determinant is basis independent. Replacing a publicly chosen
$\beta_i$ by $-\beta_i$ changes $y_i$ by its negative because
$a$ is odd; either public choice has the same readout law.
The case $a=1$ recovers the previous scalar retraction, but a scalar
retraction of the whole quotient is not required when $a>1$.

There is also a limited even-rank operation. If $a=2h$, then

$$
                      \epsilon_i=t_iR_i^{-h},
                      \qquad \epsilon_i^2=1.
$$

An $\epsilon_i$ distinct from both $1$ and $-1$ modulo $N$
immediately yields a proper factor by $\gcd(\epsilon_i-1,N)$.
If it is $1$ or $-1$, this formula does not supply a root of
$R_i$. No distributional assertion about these public involutions
is being made.

## 4. Exact comparison law and charged work

Condition on all public preparation, including the order, the
acquired odd dimension, and every $y_i$. The ratios $X_i/y_i$
have independent uniform signs at the two primes. The gcd
$\gcd(X_i-y_i,N)$ fails to give a proper factor exactly when
these two signs coincide. Consequently

$$
 \Pr(\text{all }k\text{ comparisons fail}
       \mid\text{complete public data with odd }a)=2^{-k}.
$$

All public roots can be acquired before any comparisons. No saved
coordinate is reused as a fresh trial, and no conditional
independence is inferred from the outcome of a previous comparison.
The initial index exits and the optional public involution exits
can only add success.

Smith normal form with its multipliers has polynomial binary cost
in the acquired integer data, as in the
[Kannan--Bachem algorithms](https://epubs.siam.org/doi/10.1137/0208040).
All matrix dimensions are at most $d$. For determinants over $R$,
choose integer representatives of the matrix entries, compute an
integer determinant by exact integer arithmetic, and reduce modulo
$N$. This avoids division by unverified units in a composite ring.
Hadamard's bound gives determinant bit length
$O(a(\log N+\log a))$. Conjugation, determinant acquisition, unit
inversion of the $R_i$, and the final gcds are polynomial in the
expanded input, including the supplied global-root coordinates.

For example, suppose a fixed $k\ge1$ is used and, conditional on
every preceding history, a fresh complete proposal has expected
charged work at most $\mu$ and reaches an acquired odd equal fiber
with probability at least $\rho>0$. The private law must hold on
that public event. Including all failed source attempts and root
acquisition, conditional-cost summation gives

$$
       \mathbb E[\text{total work}]
       \le \frac{\mu}{\rho(1-2^{-k})}
       \le \frac{2\mu}{\rho}.
$$

This uses history-uniform cost and event bounds, not independence
of a proposal's cost and success. Oddness of the actual acquired
fiber is a remaining source event. Adding further global roots
changes the generated order and can change the fiber dimension;
oddness must be tested after fixing the public root list.

## 5. Formal scope

The existing
[binary-power finite companion](binary-power-relation-readout-formalization.md)
checks the explicit odd-power square-fiber equivalence. Its inverse
sends a unit $t$ with $t^2=R^{2h+1}$ to $t/R^h$, exactly the
unit identity used above. This note introduces no new Lean module
or dependency build. The order and Smith-form acquisition, matrix
and determinant identities, private-root probability, and bit-cost
claims remain ordinary mathematics.
