# Exact signed cancellation and the residual binomial queries

Work first over any commutative ring $R$, using the images of the integer binomial coefficients. Put

$$
J_e(B;a)=\sum_{0\le k\le B}a^k\binom ek,
$$

and set this sum to zero for integer $B<0$. Coefficients outside $0\le k\le e$ are zero. These are actual scalar contractions, not assumed acquired values. The identities below expose a closed signed channel and specify exactly the remaining unsigned queries. They do not prove polynomial acquisition or report an experiment.

## 1. A signed shared-child contraction really halves the cutoff

The two occurrences of the child polynomial have independent indices $i,j$ coupled by the cutoff. Their signed contraction is

$$
\begin{aligned}
S_e(B;a)
&=\sum_{i+j\le B}(-1)^j a^{i+j}\binom ei\binom ej\\
&=J_e\bigl(\lfloor B/2\rfloor;-a^2\bigr),
\end{aligned}
$$

because

$$
(1+aT)^e(1-aT)^e=(1-a^2T^2)^e.
$$

For a boundary rather than a prefix, the corresponding coefficient is zero when $B$ is odd, and is $(-a^2)^{B/2}\binom e{B/2}$ when $B$ is even. This is an exact contraction of the signed two-copy query. Sharing the child's stored representation does not identify its two indices.

The unsigned contraction is $J_{2e}(B;a)$. Its difference from $S_e$ is twice the part with $j$ odd. Define the actual parity-restricted queries

$$
H_e^{rs}(C;b)
=\sum_{u+v\le C}b^{u+v}\binom e{2u+r}\binom e{2v+s},
\qquad r,s\in\{0,1\},
$$

with nonnegative summation indices and value zero for $C<0$. Splitting the first index into its even and odd parts gives

$$
\boxed{
\begin{aligned}
J_{2e}(B;a)
={}&J_e\bigl(\lfloor B/2\rfloor;-a^2\bigr)\\
&+2aH_e^{01}\bigl(\lfloor(B-1)/2\rfloor;a^2\bigr)\\
&+2a^2H_e^{11}\bigl(\lfloor(B-2)/2\rfloor;a^2\bigr).
\end{aligned}}
$$

The odd-parent update is also division-free:

$$
J_{2e+1}(B;a)=J_{2e}(B;a)+aJ_{2e}(B-1;a).
$$

Every cutoff displayed on the right of the doubling formula is at most half the parent cutoff; the child binomial exponent is $e$. But two of the child queries now restrict the indices to specified parities. They are additional acquired-query obligations, not ordinary $J$ values.

## 2. The alternating target leaves only one residual boundary

For the factoring application take $R=\mathbb Z/N\mathbb Z$ with $N$ odd and $a=-1$. The signed channel remains a $J$ query with weight $-1$, while both residual $H$ queries have weight $+1$:

$$
J_{2e}(B;-1)
=J_e(\lfloor B/2\rfloor;-1)
-2H_e^{01}(\lfloor(B-1)/2\rfloor;1)
+2H_e^{11}(\lfloor(B-2)/2\rfloor;1).
$$

Write $N=2e+1$ and define the boundary versions

$$
K_e^{rs}(b)=\sum_{u+v=b}\binom e{2u+r}\binom e{2v+s},
$$

again zero for $b<0$. Subtracting the adjacent prefixes in the odd-parent update cancels one entire residual family. For every $b\ge0$,

$$
\boxed{
\begin{aligned}
J_N(2b;-1)&=(-1)^b\binom eb+2K_e^{11}(b-1),\\
J_N(2b+1;-1)&=-2K_e^{01}(b).
\end{aligned}}
$$

For example, in the even case the two $H^{01}$ cutoffs coincide and cancel, while the difference of consecutive $H^{11}$ prefixes is $K^{11}(b-1)$. The $J_e$ difference is its single boundary coefficient. In the odd case the signed $J_e$ terms and the $H^{11}$ terms cancel, leaving $-2K^{01}(b)$.

The desired alternating defect prefix is

$$
A_N(B)=1-J_N(B;-1)
      =1-(-1)^B\binom{N-1}{B}.
$$

Thus an even public dyadic cutoff leaves a child binomial boundary plus **one** odd-section square query at half the cutoff. An odd cutoff leaves one even/odd cross query. These statements hold without the semiprime or thin-band promise. In the thin band their combination has the known value $q$ for $A_N(B)$, but the individual right-hand values have not thereby been acquired.

