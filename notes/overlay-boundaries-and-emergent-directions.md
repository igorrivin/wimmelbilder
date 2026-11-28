# Overlay boundaries, emergent directions and an exact kernel quotient

Multiplying the sparse boundary operators of two masks need not give a
sparse boundary for their intersection. Even one modular overlay can force
an exponential boundary for every product of unit-direction differences.
An emergent nonunit direction can nevertheless recover a short exact
description. The associated kernel must be retained, not discarded.

There is a positive conditional all-scale primitive: if a small common
difference operator and the sparse boundaries of the actual atoms are
acquired, an explicit polynomial candidate catalogue suffices modulo an
acquired zero-valued kernel square. This note does not prove that arbitrary
fixed-overlay partitions possess such a small common operator. It reports
no implementation or numerical experiment.

## 1. A one-overlay obstruction to unit-direction boundaries

Work in $\mathbb Z[X]/(X^P-1)$ with $P=2^m$, $m\ge3$, using odd
indices $0\le u<P$. Put $a=1+P/2$. Then $a^{-1}=a\pmod P$.
Intersect the base interval $[0,P/2)$ with its affine pullback
$[(au\bmod P)<P/2]$. For even $u$, multiplication fixes $u$; for
odd $u$, it adds $P/2$. Thus the intersection is exactly

$$
 F(X)=\sum_{j=0}^{P/4-1}X^{2j}.
$$

The two individual masks have two-point boundaries in directions $1$
and $a$. But their proposed product operator gives

$$
 Q=(1-X)(1-X^a)F.
$$

Its coefficient is $2$ at zero, $-1$ at every odd index, $+1$ at every
other even index except $P/2$, and zero at $P/2$. Hence it has exactly
$P-1$ nonzero integer coefficients.

This is not repaired by choosing different unit directions. For any
$d\ge0$ and any odd $s_1,\ldots,s_d$, put
$Q_d=\prod_j(1-X^{s_j})F$. Evaluation at $-1$ is well-defined because
$P$ is even, and

$$
                         Q_d(-1)=2^dP/4.
$$

Every circular coefficient of $Q_d$ has absolute value at most $2^d$,
by its signed $2^d$-translate expansion. Therefore

$$
                       |\mathrm{supp}(Q_d)|\ge P/4.
$$

By contrast, the emergent direction two gives the exact sparse identity

$$
                         (1-X^2)F=1-X^{P/2}.
$$

The difficulty is therefore the direction family, not a proof that this
atom lacks a compact description.

## 2. Exact integration retains the coset kernel

For $\Delta_d f(u)=f(u)-f(u-d)$ and nonzero $d\bmod P$, write
$g=\gcd(d,P)$. Its kernel consists exactly of functions constant on each
residue class modulo $g$. A sparse boundary $B=\Delta_d f$ plus the
$g$ anchor values $f(0),\ldots,f(g-1)$ determines $f$ exactly: along
each cycle, add the successive boundary values in its $d$-step order.
Map a boundary index to its residue and cycle rank, sort the sparse
events, and retain their cumulative values. This gives a representation
of size $O(|\mathrm{supp}B|+g)$, with index arithmetic and sorting paid.
Alternatively exact counts on each cycle determine the integration
constant by an exact division by its cycle length.

For the displayed example, $g=2$, $f(0)=1$ and $f(1)=0$. Those two
constants and the two boundary events recover the complete mask, preserving
every prefix restriction. No domain enumeration is needed. If $g$ grows,
the constants are not free: they must be explicitly acquired or have their
own paid compressed representation. Merely restricting anchors to the
first $g$ indices does not reduce all original modular coefficients to a
smaller modulus.

For a nonempty product of nonzero differences on a dyadic circle, let
$g=\max_j\gcd(d_j,P)$. Its kernel is still exactly the functions periodic
modulo $g$. Indeed the translation operators diagonalize on the cyclic
characters; the sets on which each factor vanishes are nested because
their orbit counts are powers of two. Their union is the zero set of the
factor with largest $g$. This also follows over $\mathbb Q$ by the
corresponding cyclotomic factors, so it applies to integer coefficients.

## 3. A complete catalogue when a common sparse boundary is acquired

Return to physical odd residues modulo $K=2P$, and let $U$ be the binary
space of a full partition into $E$ nonempty atoms $A_i$. Suppose a finite
number $r\ge1$ of nonzero directions $d_1,\ldots,d_r$ on the odd-index
circle and the following integer circular polynomials have been acquired
exactly. The directions need not be odd:

$$
 D(X)=\prod_{j=1}^r(1-X^{2d_j}),\qquad
 S_i(X)=D(X)\sum_{x\in A_i}X^x.
$$

Let $T=\mathrm{supp}D$ and $S=\bigcup_i\mathrm{supp}S_i$, of sizes
$a$ and $b$. Polynomial coefficients, support lists and their correctness
are part of the paid input, together with the factor list. Fixed $r$
permits direct expansion of $D$; more generally $r=O(\log n)$ does so in
polynomial size when $n=\log_2K$. Larger $r$ is allowed if the sparse
product and atom boundaries are acquired with their full cost charged.
No factor-count assumption by itself bounds the atom-boundary support $b$.
Coefficients of $D$ have at most $r+1$ bits, and those of $S_i$ at most
$r+2$ signed bits. Computing $g$ below costs polynomial work in $r,n$.

