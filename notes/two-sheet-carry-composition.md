# Exact composition of two-sheet carry operators

This note supplies an acquired normalization step for coherent scale
words. It uses the [single-carry construction](single-carry-lattice-generating-function.md)
and the [coefficient-completion interface](halfturn-root-certificate-completion.md),
but makes no bound on an arbitrary recursive completion. There are no
numerical observations here.

## 1. The carry cocycle and the canonical-lift phase

Fix $K=2^h$, $h\ge2$, and use canonical odd representatives
$0<x<K$. For any odd integer $c$, put
$$
 R_cx=cx\bmod K,\qquad
 \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2.
$$
The first function depends on $c\bmod K$, and the second on
$c\bmod2K$. All function arithmetic below is over $\mathbb F_2$.

For any odd $a,b$, write $bx=R_bx+Kq$. Then
$$
 \left\lfloor\frac{aR_bx}{K}\right\rfloor
 =\left\lfloor\frac{abx}{K}\right\rfloor-aq.
$$
Since $a$ is odd, reduction modulo two gives the exact cocycle
$$
 \boxed{\epsilon_{ab}(x)=\epsilon_a(R_bx)+\epsilon_b(x).}
$$
If $a,b$ are canonical scales modulo $K$, write
$ab=c+Kq_{a,b}$, $0<c<K$, and
$\eta(a,b)=q_{a,b}\bmod2$. Since $x$ is odd,
$$
 \boxed{\epsilon_a(R_bx)+\epsilon_b(x)
       =\epsilon_c(x)+\eta(a,b).}
$$
Discarding this constant phase by reducing scales modulo $K$ too early
would change the function. Keeping one scale modulo $2K$ retains it.
In particular, $\epsilon_{c+K}=\epsilon_c+1$.

For a word $c_1,\ldots,c_m$, let $x_0=x$ and
$x_j=R_{c_j}x_{j-1}$. Induction gives
$$
 \sum_{j=1}^m\epsilon_{c_j}(x_{j-1})
 =\epsilon_{c_m\cdots c_1}(x).
$$
This is an XOR of path carries, not their intersection. The entire
right side is acquired by multiplying the scales modulo $2K$.
Schoolbook arithmetic gives $O(m(h+1)^2)$ bit work after reading and
reducing the supplied scales. Input widths exceeding $h+1$ are charged
separately. No carry support is enumerated.

## 2. The actual two-sheet block action

Let $V_K$ be the binary functions on odd residues modulo $K$.
Write $s:V_K\to V_{2K}$ for canonical lower-half zero extension and
$\iota:V_K\to V_{2K}$ for periodic inclusion. Every upper function
has a unique expression
$$
 f=s(u)+\iota(v),\qquad u=f_0+f_1,\quad v=f_1,
$$
where $f_0,f_1$ are its two half restrictions. For a scale $c$ modulo
$2K$, define
$$
 T_cf(y)=f(c^{-1}y\bmod K),\qquad
 E_cf=T_c(\epsilon_c f).
$$
The source lower point $x$ is sent to sheet $\epsilon_c(x)$ above
$R_cx$. Consequently the upper scale action is exactly
$$
 \widetilde T_c\binom uv
 =\begin{pmatrix}T_c&0\\E_c&T_c\end{pmatrix}\binom uv.
$$
Thus, as actual operators,
$$
 T_aT_b=T_{ab},\qquad
 E_aT_b+T_aE_b=E_{ab}.
$$
For canonical scales the second right side is
$E_{ab\bmod K}+\eta(a,b)T_{ab\bmod K}$.
There is no $E_aE_b$ term in the product of the two block matrices.
The two diagonal actions preserve the periodic subspace; once an
off-diagonal contribution has entered that subspace, further scale
actions do not create another carry on it.

This is a useful typed rule: a complete same-width translation word
normalizes to one scale modulo $2K$ and one off-diagonal carry. A
canonical representative $c<K$ uses $E_c$; the other lift uses
$E_c+T_c$. For an original raw bounded modular-interval seed, this
reduces its off-diagonal fingerprint acquisition to the previously
proved fixed-dimensional single-carry algorithm. It is not necessary
to introduce one quotient variable per letter of the word.

For an explicitly supplied list of words and seeds, the normalization
cost is polynomial in their total encoded length. Pure word prefixes
can share accumulated products. This statement does not replace a
branching product of sums by an explicitly small list of words: the
number of distinct accumulated-scale/seed states and all later
coordinate work must still be charged.

## 3. Both tensor legs retain four blocks

