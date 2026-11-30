# Useful relations under a biased retained-root law

Factor extraction only needs a bound on relative signs at the two
prime factors. Uniformity over all four roots of every unit square
is a sufficient special case. The following calculation keeps the
weaker condition explicit, so a structured source can be judged by
both the relations it produces and the sign information it reveals.

Let $N=pq$ with distinct odd primes. Condition on the complete public
transcript, including the supplied unit squares $R_1,\ldots,R_k$,
all choices used to construct the relations, and their returned
public roots. Comparisons with the retained roots have not yet begun.

## 1. Failure is one affine fiber

For the proof, choose a reference root $h_i^0$ of each $R_i$ modulo
$N$. A retained root $h_i$ has local signs
$\epsilon_{p,i},\epsilon_{q,i}\in\mathbb F_2$ relative to that
reference. Define

$$
 \sigma_i=\epsilon_{p,i}+\epsilon_{q,i}.
$$

Neither the reference roots nor this sign vector need to be computed
by the algorithm. They describe its conditional distribution.

Take $u$ independent useful binary relations $e_1,\ldots,e_u$ in
the original retained-seed coordinates, with public roots

$$
 d_j^2=\prod_i R_i^{e_{j,i}}\pmod N.
$$

Let $L:\mathbb F_2^k\to\mathbb F_2^u$ have these rows. It is
surjective. Comparing $d_j$ with the corresponding product of
reference roots defines a fixed relative sign $b_j$. For the
actual retained product $H_j=\prod_i h_i^{e_{j,i}}$,

$$
 \gcd(H_j-d_j,N)\text{ is proper}
 \quad\Longleftrightarrow\quad
 (L\sigma)_j\ne b_j.
$$

Indeed, a proper gcd occurs exactly when equality holds at one
prime and fails at the other. Consequently all $u$ comparisons
fail precisely on

$$
 L^{-1}(b),\qquad \#L^{-1}(b)=2^{k-u}.
$$

The roots $d_j$ may have arbitrary public signs. Those choices
change $b$ and do not change the cardinality. Dependent helper or
copied rows must first be projected to the original independent
seeds, as in the [pooled rank calculation](pooled-quadratic-blocks.md).

## 2. A point-mass bound suffices

Let $\nu$ be the conditional probability mass function of $\sigma$.
It need not be a product distribution. If

$$
 \max_x\nu(x)\le M,
$$

then

$$
 \Pr(\text{all comparisons fail})
   =\sum_{x\in L^{-1}(b)}\nu(x)
   \le 2^{k-u}M.
$$

In particular, for an integer $c\ge0$, the condition

$$
 \max_x\nu(x)\le 2^{-(k-c)}
$$

gives

$$
 \Pr(\text{success})\ge 1-2^{c-u}.
$$

If $u\ge c+1$, success is at least one half. More generally the
nonnegative lower bound is $\max(0,1-2^{c-u})$.
The quantity $c$ records the allowed loss of relative-sign
randomness; it is a property to prove for the actual source.

Under independent uniform four-root fibers, $\sigma$ is uniform
and $c=0$. Another example fixes one representative of each of the
two global-sign pairs $\{h,-h\}$ in a root fiber, then chooses
between those representatives with equal probability. The two
pairs have different relative signs, so the relative bit remains
uniform. Independently applying this rule to the roots,
while exposing only their squares, also has $c=0$. This example
shows what the weaker criterion permits; it does not change the
distribution of square values or supply an acquisition improvement.

The same normalization applies to the existing cyclic conic source.
Whenever $h_i$ is replaced by $\varepsilon_i h_i$ with a global
sign $\varepsilon_i\in\{1,-1\}$, replace the hidden
$a_{i+1}$ by $\varepsilon_i a_{i+1}$. Every circle equation and
every published $R_i=h_i^2$, $t_i=h_i a_{i+1}$ is unchanged.
The relative sign vector is unchanged pointwise. Thus this concrete
source can retain only the canonical global-sign representatives
while preserving its extraction law.

