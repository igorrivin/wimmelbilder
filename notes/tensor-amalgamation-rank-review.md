# Tensor amalgamation through affine interface traces

Tensor amalgamation can control equation-rank spread more sharply than
adding the input spreads blindly. It can also avoid products of histories
that become identical after private elimination. The useful invariant is
the acquired affine message on the actual shared interface. The statements
below give exact propagation rules and a public sufficient bound that can
be computed from the two incoming lists without testing every pair.

They do not bound the number of distinct messages produced by an arbitrary
multiplication contraction. No new numerical experiment is reported here.
The [common-core and rank-spread sampler](affine-core-acquisition-path.md)
uses the supplied list parameters; this note identifies what exact joins
and parity projections do to those parameters.

## 1. Consistent joins see only the interface overlap

Work over F₂. Let the first block use private variables x and shared
variables s, and the second use private variables y and the same s.
The private variable sets are disjoint. For a nonempty affine support A_i,
let E_i be its augmented equation space: an affine row is a vector of
variable coefficients and one constant coefficient. Define F_j for B_j
similarly. Write

$$
 r_i=\dim E_i,\qquad q_j=\dim F_j.
$$

Embed both equation spaces into the common coordinate system (x,s,y).
For a consistent pair A_i∩B_j, its equation space is E_i+F_j and

$$
 r_{ij}=r_i+q_j-h_{ij},\qquad h_{ij}=\dim(E_i\cap F_j).
$$

This is the dimension identity for two vector spaces. Inconsistency means
that their union equation space contains the constant row one; that pair
contributes zero and is discarded. The constant row remains ordinary
vector data while intersections and ranks are computed.

Let H_s be the vector space of affine forms supported only on s and the
constant coordinate. The interface traces are

$$
 P_i=E_i\cap H_s,\qquad Q_j=F_j\cap H_s.
$$

Every row common to E_i and F_j has zero x and y coefficients, so

$$
                         E_i\cap F_j=P_i\cap Q_j.
$$

Thus private equations affect the sum r_i+q_j, but only interface traces
affect the overlap correction. For the nonempty set of consistent pairs,
put ω=max h_ij−min h_ij. Before any later coalescing,

$$
                  \Delta_{\rm join}\le\Delta_A+\Delta_B+\omega.
$$

Removing duplicate terms by parity cancellation or discarding inconsistent
pairs cannot increase the spread of the remaining ranks. For an empty
list define the spread to be zero.

There is a useful bound on ω acquired before pair expansion. Put

$$
 K=\left(\bigcap_iP_i\right)\cap\left(\bigcap_jQ_j\right),\quad
 k=\dim K,\quad a=\max_i\dim P_i,\quad b=\max_j\dim Q_j.
$$

Every P_i∩Q_j contains K and has dimension at most min(a,b). Therefore

$$
                 \omega\le\min(a,b)-k\le\dim s-k.
$$

The last inequality uses consistency of each individual support: a
consistent affine equation space on s has rank at most dim s. Traces,
their common core and their ranks are acquired by Gaussian elimination
in O((T_A+T_B)(V+1)^3) bit work conservatively, for V total variables and
canonical incoming rows. The actual ω can be smaller; no free all-pairs
calculation is assumed.

For example, if every incoming term has the same interface trace P,
then h_ij=dim P for every pair, and no interface spread is added. More
generally, high absolute ranks on private variables are harmless to this
particular overlap bound. A common core of whole terms is not required.

## 2. Private parity elimination has a uniform surviving rank drop

Take one consistent affine term on d private bits x and separator bits s.
Let its equation space E have rank r and interface trace P=E∩H_s have
rank t. The projection to the x coefficients has rank r−t. Its kernel
is exactly P. Consequently:

- the feasible separator assignments are precisely Z(P);
- every feasible separator assignment has 2^(d−r+t) private extensions.

The first assertion follows by solving the private linear system: its
consistency equations are precisely the combinations with zero private
coefficients. The second follows by the rank of its private coefficient
matrix. Hence the exact natural-number message is

$$
                   \sum_x[A(x,s)]=2^{d-r+t}[s\in Z(P)].
$$

In parity this term survives if and only if r−t=d. Every surviving term
has outgoing rank

$$
                               t=r-d.
$$

For a whole supplied XOR list, eliminate the same d private bits in every
term. Discard the terms with even fibers, and cancel identical surviving
traces. Every survivor lost exactly d ranks, so

$$
                     \Delta_{\rm projected}\le\Delta_{\rm input}.
$$

