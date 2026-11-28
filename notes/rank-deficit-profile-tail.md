# Expected tensor size from the rank-deficit histogram

Fix one input $N$ and its bit length $n$. The average is over the public
construction's random choices. Rare large profiles are allowed. The
arithmetic target below concerns the actual acquired representations,
including their visited prefixes and failed proposals.
For a uniform polynomial-time conclusion, the bounding polynomials must
be the same across all promised inputs; they cannot be chosen separately
with input-dependent constants after observing a run.

## 1. An exact finite identity

For an acquired affine list with term ranks $r_i$ and maximum rank $R$, put

$$
 a_i=R-r_i,\qquad
 T=\#\{i\},\qquad
 A_d=\#\{i:a_i\ge d\},\qquad
 \Phi=\sum_i2^{a_i}.
$$

Assume $a_i\le D$ for every term. Empty lists have $T=A_d=\Phi=0$.
The geometric-sum identity $2^a=1+\sum_{d=1}^a2^{d-1}$ gives

$$
             \boxed{\Phi=T+\sum_{d=1}^{D}2^{d-1}A_d.}
$$

Thus the relevant tail counts terms, including repeated terms not yet
cancelled. It is more precise than replacing every deficit by the maximum
$\Delta$ and bounding $\Phi$ by $T2^\Delta$.

For a random acquired list, no independence assumptions are needed:

$$
 \mathbb E\Phi=\mathbb ET+
                 \sum_{d=1}^{D}2^{d-1}\mathbb EA_d.
$$

In particular the critical tail law

$$
           2^d\mathbb EA_d\le B(n)
                         \quad(1\le d\le D)
$$

implies $\mathbb E\Phi\le\mathbb ET+D B(n)/2$. A decay exponent
strictly greater than one is unnecessary when $D$ is polynomially bounded.
For consistent affine equations on $V$ Boolean variables, $D\le V$;
the source construction has polynomial $V(n)$. This is a finite-width
argument, not an assertion that the corresponding infinite series converges.

The tail law remains an arithmetic premise. It does not follow from an
unweighted bound on $\mathbb E\Delta$, from reseeding, or from assuming
that the acquired rows behave like independent random matrices.

## 2. One histogram for the whole visited prefix family

Index charged acquisition and update occurrences by $v$, and let $I_v$
indicate that occurrence's visitation. Reusing an already acquired object
does not create a second acquisition; any actual new work does. Define

$$
 J=\sum_v I_v,\qquad
 M_0=\sum_v I_vT_v,\qquad
 M_d=\sum_v I_vA_{v,d}.
$$

For the existing cumulative profile $S=\sum_v I_v(1+\Phi_v)$, the identity
becomes

$$
 S=J+M_0+\sum_{d=1}^{D}2^{d-1}M_d.
$$

Consequently the sufficient whole-execution conditions

$$
 \mathbb E[J+M_0]\le a(n),\qquad
 2^d\mathbb EM_d\le B(n)\quad(1\le d\le D)
$$

give $\mathbb ES\le a(n)+DB(n)/2$. This already includes visitation
bias and correlations between all prefixes. For countably many
nonnegative occurrence terms, apply the finite identity to truncations and
then monotone convergence. No uniform distribution over possible prefixes
is used, and one does not multiply this whole-path bound by the prefix
count a second time.

The same calculation permits an ordinary central band of deficits.
For a public $0\le d_0\le D$, suppose instead
$2^j\mathbb EM_{d_0+j}\le B(n)$ for $1\le j\le D-d_0$. Since
$M_d\le M_0$, one obtains

$$
 \mathbb ES\le\mathbb EJ+
       2^{d_0}\left(\mathbb EM_0+\frac{(D-d_0)B(n)}2\right).
$$

Thus a band of width $d_0=O(\log n)$ is affordable. Large deficits beyond
it can occur on rare seeds, provided their **visited term counts** obey
the displayed weighted tail.

## 3. Turning this size bound into work

The [existing capped execution theorem](expected-visited-contraction.md)
applies once the exact node procedure has polynomial work in its supplied
sizes, including completion of a node that overflows the cap. If
$\mathbb ES\le P(n)$, a cumulative cap $2P(n)$ preserves at least half
the ideal exact executions by Markov's inequality. Bounded real attempts
and fresh restarts then have polynomial expected work, subject to the
existing exact-readout and termination premises. No new uncapped
higher-moment claim is needed.

Alternatively, the identity can directly weight the charged list routine.
For any nonnegative random weight $w$, including $w=T+1$,

