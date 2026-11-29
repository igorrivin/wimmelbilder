# Small-prime recognition without writing the full base

The bottom-base predicates have an unconditional implementation that
does not enumerate every prime at most $B$. It acquires verified
small-prime factors and their multiplicities, with an arbitrarily small
probability of omitting a factor. At the current bottom cutoff, its
per-query cost is subleading on the complete one-third scale.

This does not supply a smaller retained relation-rank bound or a cheap
recognizer at the much larger private-coordinate cutoff. No improved
complete factoring bound is claimed here.

## 1. The primary algorithm and an exact output certificate

Lenstra, Pila and Pomerance,
[A hyperelliptic smoothness test, I, Corollary 1.2, page 397](https://math.dartmouth.edu/~carlp/hyperI.pdf),
give an unconditional probabilistic algorithm which, for an integer
$x$ above a fixed effective base-case threshold and $B\ge3$, runs in
time at most

$$
 L_B[2/3,c_1](\log x)^3
$$

and obtains all prime factors of $x$ at most $B$ with probability at
least one half. Here $c_1$ is fixed and
$L_B[2/3,c_1]=\exp(c_1(\log B)^{2/3}(\log\log B)^{1/3})$.
Theorem 1.1 on that page is the underlying least-prime-factor result;
the order-distribution theorem is proved in their
[second paper, Theorem 1.1](https://people.maths.ox.ac.uk/pila/HyperII.pdf).
Use direct exact handling for the fixed small inputs and for $x=1$.

Run the bounded procedure independently $L\ge1$ times. Check every
reported prime by deterministic primality testing and exact division,
discard duplicates and any reported prime above $B$, and retain the
union $\mathcal P$ of the verified prime divisors. Divide out their
full multiplicities to acquire

$$
 g=\prod_{p\in\mathcal P}p^{v_p(x)},\qquad c=x/g.
$$

These are literal exact divisions. On every tape, the stored prime
list proves that $g\mid x$, every prime of $g$ is at most $B$, and
$\gcd(c,g)=1$. There are at most $\mathrm{bitlength}(x)$ distinct
retained primes and at most that many successful divisions counted
with multiplicity. Verification, union formation and division add
only polynomial factors to the cited bound.

If any run found all the required primes, then $g$ is the complete
$B$-smooth part of $x$. Independence of the fresh random tapes gives

$$
 \Pr\bigl(g\ne\text{the complete }B\text{-smooth part of }x\bigr)
                                                        \le2^{-L}.
$$

The output is not assumed to include a certificate that $c$ is
$B$-rough. Its completeness event need not be recognizable.

There are two different predicate guarantees:

* **Smoothness:** accept exactly when $c=1$. Every acceptance has a
  verified complete prime factorization with all primes at most $B$.
  There is no false acceptance; a smooth input can be rejected only
  on the completeness-failure event.
* **Roughness:** report that $x$ has no prime factor at most $B$
  exactly when $g=1$. A genuinely rough input always passes. An
  input with a small prime can falsely pass, with probability at
  most $2^{-L}$. Finding any such prime certifies rejection.

The same operation can test the current operand for small prime
factors: a verified proper factor ends that call successfully.
Its absence is handled by the probability argument, not by an
unproved roughness certificate.

## 2. A finite cap and adaptive coupling

Let $n$ bound the bit lengths of all tested integers. Put
$b_B=\mathrm{bitlength}(B)$ and

$$
 t_B=\left\lceil\sqrt[3]{b_B^2\,\mathrm{bitlength}(b_B)}\right\rceil.
$$

The primary bound is dominated by $2^{C t_B}n^C$ for a fixed
integer $C$ determined by that algorithm. Thus the complete repeated
procedure has an executable bound

$$
                         L\,2^{C t_B}n^C.
$$

Integer cube roots and all exponents in this cap are computed exactly.
The fixed effective base cases do not require an input-dependent
analytic threshold. No prime product through $B$ is constructed.

Suppose one epoch invokes at most a public deterministic ceiling
$K\ge1$ of these procedures. For each call use

$$
                   L=\mathrm{bitlength}(128K)+n.
$$

Condition on the complete history immediately before a call. Its
input is then fixed and its new random tape is independent, so the
same failure bound $2^{-L}$ applies. Padding unused call positions
gives

$$
        \Pr(\text{any incomplete small-prime list in the epoch})
                     \le K2^{-L}<2^{-n}/128.
$$

Couple the new program to exact small-prime predicates using the same
other random blocks. Reserve separate blocks for each possible
recognizer call, so skipped calls do not shift later field or private
draws. Until the first incomplete list, their predicates, accepted
points and saved factor lists agree. This proves the comparison even
when a query depends on earlier outcomes. It requires no independence
between the epoch's cost and success.

This is a coupling of two candidate processes. The private-root law
has a stronger, exact statement: on every tape, all these operations
use only public operands and fresh public coins. If an operand depends
on a saved private root, it does so only through that root's public
square. Hence selection by the new predicates preserves the complete
conditional root fiber even on completeness-error tapes. The coupling
is needed to transfer the arithmetic success proof, not this fiber law.
Every returned final factor is still checked by exact division.

The existing checked
[`CappedMeanDrift.finite_oracle_failure_union`](../formalization/Wimmelbilder/CappedMeanDrift.lean)
provides the finite first-discrepancy union argument along an adaptive
exact path. The existing
[`BatchedSmoothPart`](../formalization/Wimmelbilder/BatchedSmoothPart.lean)
checks base-supported gcd and residue arithmetic. These are reusable
finite components; neither formalizes the external LPP algorithm,
its probability guarantee, or the runtime comparison above.

## 3. Application to the retained descent

Use the November 26, 2026
[pinned source](https://crypto.sjtu.edu.cn/factoring.pdf), SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9,
with the current [complete parameters](elementary-smoothness-density-retuning.md).
Source (A.3) tests a rational cofactor for $B$-smoothness and
a point denominator for $B$-roughness. The top rational cofactor
is $-G(P)/p$; internally it is $-G(P)$. Their positivity and
integer division checks precede this routine. The resulting verified
smooth factor lists supply exactly the rational correction exponents
used in source (E.26)--(E.27).

The existing geometry enforces polynomial input bit lengths:
current-input preprocessing uses $N$ itself, private coordinates are
at most $\lceil\sqrt{2N}\rceil$, rational values and denominators
are below $N$ in the admitted range, and raw form values obey their
separate smaller-input cap. Enlarging $n$ by a fixed additive constant
covers the stated ceilings.

For these replacements, and optional $B$-roughness screening of both
private coordinates, a sufficient ceiling is

$$
                      K=1+2R_{\rm broad}+2P_{\rm raw}.
$$

The first term pays current-input small-prime preprocessing. There are
at most two optional screens per private attempt and two bottom-base
predicates per raw point proposal. Unused positions remain charged.
The broad-coordinate screens are sound rejection tests because every
accepted broad prime exceeds $B$; they do not establish acceptance.
All other private-coordinate and raw-value factorizations remain
charged as before.

For this fixed program, $\log K=O(\Lambda)$, so $L$ has polynomial
size in $n$. With $d\asymp(n/\log n)^{1/3}$ and
$B=2^{100d\,\mathrm{bitlength}(n)}$,

$$
 t_B=O\!\left(n^{2/9}(\log n)^{7/9}\right)=o(\Lambda),
 \qquad \Lambda=(\log N)^{1/3}(\log\log N)^{2/3}.
$$

The complete work of these $K$ calls is therefore
$K\exp(o(\Lambda))$. The coupled ideal success probability loses
at most $2^{-n}/128$ per epoch, uniformly in its reached history.
This leaves a positive constant epoch probability. The existing
finite backup still handles excluded small operands and termination.

Source (F.9) explicitly pays for constructing the full bottom
primorial and scanning it. Those particular predicate operations no
longer need that object. This does not delete another consumer's base
work without review. The source's on-discovery column rule after
(E.27) can register the actually observed primes and ideals from
complete accepted factor lists, but its guaranteed ceiling still
contains $O(JdB)$ possible columns. Reducing that ceiling or the
required row count needs a separate arithmetic argument.

## 4. Why this is not a fast broad-coordinate recognizer

The unconditional procedure can also be used with cutoff $2Y_0$;
its accepted complete factorization can then be checked for the
allowed lower endpoint, squarefreeness and factor count. But
$\log Y_0=\Theta(n/d)$, so at the retained degree its logarithmic
cost is of order

$$
          n^{4/9}(\log n)^{5/9},
$$

which is larger than the existing one-third comparison scale.
This substitution does not improve the current coordinate reader.

The faster recognizer in source Proposition H.3 has unconditional
output correctness and a finite runtime cap, but its completion
probability on smooth inputs uses RH at (H.6). The old unconditional
interval estimate (B.26) requires $L\ge xw^{-5/12}$. At the
Jacobian-order window $x\asymp p^2$, $L\asymp p^{3/2}$, that
would require $w\gg p^{6/5}$, far above the intended
$\exp(\sqrt{\log p\log\log p})$. Thus that particular
short-interval proof cannot be transplanted unchanged.

The completed operation here is unconditional implicit bottom-base
recognition with verified lists and a fully charged coupling bound.
It can support a future smaller-support or value-first source. It
does not establish such a source, remove private-shape rejection,
or prove a smaller complete leading constant or growth exponent.
