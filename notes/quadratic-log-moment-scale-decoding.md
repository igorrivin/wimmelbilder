# Quadratic logarithmic moments for scale decoding

This is an ordinary arithmetic acquisition result for a **supplied fixed-overlay partition**. A second logarithmic moment can reduce an exponentially large product-root family to four scales, even when the first physical moments vanish. It does not assert that the resulting alignment rows read an original factor-prefix query, or that their useful-gain probability is bounded below.

## 1. Acquiring the character and its first two moments

Let $K=2^n$, $n\geq3$, and $M=2^{n-2}$. Every odd unit has a unique decomposition

$$
x=(-1)^{\epsilon(x)}5^{\chi(x)}\pmod K,
\qquad \epsilon(x)\in\mathbf F_2,\quad \chi(x)\in\mathbf Z/M\mathbf Z.
$$

Thus $\chi(xy)=\chi(x)+\chi(y)$ and $\epsilon(xy)=\epsilon(x)+\epsilon(y)$. The character discards only the sign; it does not identify the two signs when constructing a candidate physical scale.

Use the integer polynomial $P_n$ from [fixed-overlay mask products](fixed-overlay-mask-products.md). For $x=2u+1$ and $u=2v+r$, $r\in\{0,1\}$, put

$$
t_0(v)=v,\qquad t_1(v)=-v-1,
\qquad (-1)^r x=1+4t_r(v).
$$

The canonical coefficients of $P_n$ modulo $K$ are all divisible by $4$, and

$$
P_n(t)\equiv\log(1+4t)\pmod K.
$$

In particular $P_n(1)/4$ is odd modulo $M$. With

$$
a_n=(P_n(1)/4)^{-1}\pmod M,
\qquad J_n(T)=a_n\,P_n(T)/4\pmod M
$$

(coefficientwise reduction), we obtain $J_n(t_r(v))\equiv\chi(x)\pmod M$. Division by $4$ is performed on the specified integer coefficients before reduction modulo $M$; division by $4$ in $\mathbf Z/K\mathbf Z$ is not being assumed.

For any supplied atom union $A$, acquire

$$
L_1(A)=\sum_{x\in A}\chi(x)\pmod M,
\qquad L_2(A)=\sum_{x\in A}\chi(x)^2\pmod M,
\qquad E(A)=\sum_{x\in A}\epsilon(x)\pmod2.
$$

The same fixed-dimensional quotient polytopes and parity split as in the product note permit weights $J_n(t_r(v))$ and $J_n(t_r(v))^2$. Their degrees are at most $n$ and $2n$. Canonical residue values of $\chi$ need not be counted individually: the polynomial values give the same first and square sums modulo $M$. There are polynomially many polynomial coefficients, all of polynomial bit length; the exact signed integer weighted sums have $O(n^2)$ bits for these weights. At fixed overlay count $k$, the cited weighted-counting theorem is polynomial in the degree and encoded input, not merely a theorem for a separately fixed degree. It therefore acquires both moments in $\mathrm{poly}_k(n,e,E)$ work. Atom-union moments are then sums of the acquired atom moments, with all union preparation paid.

This application uses the uniform-degree weighted generating-function result cited and scoped in the product note: [De Loera--Hemmecke--Köppe--Weismantel, Lemma 3.1 and Lemma 3.3(i)](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/fptasNLIP.pdf). The dyadic logarithm identities are ordinary applications of the log/exp facts already cited there. No generating-function routine is implemented here.

## 2. A second moment gives a linear scale equation

Suppose $\gamma A=B$ as actual masks and $c=|A|=|B|>0$. Write $\delta=\chi(\gamma)$. Translation of the character gives

$$
L_1(B)=L_1(A)+c\delta,
$$

$$
L_2(B)=L_2(A)+2\delta L_1(A)+c\delta^2\pmod M.
$$

Substitute the first equation into the second. The unknown exponent obeys the **linear** congruence

$$
\boxed{\bigl(L_1(A)+L_1(B)\bigr)\delta=L_2(B)-L_2(A)\pmod M.}
$$