## 3. The even child can itself be a factor separator

There is a stronger consequence on the promised even thin band. Let $N=pq$ for distinct odd primes $p<q$, write $e=(N-1)/2$, and suppose

$$
p\le 2b<\min(2p,q).
$$

Then

$$
\frac{p+1}{2}\le b<p,\qquad b\le\frac{q-1}{2},
\qquad
\boxed{\ \gcd\!\left(\binom eb,N\right)=p.\ }
$$

This needs no Lucas decomposition. The denominator $b!$ is a unit modulo $N$. In the numerator product $\prod_{j=0}^{b-1}(e-j)$, the residues of $e$ modulo $p$ and $q$ are respectively $(p-1)/2$ and $(q-1)/2$. The first residue occurs among the indices $j$ exactly once, since $b<p$, while the second does not occur, since $b\le(q-1)/2$. Thus the numerator is divisible by $p$ and not by $q$, proving the gcd assertion. The numerator product alone therefore gives the same proper factor, without performing a division modulo $N$.

A public all-even pool always contains such a cutoff. Put

$$
S=\lfloor\sqrt N\rfloor,\qquad S_{\rm ev}=S+(S\bmod2),
\qquad B_j=\min(2^j,S_{\rm ev})\quad(j\ge1),
$$

stopping when the cap is reached. Since $q$ is odd and $p\le S<q$, we have $p\le S_{\rm ev}\le q-1$. The first power of two at least $p$ is less than $2p$; clipping it to $S_{\rm ev}$ gives an even $B_j$ in the thin band. The pool has $O(n)$ entries, where $n$ is the bit length of $N$. This slightly raised cap uses the deterministic thin-band argument, not a new assertion about the quarter-endpoint distribution.

Consequently the residual $K^{11}$ query is **optional for a factor-or-value route** on this branch: acquiring the child coefficient, or the verified gcd of its numerator product, already suffices. Directly multiplying its $b$ factors costs $O(b\,\mathrm{poly}(n))$; the paid [monic block method](binomial-factorial-block-acquisition.md) gives the corresponding $\widetilde O((\sqrt b+1)n+\mathrm{poly}(n))$ bound. Halving the index changes this bound by a constant factor, not to a polynomial in $n$. No recursive separator descent or cheap aggregation over further branches is asserted.

## 4. What remains to make general residual halving an algorithm

Let

$$
E_e(X)=\sum_u\binom e{2u}X^u,\qquad
O_e(X)=\sum_u\binom e{2u+1}X^u.
$$

Then $K_e^{01}$ and $K_e^{11}$ are actual boundary coefficients of $E_eO_e$ and $O_e^2$. The familiar identities

$$
E_e^2-XO_e^2=(1-X)^e,\qquad
E_{2e}=E_e^2+XO_e^2,\qquad
O_{2e}=2E_eO_e
$$

verify the formulas above. Using them backwards to replace a residual by an unevaluated parent section merely restores the original boundary query. This does not perform an acquired update.

Nor does a smaller cutoff alone bound all descendants. For example, when $e=2f$,

$$
O_{2f}^2
=4E_f^2O_f^2
=4(1-X)^fO_f^2+4XO_f^4.
$$

Here the exponent halves, but a fourth power of the child odd section appears. A compact notation for that power is allowed; its requested contraction and every subsequent coupled index must still be paid for. The constant-size addition carry or comparator describes the local constraint, not the cost of the attached restricted binomial functions.

One constructive route is a publicly acquired normal form for these **actual** $K^{11}$ and $K^{01}$ descendants, and their shifted-cutoff or boundary variants, with sound updates, a decreasing measure, and a polynomial bound on the total paid states and readout. A verified proper factor can replace a scalar answer, including the child separator above; acquiring every residual is not necessary for factoring. Such a result may exploit binomial-specific relations; it need not provide compression for arbitrary coefficient vectors. It must not count a restored parent coefficient as an evaluated child. The [shared-query interface](binomial-shared-query-interface.md) and [sparse-output distinction](truncated-binomial-sparse-oracle.md) specify those acquisition requirements.

The signed identity is a genuine partial cancellation. The residual sections are the precise point where Cartier-type restrictions re-enter. No closure or expected-work theorem for them is supplied by these identities alone.
