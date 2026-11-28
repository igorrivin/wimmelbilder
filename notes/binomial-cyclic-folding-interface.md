# Cyclic reductions and the true binomial prefix

Let $N=pq$ with distinct odd primes $p<q$, and put
$R=\mathbb Z/N\mathbb Z$. The actual public circuit computes

$$
                    f_N(T)=(1+T)^N-1\in R[T].
$$

On a separating cutoff $p\le B<\min(2p,q)$ its true truncated jet is
$qT^p$. This follows from the [checked thin-band coefficients](semiprime-thin-binomial-band-formalization.md).
The following identities distinguish cheap cyclic reductions from an
oracle for that jet. They do not rule out further use of the special
power circuit, and no numerical computation is reported.

## 1. What a cyclic reduction acquires

For a public positive integer $r$, introduce a twist variable $a$.
Every polynomial $f(T)=\sum_k f_kT^k$ has the exact remainder

$$
 f(T)\bmod(T^r-a)
   =\sum_{i=0}^{r-1}T^i F_i(a),
 \qquad
 F_i(a)=\sum_{j\ge0}f_{i+rj}a^j.
$$

At a supplied value $a\in R$, this is a weighted fold of all the
coefficients, including those beyond $B$. Binary powering computes
$f_N\bmod(T^r-a)$ with $O(\log N)$ multiplications of degree-$O(r)$
polynomials followed by the exact replacement $T^r=a$. There is no
division. If $\mathcal M_R(r)$ pays for such polynomial arithmetic
including coefficient bit work, the work is
$O(\mathcal M_R(r)\log N)$ and the retained coefficient data have
$O(r\log N)$ bits. This is a genuine small computation when $r$ is
small; its output is the folded polynomial, not the truncated one.

The public gcd of a twist with $N$ is also available. A gcd strictly
between $1$ and $N$ already factors $N$. The remaining twists are units
or zero in $R$; zero gives ordinary degree-$r$ truncation. No inverse
of a nonunit twist is required by the reduction itself.

## 2. Blocking and truncating the twist preserves the original dimension

Keeping the first $h$ coefficients of each $F_i(a)$, for a positive
integer $h$, has the exact algebraic meaning

$$
 \boxed{\qquad
 R[a,T]/(T^r-a,a^h)\ \simeq\ R[T]/(T^{rh}).
 \qquad}
$$

The map sends $a$ to $T^r$ and fixes $T$; eliminating $a$ gives its
inverse. The $rh$ displayed basis elements $a^jT^i$, with
$0\le i<r$ and $0\le j<h$, map bijectively to
$1,T,\ldots,T^{rh-1}$. Thus the twist coefficients, or equivalently
the Hasse derivatives at $a=0$, are the old coefficients regrouped.

In this explicit representation the retained data have
$O(rh\log N)$ bits. Binary powering gives the ordinary dense bound
$O(\mathcal M_R(rh)\log N)$. Smaller blocks do not reduce the total
number of coefficients if their twist precision is increased to retain
the same prefix.

For the actual circuit $f_N$, every blocked query with $rh\le p$
returns zero: its retained positive indices are all below $p$.
Consequently any collection of independently shallow blocked queries
has this same zero outcome. To reach the exceptional coefficient by
this explicit truncation method, some retained dimension must exceed
$p$. This statement concerns the displayed coefficient representation;
it is not a lower bound against a different compressed readout.

## 3. Unit-twist residues alone do not specify a sparse low jet

There is a separate exact information issue for unit twists. Take any
finite supplied family $T^{r_i}-a_i$ with every $a_i$ a unit in $R$,
and define

$$
             M(T)=\prod_i(T^{r_i}-a_i),\qquad D=\deg M.
$$

Its constant term is a unit, so $M$ has a unique inverse as a formal
power series. For every prescribed polynomial $J$ of degree at most
$B$, set

$$
 U(T)=\bigl[M(T)^{-1}J(T)\bigr]_{\le B},\qquad H(T)=M(T)U(T).
$$

Then

$$
 H\equiv0\pmod{T^{r_i}-a_i}\quad\text{for every }i,
 \qquad
 H\equiv J\pmod{T^{B+1}},
 \qquad
 \deg H\le D+B.
$$

Thus the same complete cyclic-residue transcript is compatible with
every low jet, even if a low jet is promised to be a single nonzero
monomial. When $D+B\le N$, these examples also respect a degree-at-most-
$N$ bound. The argument does not require the supplied moduli to be
pairwise comaximal. It is an existence statement about the information
in their remainders, not a proposed cheap way to construct $U$.

The actual binomial input supplies more information than its degree and
these residues: it is the specific polynomial $(1+T)^N-1$. The examples
above are not asserted to be binomial powers. Therefore this argument
does not exclude a special-binomial reconstruction theorem. It identifies
what such a theorem must add: an acquired relation that removes the
high-degree aliases. A sparse-interpolation step cannot simply assume
that a unit-twist reduction evaluated the true sparse prefix.

The currently proved acquisition bound is still the
[factorial-block factor-or-value construction](binomial-factorial-block-acquisition.md).
Unit-twist folding is a cheap additional query, while twist jets give an
exact blocking identity. Neither identity by itself supplies the missing
polynomial-cost prefix contraction.