Together with $c\delta=L_1(B)-L_1(A)$, this is equivalent to the first and second character-moment equations. It is only a necessary condition for actual mask alignment. The sign separately obeys

$$
c\,\epsilon(\gamma)=E(B)-E(A)\pmod2.
$$

Let $m=n-2$, $t=v_2(c)$, and let $r$ be the valuation of $L_1(A)+L_1(B)$ modulo $2^m$, with $v_2(0)=m$. Each exponent congruence is either inconsistent or fixes one residue class modulo a power of two. Their intersection is either empty or has exactly

$$
2^{\min(t,m,r)}
$$

members modulo $M$. The sign equation is either inconsistent or has $2^{\min(t,1)}$ solutions. Consequently the combined moment tests yield either no scale or exactly

$$
2^{\min(t,1)+\min(t,m,r)}
$$

candidate odd scales. Compute the two reduced odd inverses, check compatibility of their residues, enumerate the remaining exponent lifts and permitted signs, and form $(-1)^\epsilon5^\delta\bmod K$. A zero coefficient is treated as a consistency test on the right-hand side, including the case $m=1$.

Every actual alignment survives these tests. Verify each candidate with the exact overlap count $|\gamma A\cap B|=c$; this final check makes the resulting list exact. Thus $r\leq h$ gives at most $2^{h+1}$ candidates independently of a possibly large $v_2(c)$. The per-pair work is $\mathrm{poly}_k(n,e,E)$ plus the number of candidates times that polynomial. Applying this to all atom-union pairs costs their full $4^E$ enumeration; it is not a free search over unions or endpoint seeds.

There is a stronger parameter determined by the **source mask alone**.
Define, for a nonempty mask,

$$
\tau(A)=\min\{m,v_2(|A|),1+v_2(L_1(A))\},
\qquad v_2(0\bmod M)=m.
$$

First check consistency of $c\delta=L_1(B)-L_1(A)$. If it is consistent,
choose any solution $\delta_0$. Then

$$
L_1(A)+L_1(B)\equiv2L_1(A)+c\delta_0\pmod M,
$$

and consequently

$$
\gcd(M,c,L_1(A)+L_1(B))=\gcd(M,c,2L_1(A))=2^{\tau(A)}.
$$

If the second equation is also consistent, the exponent solution set is
one coset of that kernel, with exactly $2^{\tau(A)}$ members. Including
the sign gives at most $2^{\tau(A)+1}$ scales. No actual alignment is
assumed in this consistency-first algorithm. For an actual alignment,
the same identities show $\tau(B)=\tau(A)$.

For any actual scale, let $C_i$ be the disjoint source masks supplied by
the connected components of its full overlap graph. Every nonempty
aligned atom union is a union of these masks. Both cardinality and
$L_1$ add, so

$$
\min_{\varnothing\ne A\ \text{aligned atom union}}\tau(A)
  =\min_i\tau(C_i).
$$

Indeed each summand has cardinality divisible by $2^t$ and doubled first
character moment divisible by $2^t$ when its $\tau$ is at least $t$;
their union has both divisibilities too, and an individual minimizing
component realizes equality. This does not infer a low valuation from
the mere existence of an aligned mask.

Thus enumerate the nonempty source atom unions with $\tau(A)\leq h$,
their equal-cardinality target unions, and all consistent lifts, then
verify their full overlap graphs. This captures exactly the scales with
some component of $\tau\leq h$ after filtering the acquired graphs by
that property; an unfiltered catalogue may retain additional scales.
It acquires the complete diagonal/polar menu of every retained scale,
with work bounded by

$$
\bigl(2^E+4^E2^{h+1}\bigr)\,\mathrm{poly}_k(n,e,E,q).
$$

Union preparation, exact overlap verification, values and streamed
elimination are all included. In particular $E,h=O(\log n)$ and fixed
$k$ give polynomial acquisition of this declared domain family. The
parameter now combines cardinality with the logarithm of the mask
product, since $L_1(A)=\chi(\prod_{x\in A}x)$. It can be small on
entirely even-cardinality domains where the earlier odd-domain catalogue
is empty. This is a fixed-partition result: its endpoint-dependent
moments are not supplied for free to a fixed-scale endpoint compiler.

