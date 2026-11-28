# First physical moments from a one-overlay floor recurrence

The first moments needed by the
[odd-moment catalogue](odd-mass-moment-scale-catalogue.md) and its
[bounded-valuation extension](bounded-valuation-moment-scale-catalogue.md)
have a direct Euclidean acquisition rule for a single modular interval
predicate. It computes three coupled floor sums; no physical-domain scan
or new fixed-dimensional lattice-count implementation is needed in this
special case. This is an ordinary derivation, not an implemented or
numerically tested extension of the frozen certificate source.

## 1. Three coupled sums

For integers $r,a,b\ge0$ and $m>0$, put

$$
 y_i=\left\lfloor\frac{ai+b}{m}\right\rfloor\quad(0\le i<r),
 \qquad
 F=\sum_i y_i,\quad G=\sum_i i y_i,\quad Q=\sum_i y_i^2.
$$

All three sums are zero when $r=0$. Write
$T_r=r(r-1)/2$ and $V_r=r(r-1)(2r-1)/6$. Remove slope and offset
quotients by $a=q_am+a_0$, $b=q_bm+b_0$, with
$0\le a_0,b_0<m$. If $(F_0,G_0,Q_0)$ is the triple for
$(r,m,a_0,b_0)$, expansion of $y_i=q_ai+q_b+(y_0)_i$ gives

$$
\begin{aligned}
 F&=q_aT_r+q_br+F_0,\\
 G&=q_aV_r+q_bT_r+G_0,\\
 Q&=q_a^2V_r+2q_aq_bT_r+q_b^2r
       +2q_aG_0+2q_bF_0+Q_0.
\end{aligned}
$$

The divisions by two and six in these power sums are exact integer
divisions. The reduced triple vanishes when $a_0=0$.

Assume henceforth $r>0$, $0<a<m$ and $0\le b<m$. Set

$$
 Y=\left\lfloor\frac{a(r-1)+b}{m}\right\rfloor.
$$

If $Y=0$, the triple is zero. Otherwise define the thresholds

$$
 t_j=\left\lceil\frac{mj-b}{a}\right\rceil\quad(1\le j\le Y).
$$

They satisfy $1\le t_j\le r-1$, and $y_i\ge j$ exactly when
$i\ge t_j$. Reindexing $j=\ell+1$ gives

$$
 t_{\ell+1}=\left\lfloor
 \frac{m\ell+m-b+a-1}{a}\right\rfloor\quad(0\le\ell<Y).
$$

Thus one recursive triple $(F',G',Q')$ at arguments
$(Y,a,m,m-b+a-1)$ supplies the sums of $t_j$, $(j-1)t_j$
and $t_j^2$. Counting horizontal layers gives

$$
\begin{aligned}
 F&=rY-F',\\
 G&=YT_r-\frac{Q'-F'}2,\\
 Q&=rY^2-2G'-F'.
\end{aligned}
$$

For the middle identity, each layer contributes
$\sum_{i=t_j}^{r-1}i=T_r-t_j(t_j-1)/2$.
For the last, use $y_i^2=\sum_{j=1}^{y_i}(2j-1)$ and
$\sum_{j=1}^{Y}(2j-1)t_j=2G'+F'$. The numerator
$Q'-F'=\sum_jt_j(t_j-1)$ is even, so no rational arithmetic
or rounding is hidden.

Combining quotient removal with this reciprocal step gives an exact
recursive algorithm. The next modulus is the positive remainder $a<m$;
after the next quotient removal the denominator pair follows Euclid.
There are $O(w)$ steps for $w$-bit initial parameters, with fixed-size
arithmetic at each step and a paid unwind stack. Zero lengths and slopes
are handled before the reciprocal formula.

## 2. Atom counts and physical moments

Let $K=2^n$, $P=K/2$, and use physical points $x=2u+1$.
On a base interval $\ell\le u<t$, one overlay is

$$
 [L\le(au+b)\bmod P<U],\qquad 0\le L\le U\le P.
$$

Use nonnegative canonical $a,b$; replacing them by their residues
preserves the predicate. Put $r=t-\ell$ and $B=a\ell+b$.
For $0\le i<r$, its indicator equals the exact floor difference

$$
 \left\lfloor\frac{ai+B+P-L}{P}\right\rfloor
 -\left\lfloor\frac{ai+B+P-U}{P}\right\rfloor.
$$

Compute the triples for these two nonnegative offsets and let
$\Delta F,\Delta G$ denote their differences. The true atom has

$$
 |A|=\Delta F,\qquad
 \sum_{u\in A}(2u+1)=(2\ell+1)\Delta F+2\Delta G.
$$

The false atom is obtained by subtracting from the base interval's
cardinality and physical moment. The latter is
$(t-\ell)(\ell+t)$. These are integer quantities; reduce only the final
physical moment modulo $K$ when constructing scale candidates. An empty
band, a full band or a zero-length base interval is covered by the same
formulas and base cases.

The acquired atom moment is at most $P(K-1)<K^2$. Intermediate floor
triples for this interface have $O(n)$ bits; before cancellation, the
weighted and squared sums can have order $P^3$. With elementary
quadratic multiplication/division, $O(n)$ Euclidean steps cost
$O(n^3)$ selected bit work per base interval, and straightforward stack
retention costs $O(n^2)$ bits. All quotient removal, exact divisions,
stack operations and output must be charged in an implementation. For
$e$ base intervals the arithmetic acquisition bound is $O(en^3)$.

This replaces only the single-overlay moment-acquisition primitive.
Enumerating atom unions and moment-compatible scale lifts, acquiring
their complete overlap domains and valued rows, and finding useful
original-prefix relations remain separate paid work. Multiple overlays
retain the fixed-dimensional counting construction. Moment-derived scale
coefficients still depend on chosen endpoints, so this recurrence does
not make them admissible as fixed coefficients in the existing endpoint
seed compiler.
