# Image-only collision selection gives a uniform kernel element

A collision chosen from independent samples using **only their images** has
an exact conditional distribution: the quotient of its two lifts is uniform
in the homomorphism's kernel. This makes ordinary halving usable without an
unjustified assumption about the distribution of a selected sample.

For an even public exponent $E$ modulo a distinct odd semiprime, the resulting
algorithm has a constant success probability when a polynomial-size pool
is large enough for the image. This is a scoped small-image result. It does
not prove that the required image size is polynomial for general inputs.

The portable implementation is
[image_collision_pool.py](../code/image_collision_pool.py); its
[saved checks](../code/results/image-collision-pool-checks.json) include exact
unit and raw-sampling laws, successful and unsuccessful fixed seeds, and caps.
No factors or group orders are supplied to the public algorithm.

## 1. Conditional distribution after image-only selection

Let $\phi:G\to H$ be a homomorphism of finite groups, with kernel $J$ and
image size $K$. Let $X_1,\ldots,X_m$ be independent uniform elements of $G$,
and write $Y_i=\phi(X_i)$. Each $Y_i$ is independent uniform on $\operatorname{im}\phi$.
Conditional on the complete image tuple $y=(y_1,\ldots,y_m)$, the $X_i$ remain
independent, each uniform in its specified fiber.

Suppose a selector, using only $y$, chooses distinct indices $i,j$ with
$y_i=y_j$. It may also use independent random coins, on which we condition.
For every $h\in J$, the ordered pairs in these two fibers with
$X_iX_j^{-1}=h$ are precisely

$$
                     (h z,z),\qquad z\in\phi^{-1}(y_j).
$$

There are $|J|$ such pairs out of $|J|^2$. Consequently

$$
\Pr(X_iX_j^{-1}=h\mid Y=y,\text{selector coins})=\frac1{|J|}. \tag{1}
$$

The unselected coordinates multiply numerator and denominator by the same
factor. Thus the selected ratio is uniform in $J$ conditional on every image
tuple on which a pair is returned. The selector need not choose a pair
uniformly. In particular, first-duplicate selection is valid. Independent
selection coins can be averaged out after the conditional proof.

Two restrictions matter:

- The indices must differ, but the original units may be equal. Such a pair
  gives the identity ratio, which is part of the uniform kernel law. The
  implementation retains it.
- The selection and any acquisition-success filter must not inspect the
  original lifts beyond their images. For $C_2\to\{0\}$, three samples always
  contain an equal pair of original elements. Selecting such a pair makes the
  ratio identically zero, instead of uniform on $C_2$. All eight triples are
  checked in the saved counterexample.

Likewise, powers of a single source are generally correlated and are not the
iid samples used here. A homomorphism chosen after inspecting those samples
also needs a new proof. A public exponent chosen before each fresh pool may
depend on old history; (1) then holds conditional on that history.

The Lean module
[CollisionFiber.lean](../formalization/Wimmelbilder/CollisionFiber.lean)
checks the underlying fiber-pair equivalence and equality of the kernel-ratio
fiber cardinalities. The iid conditional-distribution interpretation and the
sampling algorithm are ordinary proofs in this note.

## 2. Exact birthday acquisition and exact halving probability

Choose the first pair of distinct indices with equal images. With the
falling factorial $(K)_m=K(K-1)\cdots(K-m+1)$, interpreted as zero when $m>K$,
the acquisition probability is

$$
c_m=1-\frac{(K)_m}{K^m}.                          \tag{2}
$$

Now let $N=pq$ for distinct odd primes and use the homomorphism
$\phi(x)=x^E$ on $(\mathbb Z/N\mathbb Z)^\times$, for a positive **even** $E$.
Set

$$
g_p=\gcd(E,p-1)=2^\alpha o_p,\qquad
g_q=\gcd(E,q-1)=2^\beta o_q,
$$

with $o_p,o_q$ odd. Then $\alpha,\beta\ge1$, and

$$
|J|=g_pg_q,\qquad
K=\frac{(p-1)(q-1)}{g_pg_q}.                       \tag{3}
$$

These are diagnostic quantities; the public pool does not compute them.
By (1), its selected ratio $h$ is uniform in the product of the two local
kernels and satisfies the checked relation $h^E=1$.

The implementation uses **halving only**: write $E=2^s t$ with $t$ odd,
compute $h^t$, and square to the first identity. If $h^t=1$, report a miss.
Otherwise take one gcd of the predecessor minus one with $N$. There is no
extra preliminary $\gcd(h-1,N)$ readout in this implementation.

The local two-depth masses in a uniform cyclic group of order $2^\alpha$
are $2^{-\alpha}$ at depth zero and $2^{j-1-\alpha}$ at depth
$1\le j\le\alpha$. Halving fails exactly when the two intrinsic depths
agree. Their independence gives

$$
\gamma_E=\frac{4^{\min(\alpha,\beta)}+2}
                  {3\,2^{\alpha+\beta}}\le\frac12.
$$

Thus the **exact unit-pool factor probability** is

$$
s_m=(1-\gamma_E)c_m\ge\tfrac12c_m.                \tag{4}
$$

An additional preliminary ratio gcd can increase this probability, but would
change its exact expression. The saved $N=77,E=10$ control includes an
odd-order ratio with a proper initial gcd that the stated halving-only
protocol deliberately does not use.

For $m\le K$, the elementary inequality $1-z\le e^{-z}$ gives

$$
\frac{(K)_m}{K^m}\le
\exp\!\left(-\frac{m(m-1)}{2K}\right).
$$