Use the ordered types $s\otimes s$, $s\otimes\iota$,
$\iota\otimes s$, and $\iota\otimes\iota$. Applying upper scales
$a,b$ to a section tensor gives exactly
$$
 \begin{aligned}
 (\widetilde T_a\otimes\widetilde T_b)(s f\otimes s g)
 ={}&s(T_af)\otimes s(T_bg)
   +s(T_af)\otimes\iota(E_bg)\\
  &+\iota(E_af)\otimes s(T_bg)
   +\iota(E_af)\otimes\iota(E_bg).
 \end{aligned}
$$
These are four tensor blocks. The last has one carry on each of two
different legs; it is not a pointwise product of two carries on one
leg. General inputs already having four blocks remain four blocks,
with their contributions XORed in the corresponding blocks. Whole
translation words on each leg collapse before this expansion, so
each resulting leg again has at most one endpoint carry. The four
blocks are correlated parts of the same coefficient tensor; they
must not be treated as independent random families.

There is a concrete certificate subfamily where this normalization
applies without an intervening projection. For the inverse-product
kernel, complete opposite-leg transport satisfies
$$
 K_M(N;T_af,T_{a^{-1}}g)=K_M(N;f,g).
$$
It sends a root generator to
$$
 (T_a\otimes T_{a^{-1}})D_c(f)
       =D_{ca^{-2}}(T_af),
$$
and similarly sends a polar generator to the corresponding polar
with both seeds translated by $a$. A word of such transports is one
transport by the product scale. A whole supplied coefficient
certificate and its target can therefore be transported together,
retaining the known constants; there is no reason to extract and
recursively complete each intermediate carry.

The same rule can retain a translated section seed as a typed node
$T_as_H^M f$, rather than forcing it back to canonical section form.
For a packet $\sum_{c'\in C}D_{c'}(T_as_H^Mf)$, with
$C\subseteq C_{M,H}(c)$, substitute $x=az$ in its root sum. Its
value is
$$
 \sum_{z^2=(a^2c)^{-1}N\bmod H}
       f(z)[Nz^{-2}a^{-2}\bmod M\in C],\qquad 0<z<H.
$$
This is still at most four lower root candidates. Opposite-leg
transport also replaces the scale set by its unit multiple, whose
membership is tested by the inverse unit map. Thus coherent
translation of a readable packet remains readable with charged
fixed-scale arithmetic and membership work. This does not assert
that an unrelated target tensor has an acquired certificate in this
transported family.

## 4. Extraction is a different operation

The physical lower-half truncation is
$\Pi=s\circ\mathrm{res}_{\mathrm{low}}$. In the coordinates of
Section 2 it is
$$
 \Pi=\begin{pmatrix}I&I\\0&0\end{pmatrix}.
$$
In particular, acting on a section input, the top block of
$\Pi\widetilde T_a\Pi\widetilde T_b$ is
$$
 (T_a+E_a)(T_b+E_b).
$$
This includes $E_aE_b$. It is the correct expression for two retained
lower-sheet tests, and cannot be deleted using the block-word rule.

More explicitly, successive extraction of carry operands gives
$$
 (E_aE_b f)(R_{ab}x)
       =f(x)\epsilon_b(x)\epsilon_a(R_bx).
$$
The cocycle controls the sum of the two Boolean factors, not their
product. Writing $p=\epsilon_b(x)$ and
$q=\epsilon_a(R_bx)$, it says $p+q=\epsilon_{ab}(x)$; it does not
determine $pq$ from $p+q$. There are useful special cases: if
$ab\equiv1\pmod{2K}$, then $pq=p$; if
$ab\equiv1+K\pmod{2K}$, then $pq=0$.

For a concrete distinction, take $K=16$, $a=3$ and $b=5$.
On odd inputs $\epsilon_{15}$ is identically zero, so the two path
carries agree. Their product is nevertheless one at $x=5$ and zero
at $x=1$. Thus the endpoint XOR alone does not determine the gate.
In this example the product equals $\epsilon_5$, so it is not an
obstruction to a different compact representation.

The two-section certificate correction has precisely this extraction
boundary. For a lower generator, it rewrites the two-section lift as
a known lifted root row plus $F(f\otimes E_cf)$. If an acquired
lower certificate later uses the isolated operand $E_cf$ as a seed,
its own correction can contain another carry multiplication. This
is not the off-diagonal block of a single coherent translation word.
Across different moduli, even the fixed-width cocycle cannot be
applied until the operands, sections and reduction maps are matched.

Preserving the entire typed certificate sum can avoid unnecessary
expansion in the transport subfamily above. It does not supply a
general cancellation among corrections from arbitrary lower
certificate rows: their scales and seeds may differ, and coefficient
equalities at the lower width do not by themselves specify compatible
upper sections. Those actual operations and their costs remain in
the shared acquisition problem.

## 5. Inverse-lift extraction and reuse of transposed rows