Put $g=\max_j\gcd(d_j,P)<P$ and let $V_g$ be the functions on odd
residues whose odd-index values are periodic modulo $g$. Multiplication
by an odd unit preserves $V_g$. The kernels of $D(X)$, $D(X^\gamma)$
and their product, on odd-supported integer functions, are all $V_g$.
Here the kernel statement means the integer-valued part of the rational
periodic function space. **All difference operators, supports and collision
arguments are over the integers.** They are not computed in the binary
circular ring, whose nilpotents can give a larger kernel. Below,
$W=U\cap V_g$ denotes the binary functions having that actual periodicity,
not the kernel of the reduction of $D$ modulo two.

Suppose an atom union $A$ has the atom-union image $B=\gamma A$ and
$1_A\notin V_g$. Write $F_A,F_B$ for their physical generating
polynomials and $S_A=DF_A$, $S_B=DF_B$. Then

$$
                  D(X)S_A(X^\gamma)=D(X^\gamma)S_B(X).
$$

Both sides are nonzero by the kernel statement. At some exponent with
nonzero aggregate coefficient there is a term from each side. Their
exponents have the form

$$
            t+\gamma s=s'+\gamma t'\pmod K,
            \qquad t,t'\in T,\quad s,s'\in S.
$$

Every exponent in $T$ is even and every exponent in $S$ is odd.
Consequently $s-t'$ and $s'-t$ are odd, giving the unique candidate

$$
                  \gamma=(s'-t)(s-t')^{-1}\pmod K.
$$

Enumerating these **at most $a^2b^2$** candidates therefore captures
every scale whose actual aligned domain has a vector outside $V_g$.
There is no enumeration of the $2^E$ atom unions: every union boundary
has support inside the single acquired set $S$. Internal cancellation
within one side is allowed; nonvanishing ensures that some surviving
coefficient has a term on both sides. Each proposed scale still requires
its actual overlap graph and valued-row acquisition.

The omitted domains have a cheap exact treatment for this readout task.
Acquire $W=U\cap V_g$ by the graph on the $E$ atoms whose edges record
nonempty overlaps under odd-index translation by $g$. A coefficient
function is fixed by that translation precisely when its atom coefficients
agree across every edge. Graph components therefore give an actual basis
of $W$, of dimension at most $E$. For fixed modular overlays, each overlap
is another fixed-dimensional count; there is no enumeration of $g$ residue
classes.

For $f,h\in V_g$, their values depend only on physical residues modulo
$2g$. Each such odd residue has $P/g$ lifts modulo $K$, and that number
is even because $g<P$ is a proper power-of-two divisor. Hence

$$
                              \kappa_N(f,h)=0.
$$

Add the explicitly acquired zero-valued family $W\otimes W$ to the
baseline. Every scale omitted by the candidate catalogue has
$D_\gamma(U)\subseteq W$, and its image masks also belong to $W$;
all its diagonal and polar rows are already in that zero family. Thus
the candidate menus plus $W\otimes W$ have exactly the same span and
values as **all** scale menus plus that same declared zero family.
Original safe query masks and tensors stay unchanged. This does not
discard kernel coordinates or silently project a valued row.

The full cost includes acquisition of $D,S_i$, support union, inverses,
deduplication, at most $a^2b^2$ complete graph/readout acquisitions, the
translation graph for $W$, and elimination. For fixed overlay count $k$,
the subsequent work is polynomial in $n,E,r,a,b$ and the acquired
coefficient bit lengths. If the sparse-input acquisition also has
polynomial paid work, this is a polynomial all-scale acquisition theorem
after the stated zero-baseline enrichment.
It establishes completeness, not useful prefix progress.

## 4. What remains for general overlays

The one-overlay example shows why unit-direction boundary discovery alone
cannot establish this hypothesis. A short rational generating-function
decomposition also does not automatically give a small common difference
operator: multiplying many different denominators can create exponentially
many terms, and those denominators need not be intrinsic to the mask.

There is an exact product-rule diagnosis. For two masks $f,h$, translations
$\tau_d$ and differences $\Delta_d=1-\tau_d$,

$$
\begin{aligned}
\Delta_r\Delta_s(fh)
={}&(\Delta_r\Delta_s f)h
 +(\tau_r\Delta_s f)(\Delta_r h)\\
 &+(\tau_s\Delta_r f)(\Delta_s h)
 +(\tau_{r+s}f)(\Delta_r\Delta_s h).
\end{aligned}
$$

If $\Delta_r f$ and $\Delta_s h$ each have two-point support, all terms
except the second are supported on at most eight translated endpoint
positions in total. The remaining product can be dense, as above. It is
an exact sum of four shifted mask intersections, so retaining it preserves
the whole function, but calling it a sparse endpoint list would be wrong.

The next positive question is whether actual prefix-overlay families admit
an acquired small collection of emergent directions and small common
boundary support, perhaps with the zero kernel treated as above. The
conditional catalogue supplies the exact payoff of such a theorem. General
fixed-overlay completeness has not been inferred from compact descriptors
alone.