This is a raw projection statement. Subsequent affine XOR coalescing may
increase spread. Three distinct point terms in F₂² all have rank two;
merging two into a line leaves ranks one and two. A normalizer therefore
must measure its resulting spread instead of inheriting this inequality.
Likewise, installing a rank-h affine core contained in every term of this
list subtracts h from every term rank and preserves spread exactly; its
immediate progress is a smaller live variable space, not a smaller Δ.
Other lists touched by the same global refresh need not have this common
core, and their spread need not be preserved.

Pins are included before their variables become private. At most h
additional affine equations increase each surviving term's rank by an
integer from zero through h. Thus adding the pins and then privately
projecting gives the separate bound

$$
                        \Delta_{\rm out}\le\Delta_{\rm in}+h
$$

before recompression. In particular at most two unary pins cost at most
two ranks in this statement. It is not valid to erase a private variable
first and then try to impose its original pin without a reconstruction.

The existing [AffineFiberParity](../formalization/Wimmelbilder/AffineFiberParity.lean)
and [AffineBundleCount](../formalization/Wimmelbilder/AffineBundleCount.lean)
check the supplied fiber/coset identities used here. The rank-nullity
instantiation and the spread inequalities in this note are ordinary
proofs; they are not claimed as new Lean theorems.

## 3. Project histories before multiplying lists

Suppose x and y are genuinely private to their respective consumed
blocks: all incident constraints and requested pins have already been
included. Distributivity gives

$$
 \sum_{x,y} f(x,s)g(y,s)
       =\left(\sum_x f(x,s)\right)\left(\sum_y g(y,s)\right).
$$

Apply Section 2 independently, then key and XOR the surviving terms by
their canonical interface equations. Let K_A,K_B be the numbers of
remaining distinct trace keys. An exact implementation can use

$$
 O\big((T_A+T_B)(V+1)^3+K_AK_B(\dim s+1)^3\big)
$$

bit work conservatively for these projections and the subsequent affine
pair intersections, plus deterministic key/storage overhead. It need not
form all T_A T_B pairs of private histories. The reductions K_A≤T_A and
K_B≤T_B are computed results, not supplied for free. This does not apply
when an unconsumed factor still mentions x or y.

A particularly useful closure is a supplied common full-rank interface
syndrome Ls with h rows, when every projected term is a coset [Ls=b].
The complete projected messages are parity tables indexed by b∈F₂^h.
Join is pointwise table multiplication: different b values never meet.
There are at most 2^h entries, every nonzero point term has rank h, and
therefore T≤2^h and Δ=0 in this representation. Thus h=O(log n) gives
polynomial table sizes after charged acquisition. Different incoming
syndrome maps must first be stacked and reduced; the relevant h is the
joined rank, not either incoming rank separately.

An arbitrary message on s can always be written as a table of point
terms, with T≤2^(dim s) and Δ=0. That observation does not make the table
cheap to acquire. In a legal factor-consuming schedule, polynomially many
joined syndromes of logarithmic rank, with polynomial source/descriptor
acquisition, give a complete sufficient condition for exact contraction.
This is the concrete closure developed in
[syndrome-message-sharing](syndrome-message-sharing.md); merely small
outgoing interfaces after expensive joins are insufficient.

A different compression is possible when an entire selector family is
already one supplied affine system in the retained variables and selector
variables. Gaussian elimination then sums the selector bundle without
listing its children, retaining its exact kernel multiplicity. Shared
selectors are one coordinate, not independent copies. This is the
interface of [AffineBundleCount](../formalization/Wimmelbilder/AffineBundleCount.lean).
Finding such a jointly affine family is a stronger condition than having
an affine term for every separately fixed selector value.

## 4. What the actual carry separator supplies

The [carry-state source](carry-state-compiler-path.md) has one shared
selector for a whole addition row. Respecting it prevents spurious
independent row-selector choices. It does not make the residual branch
products affine: the coefficients of the remaining constraints still
depend on the live multiplicand and accumulator bits. Even the elementary
branch relation uv=ell is not jointly affine in (u,v,ell), although each
fixed-u branch is affine. Its four satisfying points are not an affine
plane: 000,010,100 are present and their XOR 110 is absent.

A join between consecutive carry blocks generally shares the live
multiplicand a and an entire intermediate carry word C. With α-bit
multiplicands this is about 2α bits before any separately established
quotient or pins. The bare interface bound from Section 1 is therefore
linear in α, not logarithmic. One cannot count only the single low carry
bit used in the public selector and omit the rest of the shared state.

