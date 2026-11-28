# Dyadic cancellation acquires a short exact decomposition

For odd $N$, write $K_m(S,T)$ for the parity of the pairs
$ab\equiv N\pmod{2^m}$ with odd $a\in S$ and $b\in T$.
An arbitrary pair of ordinary intervals admits a polynomially acquired
expression as a constant, $O(m)$ matched-mask root parities, and $O(m)$
explicit cross-half interval parities. The residual parities still have to
be evaluated. Their number is small; their individual acquisition costs
need not be.

The implementation is
[`inverse_dyadic_cancellation.py`](../code/inverse_dyadic_cancellation.py).
It acquires this expression without calling a chart counter, a root solver,
or a factorization routine. Its output has no answer field. Root terms and
residual rectangles are explicit obligations, combined by XOR, including
any overlaps between different terms.

## 1. The exact half-period identity

Let $m\ge2$, $M=2^m$, and $H=M/2$. For odd $x<H$, put

$$
 y=Nx^{-1}\bmod H,\qquad
 e=\left\lfloor (Nx^{-1}\bmod M)/H\right\rfloor.
$$

The square-zero shift gives

$$
 f_N(x+H)=f_N(x)+H\pmod M.
$$

Indeed $(x+H)^{-1}=x^{-1}-Hx^{-2}$ modulo $M$, and the odd
coefficient of $H$ equals one modulo two. Thus the two images are
$y+eH$ and $y+(1-e)H$.

For any masks $S,T$, let $S_0,S_1,T_0,T_1\subset[0,H)$ be their
lower and upper slices, shifting each upper slice down by $H$. Set
$A=S_0\mathbin{\triangle}S_1$ and
$B=T_0\mathbin{\triangle}T_1$. The contribution of the pair
$x,x+H$ is, over $\mathbb F_2$,

$$
 S_0(x)T_0(y)+S_1(x)T_1(y)+eA(x)B(y).
$$

Consequently

$$
 K_m(S,T)=K_{m-1}(S_0,T_0)+K_{m-1}(S_1,T_1)
          +K_m(A,H+B).
$$

This identity exposes the otherwise missing high inverse bit. It does not
silently discard it.

For odd $a$, $(1+H)a=a+H\pmod M$. The scaled-involution theorem
therefore gives

$$
 R_m(A)=K_m(A,H+A)
 =\#\{a\in A:(1+H)a^2\equiv N\pmod M\}\pmod2.
$$

Writing $D=A\mathbin{\triangle}B$ yields the acquired recurrence

$$
 \boxed{K_m(S,T)=K_{m-1}(S_0,T_0)+K_{m-1}(S_1,T_1)
                   +R_m(A)+K_m(A,H+D).}
$$

The last rectangle may involve unions. It is expanded bilinearly into
ordinary interval rectangles; all sums remain XOR sums. The root term is
one query with membership in the entire union $A$, not a count of its
components.

## 2. A linear number of acquired pieces

The representation uses odd-residue indices: $[l,u)$ denotes the odd
integers $2j+1$ for $l\le j<u$. An ordinary integer interval $[L,U)$
has exactly the same unit mask as the index interval
$[\lfloor L/2\rfloor,\lfloor U/2\rfloor)$. This removes endpoint
ambiguities at zero, even endpoints, and negation.

At a nonterminal node, $S_0,S_1$ are each intervals, so $A$ is a union
of at most two intervals. Likewise $B$ has at most two, and $D$ at most
four. Thus the node emits at most eight residual rectangles and one
root term. Adjacent XOR pieces are merged canonically; their endpoints
are not assumed to survive as separate pieces.

Only the two smaller-modulus diagonal terms recurse. Empty masks stop.
If one side is the entire unit group, the count equals the cardinality
of the other side, since inversion is a permutation. This also handles
$m=1$: there is only one unit, so every nonempty interval mask is full.
A further exact shortcut recognizes target masks equal to the source
under one of the four scales