## 3. A scalable four-candidate example

Take $n\geq5$, set $P=K/2$, and let

$$
A=\{x\text{ odd}:0<x<P\}\setminus\{1,9\}
  \;\cup\;\{P+3,P+7\}.
$$

The two removed and two added points are distinct and lie on the stated sides of $P$. Hence $c=|A|=M$. The lower-half odd sum is $M^2$, divisible by $K$, and the replacement changes it by

$$
(P+3)+(P+7)-1-9=K.
$$

Therefore the first physical moment $s(A)=\sum_{x\in A}x$ is zero modulo $K$.

The parity of the character on residues $1,3,5,7\pmod8$ is respectively $0,1,1,0$. The lower half has $K/16$ members of each residue class, so its character-sum parity is $K/8\equiv0\pmod2$. Removing $1,9$ changes no parity; adding $P+3,P+7$ changes it by $1$. Thus $L_1(A)$ is odd.

For any public odd $\rho$, put $B=\rho A$. Then

$$
s(B)=\rho s(A)=0\pmod K,
\qquad \prod_{y\in B}y=\rho^M\prod_{x\in A}x=\prod_{x\in A}x\pmod K,
$$

because the exponent of the unit group is $M$. The physical first-moment equation and the full product equation therefore allow **every** odd candidate scale.

In contrast, $c=M$ gives $L_1(B)=L_1(A)$ modulo $M$, and

$$
L_2(B)-L_2(A)=2L_1(A)\chi(\rho)\pmod M.
$$

Since $L_1(A)$ is odd, the new linear test is exactly

$$
\delta\equiv\chi(\rho)\pmod{M/2}.
$$

There are two exponent lifts modulo $M$ and two signs: at most four physical scales survive, and their exact overlaps determine all actual alignments. The actual scale $\rho$ is among them.

This is a fixed-complexity modular-mask family: $A$ is the union of the four physical interval pieces $[3,9)$, $[11,P)$, $[P+3,P+4)$ and $[P+7,P+8)$, restricted to odd units. Four predicates with the fixed public slope $\rho^{-1}$ describe $B$; a constant base partition also retains $A$. Thus fixed-dimensional acquisition applies uniformly in $n$. This is an information and decoding example; $\rho$ is public in its description, and it is not a claim that an unknown factor or a useful original prefix has thereby been found.

## 4. Remaining arithmetic question

The quadratic test can be weak: $L_1(A)+L_1(B)$ may vanish, or have large valuation. Higher character moments give further translation identities, but their usefulness must be proved on the actual aligned masks and original target family. The concrete next question is whether useful alignment certificates on reached factor-prefix partitions admit enough low-valuation **logarithmic** combinations to make the whole acquired menu and its progress polynomial. The example proves that physical moments and product-root multiplicity alone do not settle that question.

Even all unmixed character moments can be insufficient: the lower-half
odd interval $A=\{x\text{ odd}:0<x<K/2\}$ contains exactly one member of
each negation pair $\{x,-x\}$. Its character values are therefore every
element of $\mathbf Z/M\mathbf Z$ once, and the same is true for every
$\gamma A$. All sums $\sum\chi(x)^j$ agree for all translates and all
degrees. This is a limitation of those moment tests, not of alignment
acquisition: this particular mask has a two-endpoint interval description.
It also does not rule out mixed sign-character moments or moments on the
separate $\epsilon=0,1$ classes; $\chi$ discards the sign and the acquired
$E(A)$ records only its total parity.

## 5. Checked finite core

[QuadraticLogMoment.lean](../formalization/Wimmelbilder/QuadraticLogMoment.lean) checks the actual additive-character first/square-moment image formulas and their linear elimination, then specializes them using an actual finite-mask alignment. The [scope note](quadratic-log-moment-formalization.md) records the successful pinned target and existing-umbrella check. Dyadic character construction, weighted acquisition, candidate extraction and the example above remain ordinary.