There is a useful normalization even for certain extracted products.
Keep the modulus $K$ fixed, and choose the inverse **lift**
$d=a^{-1}\bmod2K$. The cocycle gives
$$
 \epsilon_d(R_ax)=\epsilon_a(x).
$$
Thus, writing $M_e$ for pointwise multiplication by a predicate $e$,
$$
 \boxed{E_dE_a=M_{\epsilon_a},\qquad
        E_aE_d=M_{\epsilon_d}.}
$$
Both are actual input-space projections. Applying the matching
partial permutation once more gives
$$
 E_aE_dE_a=E_a,\qquad E_dE_aE_d=E_d.
$$
For the other inverse lift $d+K$, the matching carry is complemented,
so
$$
                 E_{d+K}E_a=0=E_aE_{d+K}.
$$
These zero laws concern complementary **inverse lifts**; they do not
assert that arbitrary $E_aE_{a+K}$ vanishes.

Every alternating word in $E_a,E_d$ therefore reduces to length at
most two. On a supplied seed $f$, all such operands lie among
$$
 f,\quad E_af,\quad E_df,\quad\epsilon_a f,\quad\epsilon_d f.
$$
For a raw bounded modular-interval seed, each nontrivial mask contains
only one fixed-scale carry predicate. Its generating function uses the
single-carry polytope, with the output map changed back to the source
index for the two pointwise products. Hence this alternating family
has a fixed-dimensional acquisition route without growing the number
of quotient coordinates. The identity is valid for every supplied
seed, but the raw-seed acquisition bound does not imply a cheap
fingerprint for an arbitrary previously acquired seed.

The normalization also applies directly to root-certificate orientation.
At the lower modulus, transposition gives
$$
 D_a(f)^{\mathsf T}=D_d(T_af),\qquad
 P_a(f,g)^{\mathsf T}=P_d(T_af,T_ag).
$$
The inverse-row correction reuses the forward carry:
$$
 \boxed{E_d(T_af)=T_d(E_af)=\epsilon_a f.}
$$
Thus acquiring the forward row and its transposed orientation does
not require a second independent carry predicate. The same reuse
holds for both seeds of a polar row, retaining their coefficients.
If the implementation instead uses the canonical inverse $d_0<K$,
write $ad_0\equiv1+\eta K\pmod{2K}$; its correction is
$E_{d_0}(T_af)=\epsilon_a f+\eta f$. The known lift bit must be
included, and any top root row must retain its actual chosen lift.

These are coefficient identities, so a compiler can apply them to
the operands of a supplied lower certificate without changing its
requested output or success law. They do not show that all acquired
correction words alternate between inverse lifts. Repeated copies of
one carry operator, unrelated scales and changing moduli remain
outside this particular reduction.

## 6. Coherence and what a small group presentation does not prove

Repeated copies of the same carry predicate are idempotent, and a
predicate times its complementary lift is zero. More generally, a
family of retained tests that has been transported to nested interval
conditions on the *same* output residue can be intersected by keeping
their intersection. Compatibility of the scales and residue maps is
part of that test; generic carry histories are not automatically such
a nested family.

Few group generators do not bound the vector-space dimension of all
their mask translates. For $h\ge3$, the standard lifted unit $5$
satisfies
$$
 5^{2^{h-2}}\equiv1+K\pmod{2K}.
$$
Indeed $5^{2^t}-1$ has exact two-adic valuation $t+2$, by induction
using squaring; at $t=h-2$ its odd quotient gives the displayed lift.
Thus its lower action has returned to the identity while its upper
block action has accumulated $E_{5^{2^{h-2}}}=I$. This is the
off-diagonal operator of the **whole word**, not the ordinary operator
power $(E_5)^{2^{h-2}}$. It records the nonsplit cyclic lift and shows
why canonical scales modulo $K$ alone lose information. It does not
prevent the word from being normalized by one product modulo $2K$.

The acquired result is consequently specific and useful: coherent
whole scale words, their two-leg tensor actions, and complete
certificate transports have polynomial normalization without growing
carry depth. Interleaved section selection, recursively isolated
correction operands, growing distinct seeds and functional-coordinate
acquisition remain separate. No expected total-cost or general
factorization statement follows from this normalization alone.

The actual Boolean-sheet coordinate identities and linear-map
composition/projection equations are now checked in
`TwoSheetCarryComposition`; see its
[formal scope](two-sheet-carry-composition-formalization.md). The integer
cocycle, transported-packet interpretation and bit costs remain the
ordinary proofs given here.

`InverseCarryPairs` additionally checks the actual inverse-pair gated
pullbacks, their mask products, triple collapse, complemented zeros and
transported-mask identity. Its
[formal scope](inverse-carry-pairs-formalization.md) keeps the modular
identification and acquisition analysis separate.