$$
 1,\quad -1,\quad 1+2^{m-1},\quad -1-2^{m-1}.
$$

These are negation and half-turn images, acquired by a constant number
of endpoint operations. The corresponding rectangle becomes a root
term. In particular every pair of full aligned quarters is in this
family, for $m\ge2$; degenerate empty unit masks are already covered.

To bound the recursion, view the original odd-index range as a binary
interval tree. A node that does not stop at an empty or full side must
contain an endpoint of each original interval strictly inside its block.
At any depth at most two disjoint blocks can contain endpoints of one
fixed interval. Hence there are at most two nonterminal nodes per depth,
at most $2m$ split nodes, and at most $4m+1$ visited nodes. The matched
shortcut can only reduce these numbers. The algorithm therefore emits
at most $16m$ residual rectangles and $4m+1$ root terms. These deliberately
loose bounds include all base cases.

Constructing the descriptors needs $O(m^2)$ elementary bit work and
storage: there are $O(m)$ records of $O(m)$ bits and only a constant
number of interval operations per node. Reading an unreduced $B$-bit
numerator adds $O(B)$ work; the shape decomposition otherwise depends
only on the interval endpoints. It is valid for every odd numerator.

Evaluating all acquired root terms with the earlier root algorithm costs
at most $O(m^3)$ elementary bit work, since there are $O(m)$ terms,
each of width at most $m$, with constant-size membership descriptions.
The implementation records zero actual root calls because this stage
acquires their descriptors only. Its work fields distinguish root
obligations from calls, count visited nodes and stored interval endpoints,
and give a deliberately loose bit-work model bound. They are not CPU or
physical-memory measurements.

For each residual rectangle $I_j\times J_j$ at width $m_j$, the existing
chart bound is