$$
 \mathbb E[w\Phi]=\mathbb E[wT]+
                      \sum_{d=1}^D2^{d-1}\mathbb E[wA_d].
$$

This is the form relevant to a supplied-list routine whose cost includes
$(T+1)\Phi$. Cost weights and term counts stay inside the same expectation.
Joins, failed normalization, seed generation and remaining operations must
either fit the work cap or enter their own actual charges.

The concrete next arithmetic question is whether a legal, acquired
amalgamation policy gives this deficit-count decay while preserving the
requested prefix family. An invertible change of ambient coordinates
preserves every individual equation rank and the profile of the same list;
randomizing that change alone cannot supply the decay. Legal private
projection, cancellation and a different exact acquired list can change
the histogram. Those operations, and their acquisition costs, are the
ones to study.

One concrete cancellation target keeps the full prefix family. After a
legal private projection over $d$ coordinates, a raw affine history of
equation rank $r$ and retained-trace rank $t$ survives in parity precisely
when $r-t=d$. Group survivors by their canonical affine trace **and**
their complete vector of requested-output coefficients. A fixed-point-free
pairing inside these groups cancels exactly for every output. Equal trace
alone does not authorize cancelling histories with different output vectors.

For the resulting shared list, let $U$ be the unpaired histories and
$R_{\rm out}$ its maximum trace rank. A surviving output term must have an
unpaired contributor of the same trace, so, pathwise,

$$
 A_\ell\le
 \#\{h\in U:\mathrm{rank}(\mathrm{trace}_h)\le R_{\rm out}-\ell\}.
$$

Interpret the right side as zero when $\ell>R_{\rm out}$, and handle the
empty output separately. Thus a reached, term-weighted tail for these
unpaired exceptions would imply the profile tail. Pairing need not be
unique, and additional XOR cancellations only improve this bound.
Histories, keys, output vectors and the pairing certificate all remain
charged. An implicit cancellation rule must avoid an uncharged exponential
expansion of the histories. This is an arithmetic target, not an asserted
pairing construction for the whole multiplication family.

### Total internal tree work needs no extra node-count multiplier

There is a sharper cost consequence for the documented exact
[balanced-tree normalizer](balanced-carry-tree-path.md). Fix a binary tree
or forest: each child is acquired once and consumed by at most one parent.
Use one cumulative cap $L$ on completed node charges $1+\Phi$, including
leaves, and stop after the first overflowing output. The supplied Gaussian
node envelope, for child term counts $T_A,T_B$, is

$$
 \widetilde O\left((T_A+T_B)(V+1)^3+
                    (T_AT_B+1)^2(V+1)^4\right).
$$

With $s_v=1+\Phi_A+\Phi_B$, this is at most
$\widetilde O((V+1)^4s_v^4)$. Every child supplied to an internal node was
accepted and charged before that node; no child is consumed twice. There
are at most $L+1$ completed nodes including the final overflow. Thus

$$
 \sum_{\text{internal }v}s_v\le2L+1,\qquad
 \sum_{\text{internal }v}s_v^4\le(2L+1)^4.
$$

The entire capped internal contraction therefore costs

$$
                   \widetilde O((V+1)^4(L+1)^4).
$$

This sums the actual child sizes before applying the fourth power. A
further multiplication by the node count would be unnecessary. The final
overflow is included: its raw and intermediate term count is at most
$T_AT_B$, and computing its profile uses integers of
$O(V+\log(T_AT_B+1))$ bits even when the profile's numerical value exceeds
$L$.

If $\mathbb ES\le P(n)$, choose $L=\lceil2P(n)\rceil$. Under the earlier
exact-completion coupling, fresh capped attempts need at most two trials
in expectation. Their internal work is then
$\widetilde O((V+1)^4(P(n)+1)^4)$. Source acquisition, eager planning,
preprocessing, leaf work not in the displayed node envelope, and terminal
readout/verification must still be bounded separately. This is an ordinary
bit-cost deduction from the documented normalizer, not a new numerical
measurement.

For a shared directed acyclic graph, or for prefix re-execution, a child
can be consumed many times. Such a policy needs a charged parent-use
ledger; a cap on distinct stored objects alone does not prove this tree
bound. The general visited-work criterion remains applicable.

## 4. Formalization scope

The finite rank histogram, weighted bound and visited occurrence sums are checked in
`RankDeficitProfileTail.lean`. The [scope note](rank-deficit-profile-tail-formalization.md) records the eight checked statements. The central-band, unpaired-history and aggregate tree-work
deductions are ordinary.
The arithmetic tail law for multiplication tensors, infinite
execution, node-cost premise and successful coupling are not asserted by
the finite identity.
