# Admission under the independent three-anchor point law

The current polynomial-cost seed and point sources do not give an
inverse-polynomial common-cubic admission rate. For their independent
uniform eligible-point law, the actual field-admission probability is
at most $\mathrm{poly}(n)/N$, where $n=\mathrm{bitlength}(N)$.
The field may be selected after seeing all three points; it need not
be fixed before the final draw.

Allowing rare expensive selections does not by itself remove the
obstruction. If only the complete mean bit work is polynomial, the
same argument with a work cutoff gives the weaker but still
non-polynomial admission bound $\mathrm{poly}(n)N^{-1/5}$.

This is a bound for the stated source and polynomial-height
one-real-cubic selector. It does not bound early proper-factor exits,
all joint point constructions, or the running time of every factoring
algorithm. The shared-prime source, point source, exact cubic decision
and elementary reader remain valid acquired components.

## 1. The exact source and a uniform relation bound

Let $N=pq$ for distinct odd primes, after the finite preprocessing
and range guards of the
[shared-prime source](shared-prime-coordinate-source.md). Its accepted
labels are three unit primes

$$
              A_0=v,\quad A_1=u_1,\quad A_2=u_2\le H,
 \qquad H^3\le\frac{N^2}{2^{27}n^2}.
$$

At $M=N^2$, use exactly the
[three-class point source](composite-label-point-source.md). For each
fixed completed public environment $(Q,r)$ and the supplied labels,
its point outputs have the product of the three uniform eligible
prime laws. Write

$$
 z_i=\lambda_i l_i,\qquad
 G_i=Qa_i-rb_i=-A_i z_i^2.
$$

The third class always has $\lambda_2=1$; the other multipliers are
fixed by the environment and assigned parity. Every displayed
factor in the modular ratios is a verified unit. Their actual
unit-image requirements are

$$
                 x_i=\psi(\eta_i)=G_i/G_0,
                 \qquad i=1,2.
$$

The [common-cubic decision](three-anchor-cubic-acquisition.md)
selects a one-real irreducible cubic, when its tests pass, together
with two norm-one global units
$\eta_i=(a_i-b_i\alpha)/(a_0-b_0\alpha)$ and a common map.
There is a uniform polynomial bound $B_*(n)\ge1$ on the bit lengths
required in the elementary reader for these two units. Indeed all
point coordinates have $O(n)$ bits. The evaluation matrices have
fixed dimensions; their integer normal forms have polynomial-bit
output. The determinant target, complete cubic progression,
discriminant quartic and the integer selected by its fixed-degree
signature test have polynomial bit length. The monic order and the
two multiplication matrices likewise do. Their degree-three
characteristic polynomials therefore have a uniform polynomial
coefficient-bit bound. One may fix an integer polynomial majorant
$B_*$ from these deterministic operation bounds before sampling.
It is not chosen separately from an unknown successful field.

More precisely take $B_*$ to dominate the bit length of $1+C$,
where $C\ge1$ bounds both characteristic-polynomial coefficient
heights, and set

$$
                            E(n)=132B_*(n)+1.
$$

The [elementary cubic reader](elementary-cubic-unit-readout.md)
then gives an actual nonzero integer relation

$$
              \eta_1^{e_1}\eta_2^{e_2}=1,
              \qquad |e_i|\le E(n).
$$

Both exponents are nonzero. If $\eta_i=1$, then
$(a_i-a_0)=(b_i-b_0)\alpha$; the irrationality of the cubic root
forces the two integer points to coincide, contrary to their
distinct projective slopes. Norm-one units in a one-real cubic
have positive real image and no nontrivial torsion. Thus a relation
with exactly one nonzero exponent would force that unit to equal
one. Dividing a collision relation by its exponent gcd, if desired,
only decreases these bounds.

The same argument applies to any alternative selector on these
points with a certified uniform polynomial coefficient-bit bound
and the same actual two unit images. It does not require the
particular integer parameter chosen by the current signature test.

## 2. Fixing two points leaves few possible third primes

Fix the labels, a good public environment, and the first two point
outputs, hence $z_0,z_1$. On this conditioning the third output
prime $l_2$ is uniform on its actual eligible set $\mathcal E_2$.
The image $x_1=G_1/G_0$ is fixed, and

$$
                  x_2=c_2 l_2^2,\qquad
                  c_2=A_2/(A_0z_0^2)\pmod N
$$

is a fixed unit times $l_2^2$. For each possible exponent pair
$0<|e_1|,|e_2|\le E$, a successful field therefore requires

$$
                           l_2^{2|e_2|}=c_{e_1,e_2}\pmod N
$$

for a fixed unit $c_{e_1,e_2}$. If $e_2<0$, invert the corresponding
unit equation. There are at most $(2E+1)^2$ exponent pairs to test
in this counting argument; no such enumeration is needed by the
source algorithm.

Over either prime residue field, the monic polynomial
$T^{2|e_2|}-c_{e_1,e_2}$ is nonzero and has at most $2|e_2|$
roots. This bound remains valid when the prime divides the exponent.
The Chinese remainder theorem therefore gives at most $4E^2$
residue classes modulo $N$ for each exponent pair. Factoring $N$
or acquiring those roots is not used: this is an upper count.

Put $X_2=M/\sqrt{A_2}$. The third prime lies in an interval of
length at most $X_2$, and the actual range guards give $X_2\ge N$.
Each permitted residue has at most $X_2/N+1\le2X_2/N$ integer
representatives there. Thus all possible relations together allow
at most