If $m(m-1)\ge2K$, then $c_m\ge1-e^{-1}>1/2$, so $s_m>1/4$.
For $m>K$ acquisition is certain. A supplied public upper bound $K\le U$
therefore permits $m=\lceil\sqrt{2U}\rceil+1$; computing this integer needs
no factorization. A conjectural or empirical image-size estimate is not a
proved value of $U$.

## 3. The public raw sampler and stopping rule

The actual code draws independently and uniformly from $1,\ldots,N-1$.
A raw gcd supplies a checked factor immediately. Otherwise it acquires all
$m$ images before selecting a collision. It then performs at most one ratio
readout and stops, including after a halving miss. It does not keep searching
through lift-dependent failed pairs.

Let $w=(p-1)(q-1)/(N-1)$. A virtual complete list of $m$ raw draws contains
no nonunit with probability $w^m$. Conditional on that event, its entries
are iid uniform units. Since all nonunit draws in this range have a proper
gcd, the exact factor probability of this full-pool protocol is

$$
                         1-w^m+w^m s_m.          \tag{5}
$$

The virtual-list argument is valid even though the code stops at its first
raw factor. On the all-unit path all $m$ images are paid. This is not the
same work or exact raw law as stopping online at the first image collision.

Resource exits are not completed misses. The exact formulas presume the
declared pool fits the caps. No success bound is obtained by conditioning
on completion after a state-dependent resource rejection. Fixed seeds in
the saved controls are reproducibility inputs, not proofs of randomness.
The default public mode uses `SystemRandom`; the mathematical analysis
assumes independent fair randomness. Exact uniform range generation by
binary rejection has expected $O(n)$ bit work per sample, rather than a
deterministic bound on the number of random proposals.

## 4. Explicit work, storage, and promise scope

Write $n=\operatorname{bitlength}N$ and $\ell=\operatorname{bitlength}E$.
The full pool needs at most $m$ image powers and $m$ raw gcds. The extractor
uses a bottom-up mergesort on keys **(image, index)**. It performs at most
$m\lceil\log_2m\rceil$ comparisons and moves, followed by at most $m-1$
image comparisons. Equal-image groups are scanned to find the globally
earliest duplicate index. No comparison key includes the original unit.

After selection there is one modular inverse, one ratio multiplication,
one verification power $h^E$, one odd-part power, at most $\ell$ squarings,
and at most one additional gcd. There are no quadratic pairwise gcd scans.
The portable code uses an ordered sort instead of relying on an average-case
hash-table assumption. It caps sample count, modulus/exponent bits, the
sum-of-exponent-bits budget, and a conservative storage bound before doing
modular arithmetic.

With schoolbook arithmetic and a conservative cubic Euclid bound, a safe
expected bit cost per attempt is

$$
O\!\left(m\ell n^2+mn^3+
 m\log(m)(n+\log m)+\ell n^2+n^3\right).           \tag{6}
$$

Live arithmetic and pool storage are polynomial in $m,n,\ell$; no numerical
expansion of $E$ occurs. Exponent construction is an additional charged cost.
If a polynomial-bit public $E$ and a proved polynomial $U\ge K$ can be
constructed in polynomial work, (4)–(6) give a polynomial expected-time
factor finder on the stated semiprime class. Fresh pool attempts have
success greater than $1/4$, so their expected number is less than four.
The same conclusion holds conditionally on old history when the same bounds
hold for each newly chosen filter and fresh pool. A conditional expected
work bound per attempt is summed over the probabilities of reaching each
attempt; cost/success independence is not required.

This does not establish a new general small-image promise. For $E=N-1$,
writing $g=\gcd(p-1,q-1)$ gives $K=(p-1)(q-1)/g^2$, which can be large.
Moreover a polynomial bound on $K=H_pH_q$ was already sufficient for the
fixed-$E$ local-identity/halving readout: its identity-union mass is

$$
\eta=\frac1{H_p}+\frac1{H_q}-\frac1K
       \ge\frac2{\sqrt K}-\frac1K,
$$

and for even $E$ that earlier readout succeeds with probability at least
$\eta/2$. The present result supplies an exact selection theorem and a
different shared-table implementation; it is not a claim of a new
factorability class, a general speedup, or novelty.

## 5. Bounded checks

Run:

```sh
python3 code/image_collision_pool.py check
python3 code/image_collision_pool.py run 77 10 4 --seed 1
```

Eight exact unit models enumerate 29,264 tuples. For each colliding image
tuple, every kernel ratio has exactly $|J|^{m-1}$ lifts. All 142 colliding
image tuples in these models satisfy that stronger conditional check.

| $N$ | $E$ | $m$ | $K$ | collision probability | halving factor probability |
|---:|---:|---:|---:|---:|---:|
| 15 | 2 | 3 | 2 | 1 | $1/2$ |
| 15 | 8 | 3 | 1 | 1 | $3/4$ |
| 21 | 2 | 3 | 3 | $7/9$ | $7/18$ |
| 35 | 2 | 3 | 6 | $4/9$ | $2/9$ |
| 55 | 6 | 2 | 10 | $1/10$ | $1/20$ |
| 77 | 10 | 2 | 3 | $1/3$ | $1/6$ |
| 65 | 12 | 2 | 1 | 1 | $5/8$ |
| 91 | 6 | 2 | 2 | $1/2$ | $1/4$ |

Another 596 raw tuples check (5) by the actual public control flow. The
results also retain all twelve predeclared seeded runs: six raw factors,
three kernel-halving factors, and three misses. Six scripted controls cover
identical original samples, no collision, raw exit, both kinds of halving
miss, and the omitted odd-order gcd gain. Five arithmetic preflights reject
before any modular work. Six integer sample-size controls check the public
$m(m-1)\ge2U$ rule. Factors appear only in the diagnostic law generators.

No large benchmark or general acquisition-density claim is inferred from
these finite checks.
