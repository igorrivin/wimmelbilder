# One half-prefix lift per feature removes powering from pair readout

Use the [translated carry-prefix family](carry-orbit-prefix-contraction.md)
at one fixed width $K=2^h$, $h\ge3$, with $M=K/4$. Normalize each
descriptor endpoint individually modulo $2M$, after reading its supplied
word. Retain its coherent modular lift modulo $2K$.

## The shared identity

For a normalized endpoint $r$, acquire once
$$
                    L_r=3^{1-\lfloor r/2\rfloor}\pmod{2K}.
$$
Write $r=2u+e$ and $s=2v+f$, where $e,f\in\{0,1\}$. Then
$$
 \left\lfloor\frac{r+s}{2}\right\rfloor=u+v+ef,
 \qquad
 \boxed{L_{r+s}=L_rL_s\,3^{-1-ef}\pmod{2K}.}
$$
Only multiplication and one of the two constants $3^{-1},3^{-2}$
are needed. The lift for the original full prefix is also recovered
without a second exponentiation:
$$
                  3^{1-r}=L_r^2\,3^{-1-e}\pmod{2K}.
$$
These identities hold in the unit group. They are independent of a
probability law and do not involve taking a modular square root to choose
an unknown coherent branch.

The sum $r+s$ in the pair formula is the unreduced sum of the normalized
endpoints. Reducing that sum modulo $2M$ before halving loses a phase:
$$
                         L_{d+2M}=L_d(1+K)\pmod{2K}.
$$
Here $3^M\equiv1+K\pmod{2K}$. The constant-product formula retains
the correct phase automatically. The represented full feature $F_r$
is periodic modulo $2M$; its half-prefix lift has this larger period.

## Pair cost after acquisition

The three root-prefix sums in the pair theorem need the lifts
$L_r,L_s,L_{r+s}$ for $F_{\lfloor r/2\rfloor}$,
$F_{\lfloor s/2\rfloor}$ and $F_{\lfloor(r+s)/2\rfloor}$.
The first two are cached, and the third comes from the boxed identity.
Each membership is consequently a coset test and a constant number of
products and quotient-bit extractions on $O(h)$-bit words.

The two possible root sets are acquired in $O(h^2)$ schoolbook bit work.
The existing inverse helper doubles precision by Newton's formula, so
the sum of its squared precision widths is $O(h^2)$. The existing root
helper retains its full square: a lift changes $x$ by $2^{j-1}$ and
updates $x^2$ by $x2^j+2^{2j-2}$. Each of its $O(h)$ steps uses
$O(h)$-bit shifts and additions, followed by a constant number of
verification products. It does not recompute a square at every step.
There are at most four roots per set. Thus all roots, selected
memberships and the pair value cost $O(h^2)$ once the descriptor data
are acquired.

For $R$ distinct acquired descriptors and $P$ requested distinct pairs,
this gives the ordinary bound
$$
                       O(Rh^3+Ph^2).
$$
The first term includes the modular powering for every descriptor.
Input-word reading, field fingerprints, dependency tests, cache lookups,
coefficient incidences, failed acquisitions, residual elimination,
provenance and output work remain additional charges. An eager matrix
has $P\le R(R+1)/2$; a lazy interface only evaluates requested entries.
Discarding paid descriptor or pair data does not erase recomputation
costs.

## Fixed-input expectation

For a persistent implementation, put every remaining paid operation in
$A_N$. The pointwise bound is
$$
                 C_N\le A_N+c_1h^3R_N+c_2h^2P_N.
$$
Consequently, for each fixed $N$,
$$
 \mathbb E[C_N]\le\mathbb E[A_N]
                    +c_1h^3\mathbb E[R_N]+c_2h^2\mathbb E[P_N].
$$
All three variables may be correlated. The finite weighted implication
uses `LazyGramExpectation` twice, or linearity directly. If $h\le n$
and the three means have bounds $O(n^a),O(n^r),O(n^p)$, respectively,
the resulting degree target is
$$
                            O(n^{\max(a,r+3,p+2)}).
$$
These are whole-path counts, so no extra query-count multiplier is
inserted. This improves the cost of acquired pair contractions. The
public law acquiring useful representations for the actual visited
factor-prefix tensors is still the remaining arithmetic premise.

For example, simultaneous bounds $\mathbb E[R_N]=O(n)$ and
$\mathbb E[P_N]=O(n^2)$ would make this acquired readout layer
$O(n^4)$ in mean. Both moment bounds are premises; the second is not
inferred by squaring the first.

No numerical execution accompanies this derivation. Its implementation,
formal identities and controls have separate recorded scopes.