$$
                         \frac{8E^2(2E+1)^2 X_2}{N}
$$

third integers, and no more third primes. On the good environment,
the literal prime-population and primitive-point bounds give

$$
                 |\mathcal E_2|
                    \ge\frac{X_2}{4800\cdot16384\log M}.
$$

Dividing the two counts proves the uniform conditional bound

$$
 \Pr(\text{common-cubic admission}\mid
                  Q,r,A_0,A_1,A_2,P_0,P_1,\text{ good})
 \le\frac{8(4800\cdot16384)E^2(2E+1)^2\log M}{N}.
$$

It is harmless if the displayed upper bound exceeds one on a
finite initial range. Crucially the field is not fixed in this
conditioning. The count unions over all bounded relations that
any permitted subsequently chosen field could produce.

## 3. Completing and restarting environments does not hide the loss

The common good-environment event in the point source is defined
before the eligible primes are drawn. Its failure probability,
uniformly over the labels and the acquired prime $Q$, is at most

$$
 \varepsilon_N
   \le C\frac{H^{3/2}(\log M)^3}{M}
   \le C'\frac{(\log N)^3}{Nn}.
$$

The point algorithm does not test membership in this event.
It uses the actual finite proposal-count caps and restarts the
whole environment when a search times out. For each good
environment the three searches all complete with probability at
least $1-3\exp(-c n^2)$, after fixed initial guards. Consequently
one raw environment produces the complete point triple with
probability at least $1/4$ for all sufficiently large inputs.
The prime roots exceed $N$ in this range, so their gcd tests do
not create a competing nonunit-output branch.

The returned environment law is weighted by its actual completion
probability, a number between zero and one. Its total completion
mass is at least $1/4$. Therefore its bad-environment probability
is at most $4\varepsilon_N$. This remains true after repeated
fresh whole-environment attempts. On each fixed returned environment,
the three accepted prime laws are exactly their independent uniform
eligible laws, including under the fixed proposal caps. Thus the
conditional count in Section 2 still applies on its good part.

Averaging first over the first two points, then the completed
environment, and finally the acquired labels gives

$$
 \sigma_N
 \le
 \frac{8(4800\cdot16384)E(n)^2(2E(n)+1)^2\log M}{N}
                  +4\varepsilon_N
 =\frac{\mathrm{poly}(n)}{N}.
$$

Here $\sigma_N$ is the current whole attempt's field-admission
probability without an earlier proper-factor exit. Conditioning
on the earlier seed acquisition can only require the same bound
uniformly over its returned labels, which was proved above.
No independence of the accepted public seed images is used.

## 4. Rare expensive outputs under a mean-work bound

For this extension retain the same independent point law, but do
not assume a uniform polynomial bound on the selector's output
height. Let $T$ be the actual nonnegative complete-attempt bit work,
and suppose $W_N=\mathbb E T$ is finite. Charge the reading or
writing of the explicit degree-three characteristic-polynomial
certificates used for the two-unit readout, including their binary
coefficient encodings. On an admitted output the reader's height
parameter consequently satisfies $B\le T+1$. The bound concerns
these actual encoded certificates, not a free reference to an
unexpanded object of arbitrary height.

For every integer cutoff $L\ge1$, the event that admission occurs
with $T\le L$ is contained in the bounded-relation point set from
Section 2 with

$$
                            E_L=132(L+1)+1.
$$

Do not condition the independent point law on $T\le L$: that
conditioning could bias it. Instead bound this event as a subset
of the original point space, by the union over the fixed finite
list of exponents. Markov's inequality bounds the complementary
work event. Therefore

$$
 \sigma_N\le\frac{W_N}{L}
        +C\frac{(L+1)^4\log M}{N}+4\varepsilon_N,
$$

for an absolute constant $C$ containing the explicit population
constants above. No independence between work and admission, or
between work and any point, is used.

Take the acquired integer $L=\lceil N^{1/5}\rceil$. Then
$L\ge N^{1/5}$ and $L+1\le3N^{1/5}$, so

$$
                  \sigma_N
                    \le (W_N+C'\log M)N^{-1/5}
                                    +4\varepsilon_N.
$$

In particular polynomial mean work gives
$\sigma_N\le\mathrm{poly}(n)N^{-1/5}$. This covers arbitrary
height tails under that paid mean-work premise. It does not
replace the sharper $\mathrm{poly}(n)/N$ bound for the current
uniformly bounded selector.

## 5. The resulting construction target

The current independent-point law therefore cannot have a uniform
inverse-polynomial field-admission lower bound. Choosing the field
after those independent points does not remove this limitation.
The earlier fixed-field support theorem is a narrower statement;
the present obstruction uses the bounded exact relation supplied
by every admitted one-real cubic.

This conclusion does not give a lower bound on total factoring
work: early gcd exits are outside the count. It also does not
cover correlated or adaptively acquired point laws, a different
incidence map, or higher-degree fields. Section 4 states precisely
the additional conclusion available for selectors with only a
polynomial expected-work bound and explicit paid certificates.

The acquired shared-prime seeds, monic common-order map and complete
cubic decision can be reused. A next construction seeking a faster
complete rate must change the joint point law or another stated
hypothesis, and charge that new acquisition while preserving the
complete saved-root fibers. An inverse-polynomial claim for the
present independent-point admission event would contradict the
bound just proved.
