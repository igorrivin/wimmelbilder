# A public common-preimage target for an even-width length class

This is a prospective arithmetic target, not an experiment or a replacement
for the sealed auxiliary-prefix protocol. The current six wide calls retain
their declared multiplier-three packets. The construction below acquires a
different compact packet that reaches both original query domains; it does
not prove a local relation gain.

## 1. Uniform overlap with rounding

Let $N$ be odd with even bit length $n=2m$, put $L=2^{m-1}\ge64$,
and let $S=\lfloor\sqrt N\rfloor$. Thus $2L^2\le N<4L^2$, $S<2L$,
and $K=2^n=4L^2$. Consider the public class $[L,S]$. Let $M$ be its odd
mass, $j=\lceil M/2\rceil$ and $c=L+2j$, the physical
cut immediately after its jth odd point. Its upper safe source/window are

$$
 A=[c,S],\qquad B=[b_0,b_1]
 =\left[\left\lceil\frac NS\right\rceil,
         \left\lfloor\frac Nc\right\rfloor\right].
$$

The rounding formula gives c≤(L+S+3)/2. Because L is divisible by 32,
45L/32 is an integer whose square is strictly below 2L². Consequently
S≥45L/32≥90. In particular L/S≤32/45 and 3/S≤1/30, so

$$
 \frac cS\le\frac12\left(1+\frac{32}{45}+\frac1{30}\right)
 =\frac{157}{180}<\frac78.
$$

Set the ordinary integer hull

$$
 I=[\max(9c,7b_0),\ \min(9S,7b_1)].
$$

It is nonempty, with a quantitative width bound

$$
                 \sup I-\inf I\ge\frac S8-7>4.
$$

To verify this, compare each candidate upper endpoint to each candidate
lower endpoint. Since N≤S²+2S, one has b_0≤S+2. Also
b_1≥N/c−1 and b_0≤N/S+1. Therefore

$$
\begin{aligned}
 9S-9c&\ge9S/8,\\
 9S-7b_0&\ge2S-14,\\
 7b_1-9c&\ge7S^2/c-9c-7\ge S/8-7,\\
 7b_1-7b_0&\ge7N(S-c)/(cS)-14\ge S-14.
\end{aligned}
$$

All four bounds are at least S/8−7 for S≥90, proving the claim. The
interval lies strictly inside [1,K−1], since its upper endpoint is at most
9S<18L<K. Let W consist of its odd points, equivalently the odd-index
interval [⌊inf I/2⌋,⌊(sup I+1)/2⌋). This W is nonempty.

For the additional claim that both nonwrapped preimage pieces contain an
odd point, L≥256 is a simple sufficient threshold. Then S≥360 and I has
width at least 38, exceeding the spacings 18 and 14 between successive
odd multiples of 9 and 7. Thus W contains an odd multiple of each. For
smaller declared geometries, exact signed-ceiling endpoint checks decide
this property; it must not be inferred just from an interval-hull overlap.

## 2. The supplied packet and the test it still needs

Use the [common-preimage compiler](common-preimage-alignment-packets.md):

$$
 U=9^{-1}W,\qquad V=7^{-1}W,\qquad
 \beta=7^{-1}9\pmod K.
$$

Then βU=V, and the exact diagonal constant is the parity of roots
z²=63N mod K inside W. Its low, nonwrapped pieces lie inside A and B,
respectively. The full masks also retain every wrapped piece. They require
at most 9+7=16 intervals and 32 auxiliary endpoints, so the existing
32-cell experimental cap does not automatically cover this extension.
A future version must declare its actual cell/candidate/reference bounds.

These masks escape the specific outside-support argument for the current
three-preimage packet span. They do not necessarily remove the original
full-menu dual. A useful fixed test must separately retain:

- the exact low-piece counts and their membership in A and B;
- the packet's whole tensor coefficient and verified root constant;
- its pairing with each relevant baseline cycle dual;
- the original local relation/value space after all retained corrections.

One changed triangle pairing is weaker than original target readability.
The paired cycle can still survive, and wrapped rectangles or other residual
coordinates cannot be discarded. No positive gain probability follows from
this uniform hull-overlap lemma. No numerical test is reported here.

The subsequent [baseline-dual analysis](nine-seven-baseline-dual-separation.md)
proves a strict ambient constraint at $L\ge256$, then constructs a wrapped
triangle that repairs the original local dual. Thus this single supplied
diagonal still gives no local relation gain; enrichment must defeat the
joint zero-query repairs, not merely change one ambient pairing.

## 3. Boolean atoms are a different proposed interface

One can instead describe atoms by the truth patterns of k supplied modular
interval predicates, including the original query masks. There are at most
2^k patterns. Point membership and membership of a supplied modular root in
each pattern are compact even if a multiplier has large numerical value.
This avoids enumerating that multiplier's many interval preimage pieces at
the descriptor level.

It does **not** provide the rest of the present readout for free. Atom
margins require their exact parity counts; empty/singleton classification,
point acquisition and valid product-range bounds need their own certificates.
An overlap between two transformed atoms requires a count for the combined
Boolean conditions. Compact predicates alone do not implement these counts.
For fixed k one can formulate them with a common odd-index variable and
one integer quotient per modular predicate, splitting complemented bands
into their explicit alternatives. A proved and acquired fixed-dimensional
counting interface would still be required, including its full cost and
certificate scope.

The [fixed-overlay acquisition reduction](fixed-overlay-alignment-acquisition.md)
now supplies that ordinary polynomial counting argument for fixed $k$ and
a declared finite scale list, using a proved fixed-dimensional lattice
algorithm. An implementation and its replay/cost contract remain separate.

The current endpoint catalogue's completeness theorem is for interval atoms;
it does not carry over to arbitrary Boolean atoms. A first such interface
would need to restrict itself to a declared finite scale/packet family, or
prove a new complete catalogue. Likewise, retaining many independent query
cuts can increase k and make 2^k exponential. A constant-size initial length
class, a bound on realized atoms, or another proved closure mechanism is
needed before claiming a polynomial path. This proposal changes the paid
acquisition problem, not the requirement for an actual useful-progress law.