$$
 L_j\le\min\left(2^{\lceil m_j/2\rceil-1},
                       \#(I_j\cap\text{odd}),
                       \#(J_j\cap\text{odd})\right).
$$

Using that chart evaluator gives the conditional total bound

$$
 O\!\left(B^2+m^3+\sum_j(L_j+1)m_j^3\right).
$$

The $B^2$ term suffices to reduce the numerator once at the largest
modulus; smaller reductions are truncations. Neither the linear number
of residuals nor the polynomial descriptor cost bounds the sum above
by a polynomial. Alternative certified residual evaluators can replace
the chart cost term without changing this decomposition identity.

## 3. Why this is not yet a shrinking solver

For a source entirely in the lower half and a target entirely in the
upper half, both diagonal children are empty. The recurrence becomes
root peeling on the same modulus. Its residual can contain the original
rectangle and can be wider. For example at width six, the source
$[0,8)$ and target $[40,48)$ produce a residual target $[32,48)$ after
adjacent XOR intervals merge. The implementation leaves that residual
explicit; it does not recurse indefinitely on it.

Thus the new theorem is an acquired decomposition and an explicit cost
formula. It does not assert a strict progress theorem for arbitrary
rectangles. The missing theorem must exploit the remaining cross-half
structure, bound their summed acquisition cost, or supply useful
conditional success/progress bounds for a different residual evaluator.

## 4. A stronger eight-point identity

There is also an exact global symmetry for $m\ge6$. Put $h=2^{m-3}$.
For every odd $a$ and every integer $j$,

$$
 f_N(a+jh)=f_N(a)-Njh\pmod{2^m}.
$$

The perturbation is square-zero because $2m-6\ge m$, and
$a^{-2}\equiv1\pmod8$. Expanding the inverse therefore replaces
$-Njh a^{-2}$ by $-Njh$. This is an eight-point affine fiber acquired
without a separate low-residue chart. The carry from a lower inverse
representative into those eight positions remains input dependent.
The identity alone does not supply the parity of an arbitrary masked
fiber sum over all lower representatives; that sum is not claimed here.

## 5. Bounded checks and large acquisition controls

The checker and declaration are linked below. Literal inverse maps check
the complete XOR expression, not just the validity of individual roots.
Arbitrary masks separately test the half-fiber identity and the peeled
recurrence. The eight-point symmetry is checked on complete small
fibers. The recorded large controls acquire complete descriptors for
actual saved 2048-/4096-bit public integers, including the intervals of
the public initial factor query and its first left-half refinement.
They make no residual queries and report no factor or full parity.

[Checker](../code/check_inverse_dyadic_cancellation.py),
[declaration](../code/results/inverse-dyadic-cancellation-declaration.json),
[result summary](../code/results/inverse-dyadic-cancellation-summary.json),
[complete compressed certificates](../code/results/inverse-dyadic-cancellation-checks.json.gz), and
[preserved initial checker attempt](../code/results/inverse-dyadic-cancellation-initial-attempt.json).

The corrected pass checks 10,393 complete literal interval answers, 640
arbitrary-mask identities, 3,968 individual half-fiber identities, and
4,960 eight-fiber values. It creates eight large decompositions. Including
the preserved initial pass, there were 20,794 decomposition calls in total;
only eight were large, and no root or residual counter was called by the
decomposition producer. The checker enumerates roots literally in its
small reference calculations.

| Input bits | Shape | Modulus bits | Acquired nodes | Root terms | Residual rectangles | Acquisition seconds |
|---:|---|---:|---:|---:|---:|---:|
| 2048 | Initial factor interval | 3072 | 2051 | 2050 | 2051 | 0.0394 |
| 2048 | First left-half interval | 3072 | 2052 | 2051 | 2052 | 0.0344 |
| 2048 | Matched quarters | 2048 | 1 | 1 | 0 | 0.000031 |
| 2048 | Long skew intervals | 2048 | 11 | 7 | 12 | 0.000201 |
| 4096 | Initial factor interval | 6144 | 4099 | 4098 | 4099 | 0.1040 |
| 4096 | First left-half interval | 6144 | 4100 | 4099 | 4100 | 0.1039 |
| 4096 | Matched quarters | 4096 | 1 | 1 | 0 | 0.000050 |
| 4096 | Long skew intervals | 4096 | 11 | 7 | 12 | 0.000289 |

These are construction times, excluding serialization and any evaluation
of root or residual terms. The conservative sum of residual chart-leaf
bounds is about 1,030 times the original bound for the 2048-bit initial
factor query and 2,054 times the original bound for the 4096-bit one.
That comparison does not measure actual chart work, but it prevents an
unjustified claim that this decomposition already improves the available
worst-case bound.

An additional [endpoint certificate auditor](../code/audit_inverse_dyadic_certificates.py)
reconstructs the entire eight large certificates from original interval
intersections and independently computed XOR cells. It imports no producer,
root solver, or chart counter. Its
[result](../code/results/inverse-dyadic-certificate-audit.json) checks the
global dyadic blocks, all matched images, each root obligation, every
residual rectangle and overlap, constants, and the linear node bound.
It evaluates no large inverse-rectangle parity.

The complete original JSON is 110,235,840 bytes. Deterministic gzip
preserves its exact bytes in a 24,440,548-byte artifact; the summary binds
both hashes. Compression and the certificate audit perform no additional
producer calls.

The initial declared execution passed all literal identities, then stopped
at an overly strict obstruction assertion: it expected an identical
residual interval descriptor, although canonical XOR merging joined that
interval to its adjacent matched interval. The correction tests
containment instead. No producer source changed. The final result keeps
both runs' call totals, and the large measurements began only in the
corrected execution.

```sh
python3 code/check_inverse_dyadic_cancellation.py
python3 code/audit_inverse_dyadic_certificates.py
```

These commands write fixed result paths, so use a disposable checkout
when preserving the frozen records. The first writes the full uncompressed
result; the second checks the committed compressed certificates.
Acquisition times are measured once and are not deterministic replay claims.