There is nevertheless an exact compact non-affine transfer description.
For fixed odd a and 0≤C<a, one digit ν gives the permutation

$$
 T_\nu(C)=\frac{C+a((\nu+(C\bmod2))\bmod2)-\nu}{2},\qquad
 T_\nu(C)\equiv2^{-1}(C-\nu)\pmod a.
$$

The range and parity convention are essential. Consecutive transfers
compose as the modular affine integer maps already proved in the carry
note. Their arithmetic descriptors remain small even when the state
set has a elements. This is a constructive alternative to a dense binary
interface table, but summing over the live a and imposing the final
boundary still requires the divisor/range contraction.

There is a precise limit to interpreting this as one affine Boolean
bundle. For fixed odd a>1, the transfer graph has exactly a points, since
it is a permutation of [0,a). A nonempty affine Boolean support has a
power-of-two number of points. Hence this graph is not one affine support.
For a=3 and ν=0 it consists of 0→0, 1→2, 2→1. Dropping the state range to
add a fourth binary state would alter the arithmetic relation. This
excludes the single-affine-support representation of that exact graph;
it does not exclude a compact union, an integer transfer descriptor, or
another contraction method.

## 5. One profile that survives exact reductions

For a nonempty list put R=max_i r_i and define

$$
 \Phi=\sum_i2^{R-r_i}
       =\frac{\sum_i2^{V-r_i}}{2^{V-R}}.
$$

Then T≤Φ≤T·2^Δ and 2^Δ≤Φ. Unlike Δ alone, this profile does not increase
under an exact two-term affine XOR merge: the sum of support sizes cannot
increase, and the largest retained equation rank cannot increase. The
three-point example from Section 2 has Φ=3 before and after the merge.
Raw private parity projection also cannot increase Φ: every surviving
rank and the ambient variable count drop by the same d, terms may be
deleted, and the new maximum may be smaller. Installing an affine core
contained in every term of this list leaves Φ unchanged. This assertion
does not extend to other factors merely restricted by the same global
refresh; those resulting profiles must be accounted for separately.

The interface join identity gives the stronger compositional bound

$$
                       \Phi_{\rm join}
                   \le 2^\omega\Phi_A\Phi_B.
$$

Indeed R_join≤R_A+R_B−h_min, so each consistent pair satisfies

$$
 R_{\rm join}-r_{ij}
 \le (R_A-r_i)+(R_B-q_j)+(h_{ij}-h_{\min})
 \le (R_A-r_i)+(R_B-q_j)+\omega.
$$

Exponentiate and sum; completing the sum to all pairs gives the product.
Discarding or subsequently coalescing terms can only improve the bound.
[AffineProfilePotential](../formalization/Wimmelbilder/AffineProfilePotential.lean)
checks the supplied-rank join inequality, uniform-drop identity,
subset/maximum monotonicity, and T≤Φ. The geometric rank identities,
XOR-merge support-size proof, and sampling statements remain ordinary.
The complementary [amalgamation route](tensor-amalgamation-route.md)
develops the Φ sampling law and implicit-bundle constructions.

A bounded interface-overlap range by itself still does not bound Φ
through arbitrarily many joins: the input profiles are multiplied.
For example, m independent three-point lists on disjoint bit pairs have
zero interface overlap, zero rank spread in their raw point expansion,
and Φ=T=3^m. This is the exact size of that expansion, not a lower bound
on every alternative representation of the resulting function. A family
argument needs to control the acquired profiles after reductions, or
compress the product implicitly before that expansion.

## 6. The compositional target

An exact amalgamation ledger can now track four different quantities:
original term count T, surviving distinct interface keys K, the profile Φ,
and the acquired joined interface rank h. The profile controls both T
and the rank spread Δ. A small common equation core
reduces the live dimension. Private parity projection cannot increase
raw Δ. Shared trace keys can replace T_A T_B candidate products by
K_AK_B. A supplied logarithmic-rank interface table controls both T and Δ;
an acquired implicit affine selector bundle can avoid expanding its
children altogether.

These statements suggest a specific next comparison on bounded carry
blocks: acquire each legal block's interface traces and unique-fiber
status, cancel equal traces before the join, and record K and the overlap
bound min(a,b)−k alongside the usual T and Δ. Carry blocks with live
multiplicand coordinates remain included in that interface. A completed
comparison would test this representation and its charged acquisition;
none is asserted here. A general arithmetic theorem would need to show
that such interface descriptions, or a closed compact replacement for
them, remain cheaply acquired throughout the chosen schedule.