The bound also detects a false rank gain. If a newly exposed root
forces one relative parity, it can contribute one unit of deficit
$c$. Counting one resulting relation does not by itself give a
positive lower bound. In fact, a distribution uniform on the
failure fiber has $c=u$ and fails every comparison. The equality
case therefore cannot be discarded.

## 3. Bounded disclosure gives an average bound

There is also a useful version that requires no pointwise bound
after each individual disclosure. Start with a public transcript
under which $\sigma$ is uniform on $\mathbb F_2^k$. Permit an
additional public label $\ell$ with at most $M$ possible values.
It may depend arbitrarily on the retained roots. Include all
additional retained-root-dependent disclosures in this label.
Public randomness independent of the roots can be conditioned on
first.

For every $x,\ell$, the joint mass obeys

$$
 \Pr(\sigma=x,\text{label}=\ell)\le\Pr(\sigma=x)=2^{-k}.
$$

After seeing the label, the public procedure may choose different
relations and different roots. Suppose it returns $u$ independent
useful relations on an admission event $E$; otherwise it returns
failure. For each admitted label, its unsuccessful sign vectors
lie in a set of size $2^{k-u}$. Summing joint masses over all
admitted labels therefore gives

$$
 \Pr(E\text{ and all comparisons fail})\le M\,2^{-u},
$$

and hence

$$
 \Pr(\text{success})\ge\Pr(E)-M\,2^{-u}.
$$

If the initial relative-sign law instead has point masses at most
$2^{-(k-c_0)}$, the same calculation gives
$\Pr(\text{success})\ge\Pr(E)-M2^{c_0-u}$.

This accounts for rare admission explicitly. It does not infer
that the admitted conditional law is uniform. Under the uniform
starting law, if $\Pr(E)\ge q$ and $M2^{-u}\le q/2$, success is
at least $q/2$.
For $M\le n^{C g(n)}$ and $q\ge n^{-B g(n)}$, it suffices to acquire

$$
 u\ge (B+C)g(n)\log_2 n+1
$$

independent useful relations. Their extraction is polynomial in
the supplied data by the pooled kernel algorithm. A source theorem
must still produce those relations within the label and cost
budgets. An uncontrolled sequence of retained-root-dependent
choices cannot be omitted from $M$.

Cardinality and public enumeration are different inputs. If all $M$
label values can be listed publicly, and the reader can be reproduced
from the original public data, label and public coins, one can instead
try every label and select a verified certificate publicly. This costs
an extra factor $M$ and preserves the original relative-sign law.
The existence of a successful label has probability at least the
original admission probability. A bound on the conditional support
size alone does not supply such a list; the possible labels might
themselves be unacquired root values. A proposed source must identify
which of these two situations it uses.

## 4. The expected-work target for a biased source

An attempted construction may have public-transcript-dependent
values $u,c$. The count above applies after that transcript is
fixed. It must include every disclosure or choice that depends on
the retained roots. Conditioning only on a convenient portion of
the public data would not establish the required bound.

Let $\sigma_N$ be the raw probability that a fresh complete attempt
both satisfies the proved point-mass condition and produces
$u\ge c+1$. Include all proposals, rejected gates, matrix work,
root reconstruction and comparisons in its mean cost $\mu_N$.
The complete attempt succeeds with probability at least
$\sigma_N/2$. Independent fresh attempts therefore have

$$
                    \mathbb E[T_N]\le 2\mu_N/\sigma_N.
$$

Attempt duration may depend on its outcome; no independence between
duration and success is required. The source remains responsible
for its actual conditional mass bound and for the paid rate of the
event $u\ge c+1$.

This is the extraction criterion to use when replacing the
[uniform helper proposal](square-class-small-representatives.md)
by an arithmetic source with a biased law. It permits a quantified
loss of sign randomness while requiring a larger acquired useful
rank. It is not a proof that such a source has been acquired.

The [Lean companion](relative-sign-mass-formalization.md) derives
the actual binary fiber cardinality and checks the rational-weight
failure, success and joint-disclosure inequalities. The arithmetic
interpretation, source law and expected work are stated above.
