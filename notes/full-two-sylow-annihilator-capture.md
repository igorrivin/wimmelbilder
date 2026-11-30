# Full two-Sylow capture and order-eight torsion in the prescribed-point elliptic route

The [one-prime odd-annihilator reduction](slow-growth-one-sided-annihilator.md)
(manuscript Section 385) tests the odd smooth-power product
$$M_{L,N}=\prod_{\substack{3\le r\le L\\r\text{ prime}}}r^{\lfloor\log_r N\rfloor}$$
on the [single-square curve](odd-annihilator-square-certificate.md)
$E_A:y^2=x^3+Ax^2+Bx$ ($B=R^{-1}-R^2-AR$) at the prescribed point
$P=(R,1)$, where $R\equiv h^2\pmod N$ hides a single private root $h$.
Because $(0,0)\in E_A(\mathbb F_\ell)[2]$, the group order
$\#E_A(\mathbb F_\ell)$ is always even. The odd scalar does not annihilate
a point of even local order, although the old one-prime algorithm can
still factor when the other local order is odd and smooth. Conversely,
multiplying naively by $2^{\lfloor\log_2 N\rfloor}$ forfeits the saved-root
readout whenever both prime factors of a balanced semiprime $N=pq$ reach
the identity $O$ at the same positive $2$-adic step $e_p=e_q\ge1$: the
predecessor $C_{e-1}=[2^{e-1}M_{L,N}]P$ then lands in
$E_A[2]\setminus\{O\}$—either at $(0,0)$ or at a root $(x_*,0)$ of
$x^2+Ax+B=0$—where $E_A$ possesses no private square root of $B$ or of
the discriminant $\Delta=A^2-4B$.

This note eliminates the odd-order restriction completely and at the same
time forces $8\mid\#E(\mathbb F_\ell)$ on **every** accepted curve:

1. **Rational $32$-to-$1$ curve-and-point source (§§1–3):** From three
   uniform private residues $(h_1,t_1,t_2)\in(\mathbb Z/N\mathbb Z)^3$,
   we construct a public Weierstrass curve $E:y^2=x^3+Ax^2+Bx$ and
   affine point $P=(R,Y_0)$ passing an explicit gcd gate with probability
   $$\prod_{\ell\mid N}\frac{(\ell-1)(\ell-c_{1,\ell})(\ell-c_{2,\ell})}{\ell^3}
     \;\ge\;\prod_{\ell\mid N}\frac{(\ell-1)(\ell-5)(\ell-9)}{\ell^3}
     \;=\;1-O(1/p),$$
   where $(c_{1,\ell},c_{2,\ell})=(5,9)$ for $\ell\equiv1\pmod4$ and
   $(3,7)$ for $\ell\equiv3\pmod4$ (exceeding $1/33$ for $p,q\ge13$ and
   $1/2$ for $p,q\ge47$). Every nonempty local fiber over
   $(R,Y_0,A,B)\in\mathbb F_\ell^4$ has **exact cardinality $32$**, acted
   on freely and transitively by an explicit rational representation of
   the wreath product $V_4\wr C_2$. Fixed-point-free involutions in this
   group preserve $(R,Y_0,A,B)$ while negating saved square roots $h_1$
   of $R$, $h_B$ of $B$, $h_B h_1^{-1}$ of $B R^{-1}$, and $h_\Delta$ of
   $\Delta=A^2-4B$, guaranteeing exact $512/1024=1/2$ conditional factor
   extraction on every modulo-$N$ fiber.
2. **Explicit pre-halving, order-$8$ torsion, and Hasse surjectivity (§4):**
   Every accepted curve has full rational $2$-torsion
   $E(\mathbb F_\ell)[2]\cong(\mathbb Z/2\mathbb Z)^2$, an explicit
   rational half-point $Q_0\in E(\mathbb F_\ell)$ satisfying
   $[2]Q_0=P\notin E(\mathbb F_\ell)[2]$, and—by a $3$-vertex tournament
   argument on the $2$-torsion roots—a subgroup isomorphic to
   $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$. Hence
   $8\mid\#E(\mathbb F_\ell)$ on **every** accepted draw. This is a
   property of the new source; [Section 383's](odd-order-curve-frequency.md)
   $\ge1/64$ bound concerns odd point orders under a different source law.
   The odd part $o_\ell$ of
   $\mathrm{ord}_\ell(P)$ satisfies
   $$o_\ell\;\le\;\frac{\#E(\mathbb F_\ell)}{8}
           \;\le\;\frac{\ell+1+2\sqrt\ell}{8}\;<\;\frac{\ell}{4}
           \qquad(\ell\ge13),$$
   shrinking the odd cofactor bound by $4\times$ at each prime
   ($\mathrm{lcm}(o_p,o_q)<N/16$ vs. $<N$). Furthermore, via Deuring's
   lifting theorem on the index-$2$ superorder $\mathbb Z[(\pi-1)/2]$ in
   the ordinary case and an explicit bijection on $y^2=x^3-x$ in the
   supersingular case, the family surjectively realizes every multiple
   of $8$ in the Hasse interval $[\ell+1-2\sqrt\ell,\,\ell+1+2\sqrt\ell]$
   for all $\ell\ge23$.
3. **Complete $2$-Sylow ladder and full-smoothness one-prime capture (§§5–6):**
   Evaluating $C_0=[m]P$ (for any publicly generated odd $m>0$, such as
   $M_{L,N}$) followed by the $n$-step doubling ladder $C_e=[2]C_{e-1}$
   ($1\le e\le n$) captures **every** trial in $S_p\cup S_q$, where
   $S_\ell$ is the event that $[2^{e_\ell}m]P=O$ in $E(\mathbb F_\ell)$
   for some $0\le e_\ell\le n$. Without assuming independence between
   $S_p$ and $S_q$, raw trial success satisfies
   $$s_N\;\ge\;\Pr(S_p\mathbin\triangle S_q)+\tfrac12\Pr(S_p\cap S_q)
        \;\ge\;\tfrac12\Pr(S_p\cup S_q).$$
   For $m=M_{L,N}$, $S_\ell$ holds whenever $\mathrm{ord}_\ell(P)$ is
   $L$-smooth of **any** parity (even or odd), and the extra $n$
   doublings add only $O(n^3)$ bit work to the $\mathrm{poly}(n,L)$ trial.

**Scope and epistemic boundaries:** Thirteen finite commutative-ring and
indicator identities are formalized in
[`formalization/Wimmelbilder/FullTwoSylowAnnihilator.lean`](../formalization/Wimmelbilder/FullTwoSylowAnnihilator.lean)
(documented in [`notes/full-two-sylow-annihilator-formalization.md`](full-two-sylow-annihilator-formalization.md))
and eight symbolic families, complete local fibers for the tested primes,
and selected CRT-fiber controls are independently checked in
[`code/check_full_two_sylow_capture.py`](../code/check_full_two_sylow_capture.py).
As in [Section 385](slow-growth-one-sided-annihilator.md), this note
establishes the full-parity capture reduction for its new source
$\mathbb ET_N\le P(n)+2\mu_N/\Pr(S_p\cup S_q)$ and a $4\times$ smaller
odd cofactor bound, but does **not** claim an unconditional lower bound
of the form $n^{-O(g(n))}$ on the one-prime $L$-smooth point-order rate
$\Pr(S_p\cup S_q)$; the repository's unconditional complete factoring
bound remains [$L_N[1/3,72935/852]$](joint-parameter-complete-descent.md).
No domination of the old source's smooth-order probability is asserted.

---

## 1. Preprocessing and exact uniform residue sampling

Let $N\ge4$ be an input semiprime and $n=\mathrm{bitlength}(N)=\lfloor\log_2 N\rfloor+1$,
so $2^{n-1}\le N<2^n$.

1. **Deterministic preprocessing ($O(n^2)$ bit work):**
   - Test $2\mid N$ and trial divide $N$ by $3,5,7,11$. If a proper
     divisor is found, return it immediately.
   - Compute $s_0=\lfloor\sqrt N\rfloor$ by the digit-by-digit integer
     square-root algorithm in $O(n^2)$ schoolbook bit operations;
     if $s_0^2=N$, return $s_0$.
   - On the remaining semiprime branch, $N=pq$ for **distinct primes
     $13\le p<q$**, and $\gcd(6,N)=1$.

2. **Unbiased sampling in $\{0,\ldots,N-1\}$ ($O(n)$ expected bit work):**
   To sample a single integer uniformly from $\{0,\ldots,N-1\}$ using
   fair internal coins:
   - Draw $n$ independent fair bits to form $z\in\{0,\ldots,2^n-1\}$.
   - If $z<N$, output $z$; otherwise discard $z$ and repeat.
   Since $N\ge2^{n-1}$, each $n$-bit draw succeeds with probability
   $N/2^n\ge1/2$, consuming at most $2$ expected draws ($<2n$ expected
   coins and $O(n)$ expected comparison work), and the accepted output
   is **exact-uniform** on $\{0,\ldots,N-1\}$. Applying this sampler
   three times independently produces a triple
   $(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$ in $<6n$ expected coin tosses
   and $O(n)$ expected bit work. By the Chinese Remainder Theorem
   $\mathbb Z/N\mathbb Z\cong\mathbb F_p\times\mathbb F_q$, the local
   projections $(h_1,t_1,t_2)\bmod p\in\mathbb F_p^3$ and
   $(h_1,t_1,t_2)\bmod q\in\mathbb F_q^3$ are **exact-independent and
   exact-uniform**.

---

## 2. The rational curve-and-point source and exact gate count

Given $(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$, execute the following public
gate and curve construction over $\mathbb Z/N\mathbb Z$:

1. Compute $g_0=\gcd(h_1t_1t_2\bmod N,\,N)$. If $1<g_0<N$, return the
   proper factor $g_0$; if $g_0=N$, reject the draw.
2. Compute $d_1\equiv1+t_1^2\pmod N$, $d_2\equiv1+t_2^2\pmod N$, and
   $g_1=\gcd(d_1d_2\bmod N,\,N)$. If $1<g_1<N$, return $g_1$; if
   $g_1=N$, reject the draw. Otherwise compute $z_1\equiv d_1^{-1}\pmod N$
   and $z_2\equiv d_2^{-1}\pmod N$ via the extended Euclidean algorithm.
3. Define the rational circle coordinates and public curve/point tuple:
   $$s\equiv 2t_1z_1,\qquad r\equiv 2t_2z_2,\qquad
     u_1\equiv(1-t_1^2)z_1,\qquad u_2\equiv(1-t_2^2)z_2\pmod N,$$
   $$R\equiv h_1^2,\qquad Y_0\equiv h_1^3u_1u_2,\qquad
     A\equiv -R(s^2+r^2),\qquad B\equiv R^2s^2r^2\pmod N,$$
   and set $\Delta\equiv A^2-4B\pmod N$.
4. Compute $g_2=\gcd(Y_0B\Delta\bmod N,\,N)$. If $1<g_2<N$, return $g_2$;
   if $g_2=N$, reject the draw.
5. On the remaining unit-gate branch ($g_0=g_1=g_2=1$), publish ONLY
   $(R,Y_0,A,B)$ (defining $E:y^2=x^3+Ax^2+Bx$ and $P=(R,Y_0)$), while
   retaining privately the three residues
   $$h_1\bmod N,\qquad h_B\equiv Rsr\pmod N,\qquad
     h_\Delta\equiv R(s^2-r^2)\pmod N.$$

### Lemma 2.1 (Commutative-ring curve, square, and discriminant identities)

*Let $\mathcal R$ be any commutative ring, and let
$h_1,t_1,t_2,z_1,z_2\in\mathcal R$ satisfy $(1+t_1^2)z_1=1$ and
$(1+t_2^2)z_2=1$. Define $s,r,u_1,u_2,R,Y_0,A,B,\Delta,h_B,h_\Delta\in\mathcal R$
by the formulas of Step 3 and Step 5. Then:*

1. *$1-s^2=u_1^2$ and $1-r^2=u_2^2$.*
2. *$Y_0^2=R^3+AR^2+BR=R(R-Rs^2)(R-Rr^2)$.*
3. *$B=h_B^2$ and $\Delta=A^2-4B=h_\Delta^2$.*
4. *$s^2-r^2=4(t_1-t_2)(t_1+t_2)(1-t_1t_2)(1+t_1t_2)z_1^2z_2^2$.*

*Proof.*
(1) Using $(1+t_1^2)z_1=1$,
$$1-s^2=\bigl((1+t_1^2)z_1\bigr)^2-(2t_1z_1)^2
       =\bigl((1+2t_1^2+t_1^4)-4t_1^2\bigr)z_1^2
       =(1-t_1^2)^2z_1^2=u_1^2,$$
and identically $1-r^2=u_2^2$.

(2) Expanding $R(R-Rs^2)(R-Rr^2)$ with $R=h_1^2$ gives
$$R(R-Rs^2)(R-Rr^2)
  =R^3-R^2(s^2+r^2)\cdot R+R^2s^2r^2\cdot R
  =R^3+AR^2+BR,$$
while on the other hand, substituting (1) gives
$$R(R-Rs^2)(R-Rr^2)
  =R^3(1-s^2)(1-r^2)
  =h_1^6u_1^2u_2^2=(h_1^3u_1u_2)^2=Y_0^2.$$

(3) $B=R^2s^2r^2=(Rsr)^2=h_B^2$, and
$$\Delta=A^2-4B
  =R^2(s^2+r^2)^2-4R^2s^2r^2
  =R^2\bigl(s^4+2s^2r^2+r^4-4s^2r^2\bigr)
  =R^2(s^2-r^2)^2=h_\Delta^2.$$

(4) Substituting $s=2t_1z_1$, $r=2t_2z_2$, $1=(1+t_2^2)z_2$, and
$1=(1+t_1^2)z_1$ yields
$$\begin{aligned}
s^2-r^2
&=\bigl(4t_1^2(1+t_2^2)^2-4t_2^2(1+t_1^2)^2\bigr)z_1^2z_2^2\\
&=4\bigl(t_1^2+2t_1^2t_2^2+t_1^2t_2^4-t_2^2-2t_1^2t_2^2-t_1^4t_2^2\bigr)z_1^2z_2^2\\
&=4\bigl((t_1^2-t_2^2)-t_1^2t_2^2(t_1^2-t_2^2)\bigr)z_1^2z_2^2\\
&=4(t_1^2-t_2^2)(1-t_1^2t_2^2)z_1^2z_2^2
 =4(t_1-t_2)(t_1+t_2)(1-t_1t_2)(1+t_1t_2)z_1^2z_2^2.\quad\blacksquare
\end{aligned}$$

At an odd prime $\ell\mid N$, the cubic $f(x)=x^3+Ax^2+Bx=x(x-Rs^2)(x-Rr^2)$
has discriminant $\mathrm{disc}(f)=(Rs^2)^2(Rr^2)^2(Rs^2-Rr^2)^2=B^2\Delta$,
and the Weierstrass equation $E:y^2=f(x)$ has discriminant
$\Delta_E=16B^2\Delta$. Since $\ell\ge13$ is odd, $\gcd(Y_0B\Delta,N)=1$
implies $\Delta_E\not\equiv0\pmod\ell$ (so $E/\mathbb F_\ell$ is a
nonsingular elliptic curve), $Y_0\not\equiv0\pmod\ell$ (so
$P=(R,Y_0)\notin E(\mathbb F_\ell)[2]$ and $P\ne O$), and
$h_1,h_B,h_\Delta\in(\mathbb Z/N\mathbb Z)^\times$.

### Lemma 2.2 (Exact local nonvanishing count and constant expected gate trials)

*For an odd prime $\ell\ge5$, let $\mathcal V_\ell\subseteq\mathbb F_\ell^3$
be the set of triples $(h_1,t_1,t_2)\in\mathbb F_\ell^3$ satisfying
$$h_1t_1t_2(1+t_1^2)(1+t_2^2)\ne0
  \quad\text{and}\quad
  Y_0B\Delta\ne0\quad\text{in }\mathbb F_\ell.$$
Then:*
$$|\mathcal V_\ell|=\begin{cases}
  (\ell-1)(\ell-5)(\ell-9), & \text{if }\ell\equiv1\pmod4,\\[4pt]
  (\ell-1)(\ell-3)(\ell-7), & \text{if }\ell\equiv3\pmod4.
\end{cases}$$
*Consequently, for $N=pq$ with distinct primes $p,q\ge13$, a uniform draw
$(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$ either yields a proper factor of $N$
during Steps 1–4 or passes the unit gate $g_0=g_1=g_2=1$ with probability
at least
$$\frac{|\mathcal V_p|}{p^3}\cdot\frac{|\mathcal V_q|}{q^3}
  \;\ge\;\frac{(p-1)(p-5)(p-9)}{p^3}\cdot\frac{(q-1)(q-5)(q-9)}{q^3}
  \;>\;\left(\frac{384}{2197}\right)^2\;>\;\frac{1}{33}.$$*

*Proof.* Over the field $\mathbb F_\ell$ ($\ell\ge5$), suppose
$h_1t_1t_2(1+t_1^2)(1+t_2^2)\ne0$. Then $z_1,z_2,R,s,r\in\mathbb F_\ell^\times$,
so $B=R^2s^2r^2\ne0$ automatically. Moreover:
- $Y_0=h_1^3(1-t_1^2)(1-t_2^2)z_1z_2\ne0\iff t_1^2\ne1\text{ and }t_2^2\ne1$;
- By Lemma 2.1(3)–(4) and $2R z_1 z_2\ne0$,
  $\Delta=h_\Delta^2\ne0\iff(t_1-t_2)(t_1+t_2)(1-t_1t_2)(1+t_1t_2)\ne0
  \iff t_2\notin\{t_1,-t_1,t_1^{-1},-t_1^{-1}\}$.

Let $\mathcal F_0=\{t\in\mathbb F_\ell:t=0\text{ or }t^2=1\text{ or }t^2=-1\}$.
Since $\ell\ge5$, $0,1,-1$ are $3$ distinct elements of $\mathbb F_\ell$.
If $\ell\equiv3\pmod4$, $-1$ has no square root in $\mathbb F_\ell$, so
$|\mathcal F_0|=3$. If $\ell\equiv1\pmod4$, $-1$ has two distinct square
roots $\pm\iota\in\mathbb F_\ell$, and $(\pm\iota)^2=-1\notin\{0,1\}$, so
$|\mathcal F_0|=5$.

Now count $(h_1,t_1,t_2)\in\mathcal V_\ell$:
1. $h_1\in\mathbb F_\ell\setminus\{0\}$ has exactly $\ell-1$ choices.
2. $t_1\in\mathbb F_\ell\setminus\mathcal F_0$ has $\ell-|\mathcal F_0|$
   choices ($\ell-5$ or $\ell-3$).
3. Fix any $t_1\in\mathbb F_\ell\setminus\mathcal F_0$, and put
   $\mathcal O(t_1)=\{t_1,-t_1,t_1^{-1},-t_1^{-1}\}$. Notice first that
   $\mathcal F_0\setminus\{0\}$ is closed under negation and inversion,
   so $t_1\notin\mathcal F_0$ implies $\mathcal O(t_1)\cap\mathcal F_0=\emptyset$.
   Second, the $4$ expressions in $\mathcal O(t_1)$ are pairwise distinct:
   - $t_1=-t_1\implies 2t_1=0\implies t_1=0\in\mathcal F_0$;
   - $t_1=t_1^{-1}$ or $-t_1=-t_1^{-1}\implies t_1^2=1\implies t_1\in\mathcal F_0$;
   - $t_1=-t_1^{-1}$ or $-t_1=t_1^{-1}\implies t_1^2=-1\implies t_1\in\mathcal F_0$;
   - $t_1^{-1}=-t_1^{-1}\implies 2t_1^{-1}=0$, impossible.
   Hence $|\mathcal F_0\cup\mathcal O(t_1)|=|\mathcal F_0|+4$, leaving
   exactly $\ell-(|\mathcal F_0|+4)$ valid choices for $t_2$.

Multiplying the three counts gives $|\mathcal V_\ell|$. Finally, if a
draw $(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$ satisfies
$(h_1,t_1,t_2)\bmod p\in\mathcal V_p$ and $(h_1,t_1,t_2)\bmod q\in\mathcal V_q$,
then $h_1t_1t_2$, $(1+t_1^2)(1+t_2^2)$, and $Y_0B\Delta$ are units modulo
both $p$ and $q$, hence units modulo $N$, so $g_0=g_1=g_2=1$. By CRT
independence, this event has probability $(|\mathcal V_p|/p^3)(|\mathcal V_q|/q^3)$;
any proper-gcd exit on draws outside $\mathcal V_p\times\mathcal V_q$ only
adds to success. At $\ell=13$, $(12\cdot8\cdot4)/13^3=384/2197$, and
$(384/2197)^2=147456/4826809>1/33$. $\blacksquare$

---

## 3. Structure of the order-$32$ fiber group and conditional sign law

For each prime $\ell\ge13$, let $\Phi_\ell:\mathcal V_\ell\to\mathbb F_\ell^4$
denote the public projection
$$\Phi_\ell(h_1,t_1,t_2)=(R,Y_0,A,B).$$

### Proposition 3.1 (Simply transitive $V_4\wr C_2$ fiber action and exact cardinality $32$)

*For every prime $\ell\ge13$:*
1. *The rational maps $\sigma_1,\sigma_2,\sigma_3:\mathcal V_\ell\to\mathcal V_\ell$
   defined by
   $$\sigma_1(h_1,t_1,t_2)=(-h_1,\,t_1^{-1},\,t_2),\quad
     \sigma_2(h_1,t_1,t_2)=(h_1,\,-t_1,\,t_2),\quad
     \sigma_3(h_1,t_1,t_2)=(h_1,\,t_2,\,t_1)$$
   are well-defined involutions satisfying $\Phi_\ell\circ\sigma_i=\Phi_\ell$
   for $i=1,2,3$, and generate a subgroup
   $G=\langle\sigma_1,\sigma_2,\sigma_3\rangle\le\mathrm{Aut}(\mathcal V_\ell)$
   isomorphic to the wreath product $V_4\wr C_2$ of order $32$.*
2. *For every public image $(R,Y_0,A,B)\in\Phi_\ell(\mathcal V_\ell)$,
   $G$ acts **freely and transitively** on the fiber
   $\Phi_\ell^{-1}(R,Y_0,A,B)$, which therefore has **exact cardinality
   $32$**.*
3. *On every fiber $\Phi_\ell^{-1}(R,Y_0,A,B)$, each of the four private
   functions $h_1$, $h_B=Rsr$, $h_Bh_1^{-1}=h_1sr$, and
   $h_\Delta=R(s^2-r^2)$ takes two opposite nonzero values in
   $\mathbb F_\ell^\times$, each with multiplicity exactly $16$.*

*Proof.*
**(1) Invariance and wreath-product structure.** Let $(h_1,t_1,t_2)\in\mathcal V_\ell$.
Since $\mathcal F_0\setminus\{0\}$ is closed under negation and inversion
and $\mathcal O(-t_1)=\mathcal O(t_1^{-1})=\mathcal O(t_1)$, each
$\sigma_i$ maps $\mathcal V_\ell$ into $\mathcal V_\ell$ and satisfies
$\sigma_i^2=\mathrm{id}$. Check $\Phi_\ell$-invariance:
- **For $\sigma_1$:** $(-h_1)^2=h_1^2=R$. Putting $z_1'=(1+t_1^{-2})^{-1}=t_1^2z_1$,
  we have
  $$2t_1^{-1}z_1'=2t_1^{-1}(t_1^2z_1)=2t_1z_1=s,\qquad
    (1-t_1^{-2})z_1'=(t_1^2-1)z_1=-u_1.$$
  Hence $s$ and $r$ are unchanged (fixing $A$ and $B$), while
  $(-h_1)^3(-u_1)u_2=(-h_1^3)(-u_1)u_2=h_1^3u_1u_2=Y_0$.
- **For $\sigma_2$:** $(-t_1)^2=t_1^2$, so $z_1,u_1,R,Y_0$ are unchanged
  and $s\mapsto -s$, leaving $s^2,A,B$ unchanged.
- **For $\sigma_3$:** swapping $t_1\leftrightarrow t_2$ swaps
  $s\leftrightarrow r$ and $u_1\leftrightarrow u_2$, leaving the symmetric
  expressions $R,Y_0,A,B$ unchanged.

On a single coordinate $t\in\mathbb F_\ell\setminus\mathcal F_0$, negation
$\nu(t)=-t$ and inversion $\iota(t)=t^{-1}$ commute because
$\nu(\iota(t))=-t^{-1}=(-t)^{-1}=\iota(\nu(t))$, generating a Klein
four-group $V_4=\{\mathrm{id},\nu,\iota,\nu\iota\}\cong C_2\times C_2$.
Conjugating $\sigma_1,\sigma_2$ by $\sigma_3$ produces
$\sigma_1'(h_1,t_1,t_2)=(-h_1,t_1,t_2^{-1})$ and
$\sigma_2'(h_1,t_1,t_2)=(h_1,t_1,-t_2)$. Thus $G$ acts on the $(t_1,t_2)$
coordinates as the full wreath product
$(V_4\times V_4)\rtimes\langle\sigma_3\rangle=V_4\wr C_2$ of order
$4\times4\times2=32$, while its action on $h_1$ is completely determined
by the sign character $\epsilon:V_4\wr C_2\to\{\pm1\}$ sending each
coordinate inversion $\iota$ to $-1$ and $\nu,\sigma_3$ to $+1$. Hence
$|G|=32$.

**(2) Freeness and exact fiber cardinality $32$.** Fix $(h_1,t_1,t_2)\in\mathcal V_\ell$
and suppose $g\in G$ fixes $(h_1,t_1,t_2)$. Write $g$ in $V_4\wr C_2$ as
$(g_1,g_2)\sigma_3^\delta$ with $g_1,g_2\in V_4$ and $\delta\in\{0,1\}$.
Notice $V_4$ preserves $s(t)^2$: $s(-t)=-s(t)$ and $s(t^{-1})=s(t)$. If
$\delta=1$, then $g$ sends $t_1\mapsto g_1(t_2)$, so fixedness $g_1(t_2)=t_1$
implies $s^2=s(t_1)^2=s(g_1(t_2))^2=s(t_2)^2=r^2$, contradicting
$\Delta=R^2(s^2-r^2)^2\ne0$. Therefore $\delta=0$, so $g_1(t_1)=t_1$ and
$g_2(t_2)=t_2$. By Lemma 2.2, the $4$ elements
$\{t_i,-t_i,t_i^{-1},-t_i^{-1}\}$ are pairwise distinct for $i=1,2$,
forcing $g_1=g_2=\mathrm{id}$ and hence $g=\mathrm{id}$. Thus the orbit
$G\cdot(h_1,t_1,t_2)\subseteq\Phi_\ell^{-1}(R,Y_0,A,B)$ has exact size $32$.

For the reverse inequality $|\Phi_\ell^{-1}(R,Y_0,A,B)|\le32$, let
$(\tilde h_1,\tilde t_1,\tilde t_2)\in\Phi_\ell^{-1}(R,Y_0,A,B)$ with
associated $\tilde s,\tilde r,\tilde u_1,\tilde u_2$:
1. The polynomial $T^2+AT+B=(T-R\tilde s^2)(T-R\tilde r^2)\in\mathbb F_\ell[T]$
   has nonzero discriminant $\Delta\ne0$ and hence $2$ distinct roots in
   $\mathbb F_\ell$; since $R\ne0$, there are at most $2$ ordered pairs
   $(\tilde s^2,\tilde r^2)$.
2. For fixed $\tilde s^2\in\mathbb F_\ell^\times$, there are at most $2$
   square roots $\tilde s\in\mathbb F_\ell^\times$, and for each fixed
   $\tilde s\ne0$, the relation $2\tilde t_1=\tilde s(1+\tilde t_1^2)$ is
   the quadratic equation $\tilde s\tilde t_1^2-2\tilde t_1+\tilde s=0$
   of nonzero leading coefficient $\tilde s$, which has at most $2$ roots
   in $\mathbb F_\ell$. Thus there are at most $2\times2=4$ choices for
   $\tilde t_1$ and similarly at most $4$ choices for $\tilde t_2$ per
   ordered pair $(\tilde s^2,\tilde r^2)$.
3. Once $(\tilde t_1,\tilde t_2)$ is fixed, $\tilde u_1\tilde u_2\ne0$
   (as $Y_0\ne0$) and $\tilde h_1^2=R\ne0$ uniquely determine
   $$\tilde h_1=\frac{\tilde h_1^3}{R}
               =\frac{Y_0}{R\tilde u_1\tilde u_2}.$$
Multiplying gives $|\Phi_\ell^{-1}(R,Y_0,A,B)|\le2\times4\times4\times1=32$.
Combining with $|G\cdot(h_1,t_1,t_2)|=32$ proves
$\Phi_\ell^{-1}(R,Y_0,A,B)=G\cdot(h_1,t_1,t_2)$ of exact size $32$.

**(3) Exact $16:16$ sign balance.** On $\Phi_\ell^{-1}(R,Y_0,A,B)$:
- $\sigma_1$ is a fixed-point-free involution sending
  $h_1\mapsto -h_1$;
- $\sigma_2$ is a fixed-point-free involution sending $s\mapsto -s$ while
  fixing $h_1,R,r$, hence sending $h_B=Rsr\mapsto -h_B$ and
  $h_Bh_1^{-1}=h_1sr\mapsto -h_Bh_1^{-1}$;
- $\sigma_3$ is a fixed-point-free involution swapping $s\leftrightarrow r$
  while fixing $R$, hence sending $h_\Delta=R(s^2-r^2)\mapsto R(r^2-s^2)=-h_\Delta$.

Because $h_1,h_B,h_Bh_1^{-1},h_\Delta\in\mathbb F_\ell^\times$ and
$\ell\ge13$ is odd, $x\ne -x$ for every $x\in\mathbb F_\ell^\times$. Each
involution therefore partitions the $32$-element fiber into $16$ two-element
orbits of opposite signs. $\blacksquare$

### Corollary 3.2 (Exact $1/2$ conditional factor readout on modulo-$N$ fibers)

*Let $N=pq$ with distinct primes $p,q\ge13$. Conditional on the event that
$(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$ passes the unit gate $g_0=g_1=g_2=1$,
on its public image $(R,Y_0,A,B)=\Phi_N(h_1,t_1,t_2)$, and on any
independent public random tape $\omega_{\rm pub}$:*

1. *The pair $((h_1,t_1,t_2)\bmod p,\,(h_1,t_1,t_2)\bmod q)$ is uniformly
   distributed on the $1024$-element product fiber
   $\Phi_p^{-1}(R,Y_0,A,B)\times\Phi_q^{-1}(R,Y_0,A,B)$.*
2. *Let $d=d(N,R,Y_0,A,B,\omega_{\rm pub})\in(\mathbb Z/N\mathbb Z)^\times$
   be **any** residue computed solely from the public data and
   $\omega_{\rm pub}$.*
   - *If $d^2\equiv R\pmod N$, then $\Pr(\gcd(d-h_1,N)\in\{p,q\}\mid R,Y_0,A,B,\omega_{\rm pub})=1/2$.*
   - *If $d^2\equiv B\pmod N$, then $\Pr(\gcd(d-h_B,N)\in\{p,q\}\mid R,Y_0,A,B,\omega_{\rm pub})=1/2$.*
   - *If $d^2\equiv\Delta\pmod N$, then $\Pr(\gcd(d-h_\Delta,N)\in\{p,q\}\mid R,Y_0,A,B,\omega_{\rm pub})=1/2$.*
   - *If $d^2R\equiv B\pmod N$, then $\Pr(\gcd(dh_1-h_B,N)\in\{p,q\}\mid R,Y_0,A,B,\omega_{\rm pub})=1/2$.*

*Proof.* (1) follows immediately from exact uniformity of $(h_1,t_1,t_2)$
on $\{0,\ldots,N-1\}^3\cong\mathbb F_p^3\times\mathbb F_q^3$, the fact
that $g_0=g_1=g_2=1\iff((h_1,t_1,t_2)\bmod p,\,(h_1,t_1,t_2)\bmod q)\in\mathcal V_p\times\mathcal V_q$,
and independence of $\omega_{\rm pub}$.

For (2), let $h_*\in\{h_1,h_B,h_\Delta,h_Bh_1^{-1}\}$ satisfy
$d^2\equiv h_*^2\pmod N$. Since $h_*\in(\mathbb Z/N\mathbb Z)^\times$, we
have $d\equiv\varepsilon_p h_*\pmod p$ and $d\equiv\varepsilon_q h_*\pmod q$
with $\varepsilon_p,\varepsilon_q\in\{+1,-1\}$. By Proposition 3.1(3), as
the local preimage ranges over the $32$ elements of $\Phi_\ell^{-1}(R,Y_0,A,B)$,
$\varepsilon_\ell=+1$ on exactly $16$ preimages and $\varepsilon_\ell=-1$
on exactly $16$ preimages (where $\varepsilon_\ell=-1$ implies
$d-h_*\equiv -2h_*\not\equiv0\pmod\ell$ since $2h_*\in\mathbb F_\ell^\times$).
Across the $32\times32=1024$ product preimages:
- $16\times16=256$ satisfy $(\varepsilon_p,\varepsilon_q)=(+1,-1)$, giving
  $\gcd(d-h_*,N)=p$;
- $16\times16=256$ satisfy $(\varepsilon_p,\varepsilon_q)=(-1,+1)$, giving
  $\gcd(d-h_*,N)=q$;
- $256$ give $\gcd(d-h_*,N)=N$ and $256$ give $\gcd(d-h_*,N)=1$.

Hence $\gcd(d-h_*,N)\in\{p,q\}$ on exactly $512/1024=1/2$ of the fiber.
In the fourth case $h_*=h_Bh_1^{-1}$, since $\gcd(h_1,N)=1$,
$\gcd(dh_1-h_B,N)=\gcd(h_1(d-h_Bh_1^{-1}),N)=\gcd(d-h_Bh_1^{-1},N)$,
yielding the same exact probability $1/2$. $\blacksquare$

---

## 4. Explicit pre-halving, order-$8$ torsion, and Hasse surjectivity

### Proposition 4.1 (Explicit membership in $2E$ and universal divisibility $8\mid\#E(\mathbb F_\ell)$)

*Let $\ell\ge13$ be prime and $(h_1,t_1,t_2)\in\mathcal V_\ell$ with
public image $(R,Y_0,A,B)=\Phi_\ell(h_1,t_1,t_2)$. Put $w_1=h_1$,
$w_2=h_1u_1$, $w_3=h_1u_2$, $e_1=0$, $e_2=Rs^2$, and $e_3=Rr^2$.*

1. *Define
   $$u_0=R+w_1w_2+w_1w_3+w_2w_3,\qquad
     v_0=(w_1+w_2)(w_1+w_3)(w_2+w_3).$$
   Then $v_0\ne0$, $Q_0=(u_0,v_0)\in E(\mathbb F_\ell)$, and
   $[2]Q_0=P=(R,Y_0)$. Thus $P\in 2E(\mathbb F_\ell)\setminus E(\mathbb F_\ell)[2]$.*
2. *$E(\mathbb F_\ell)$ contains an explicit subgroup isomorphic to
   $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$, so
   $8\mid\#E(\mathbb F_\ell)$.*
3. *Writing $\mathrm{ord}_\ell(P)=2^{e_\ell}o_\ell$ with $o_\ell$ odd,
   we have $0\le e_\ell\le\lfloor\log_2(\ell+1+2\sqrt\ell)\rfloor-2$ and
   $$o_\ell\;\le\;\frac{\#E(\mathbb F_\ell)}{8}
           \;\le\;\frac{\ell+1+2\sqrt\ell}{8}\;<\;\frac{\ell}{4}.$$*

*Proof.*
**(1) Explicit pre-halving.** By Lemma 2.1(1), $w_1^2=R=R-e_1$,
$w_2^2=h_1^2(1-s^2)=R-e_2$, $w_3^2=h_1^2(1-r^2)=R-e_3$, and
$w_1w_2w_3=h_1^3u_1u_2=Y_0$. Substituting $e_2=w_1^2-w_2^2$ and
$e_3=w_1^2-w_3^2$ gives the polynomial factorizations
$$\begin{aligned}
u_0-e_1 &= w_1^2+w_1w_2+w_1w_3+w_2w_3 = (w_1+w_2)(w_1+w_3),\\
u_0-e_2 &= w_2^2+w_1w_2+w_1w_3+w_2w_3 = (w_1+w_2)(w_2+w_3),\\
u_0-e_3 &= w_3^2+w_1w_2+w_1w_3+w_2w_3 = (w_1+w_3)(w_2+w_3).
\end{aligned}$$
Multiplying the three equations gives
$u_0^3+Au_0^2+Bu_0=(u_0-e_1)(u_0-e_2)(u_0-e_3)=(w_1+w_2)^2(w_1+w_3)^2(w_2+w_3)^2=v_0^2$,
so $Q_0\in E(\mathbb F_\ell)$. If $v_0=0$, then $w_i+w_j=0$ for some
$1\le i<j\le3$, whence $R-e_i=w_i^2=w_j^2=R-e_j$, forcing $e_i=e_j$ and
contradicting $B\Delta=e_2^2e_3^2(e_2-e_3)^2/B\ne0$.

To compute $[2]Q_0$ using the tangent slope
$\lambda=(3u_0^2+2Au_0+B)/(2v_0)$, expand $u_0^2-B$ in $\mathbb Z[w_1,w_2,w_3]$:
$$\begin{aligned}
u_0^2-B
&=(w_1^2+w_1w_2+w_1w_3+w_2w_3)^2-(w_1^2-w_2^2)(w_1^2-w_3^2)\\
&=2w_1(w_1+w_2)(w_1+w_3)(w_2+w_3)=2w_1v_0.
\end{aligned}$$
By the doubling-square identity
([`odd_certificate_doubling_square`](odd-annihilator-certificate-formalization.md)),
$$x([2]Q_0)=\lambda^2-A-2u_0=\left(\frac{u_0^2-B}{2v_0}\right)^2=w_1^2=R.$$
Similarly, direct expansion in $\mathbb Z[w_1,w_2,w_3]$ gives
$$(3u_0^2+2Au_0+B)(u_0-w_1^2)-2v_0^2=2v_0(w_1w_2w_3)=2v_0Y_0.$$
Dividing by $2v_0\ne0$ gives
$y([2]Q_0)=\lambda(u_0-R)-v_0=Y_0$, proving $[2]Q_0=(R,Y_0)=P$. Since
$Y_0\ne0$, $P\notin E(\mathbb F_\ell)[2]$.

**(2) Explicit $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$ subgroup.**
First note a general $2$-torsion halving identity: for distinct
$e_1,e_2,e_3\in\mathbb F_\ell$ and any index $i\in\{1,2,3\}$ with
remaining indices $\{j,k\}$, if $e_i-e_j=z_j^2$ and $e_i-e_k=z_k^2$ for
$z_j,z_k\in\mathbb F_\ell^\times$, define
$$u_*=e_i+z_jz_k,\qquad v_*=z_jz_k(z_j+z_k).$$
Then $v_*\ne0$ (since $z_j+z_k=0\implies z_j^2=z_k^2\implies e_j=e_k$),
and translating $X=x-e_i$ reduces to $w_1=0,w_2=z_j,w_3=z_k$ in (1):
$$(u_*-e_i)(u_*-e_j)(u_*-e_k)=(z_jz_k)(z_jz_k+z_j^2)(z_jz_k+z_k^2)=v_*^2,$$
while $U_*=u_*-e_i=z_jz_k$ satisfies $U_*^2-(e_j-e_i)(e_k-e_i)=z_j^2z_k^2-z_j^2z_k^2=0$,
so $X([2](U_*,v_*))=0$ and $y([2](u_*,v_*))=0\cdot z_jz_k=0$. Hence
$Q_*=(u_*,v_*)\in E(\mathbb F_\ell)$ satisfies $[2]Q_*=(e_i,0)$, giving
$\mathrm{ord}_\ell(Q_*)=4$.

Now apply this to $(e_1,e_2,e_3)=(0,Rs^2,Rr^2)$:
- **Case $\ell\equiv1\pmod4$:** Choose $\iota\in\mathbb F_\ell^\times$
  with $\iota^2=-1$. Then $e_1-e_2=-h_1^2s^2=(\iota h_1s)^2$ and
  $e_1-e_3=-h_1^2r^2=(\iota h_1r)^2$ are both nonzero squares, giving
  $Q_*\in E(\mathbb F_\ell)$ with $[2]Q_*=(0,0)$.
- **Case $\ell\equiv3\pmod4$:** Here $-1\notin(\mathbb F_\ell^\times)^2$,
  so of the two opposite nonzero elements $e_2-e_3=R(s^2-r^2)$ and
  $e_3-e_2=-R(s^2-r^2)$, **exactly one** lies in $(\mathbb F_\ell^\times)^2$.
  Since $e_2-e_1=(h_1s)^2$ and $e_3-e_1=(h_1r)^2$ are already nonzero
  squares, either $e_2-e_1,e_2-e_3\in(\mathbb F_\ell^\times)^2$ (giving
  $Q_*$ with $[2]Q_*=(e_2,0)$) or $e_3-e_1,e_3-e_2\in(\mathbb F_\ell^\times)^2$
  (giving $Q_*$ with $[2]Q_*=(e_3,0)$).

In both cases we obtain $Q_*\in E(\mathbb F_\ell)$ of order $4$ with
$[2]Q_*=(e_i,0)$. Choose $T'=(e_j,0)$ with $j\ne i$. The only element of
order $2$ in $\langle Q_*\rangle$ is $[2]Q_*=(e_i,0)\ne T'$, so
$\langle Q_*\rangle\cap\{O,T'\}=\{O\}$. In the abelian group
$E(\mathbb F_\ell)$, the subgroup $\langle T',Q_*\rangle$ is therefore
isomorphic to $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$ of order
$8$, and Lagrange's theorem gives $8\mid\#E(\mathbb F_\ell)$.

**(3) Cofactor and $2$-adic bounds.** Write $\#E(\mathbb F_\ell)=2^am_0$
with $a\ge3$ and $m_0$ odd. Since $\mathrm{ord}_\ell(P)\mid\#E(\mathbb F_\ell)$,
its odd part $o_\ell$ divides $m_0=\#E(\mathbb F_\ell)/2^a\le\#E(\mathbb F_\ell)/8$.
By Hasse's bound, $\#E(\mathbb F_\ell)\le\ell+1+2\sqrt\ell$. For
$\ell\ge13$, $(\sqrt\ell-1)^2>\sqrt{13}-1>2$, so
$\ell-1-2\sqrt\ell=(\sqrt\ell-1)^2-2>0$, i.e. $\ell+1+2\sqrt\ell<2\ell$,
whence $o_\ell\le(\ell+1+2\sqrt\ell)/8<\ell/4$. Finally, since
$P\in 2E(\mathbb F_\ell)$ and $\ker([2])=E(\mathbb F_\ell)[2]$ has order
$4$, $\#(2E(\mathbb F_\ell))=\#E(\mathbb F_\ell)/4$, so
$2^{e_\ell}\le\#E(\mathbb F_\ell)/4\le(\ell+1+2\sqrt\ell)/4$, proving
$e_\ell\le\lfloor\log_2(\ell+1+2\sqrt\ell)\rfloor-2$. $\blacksquare$

### Proposition 4.2 (Surjectivity onto order-$8$-structured curves and all Hasse multiples of $8$)

*Let $\ell\ge19$ be prime.*
1. *Every elliptic curve $\mathcal E/\mathbb F_\ell$ possessing a subgroup
   isomorphic to $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$ and
   every point $\mathcal P\in 2\mathcal E(\mathbb F_\ell)\setminus\mathcal E(\mathbb F_\ell)[2]$
   is $\mathbb F_\ell$-isomorphic to $(E,P)$ for some accepted triple
   $(h_1,t_1,t_2)\in\mathcal V_\ell$.*
2. *For every prime $\ell\ge23$ and **every** integer $M\equiv0\pmod8$
   satisfying $|M-(\ell+1)|\le2\sqrt\ell$, there exists
   $(h_1,t_1,t_2)\in\mathcal V_\ell$ whose constructed curve $E$ has
   $\#E(\mathbb F_\ell)=M$.*

*Proof.*
**(1) Geometric surjectivity via $2$-torsion tournaments.** Since
$\mathcal E(\mathbb F_\ell)$ contains $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z$
and $\gcd(6,\ell)=1$, $\mathcal E(\mathbb F_\ell)[2]\cong(\mathbb Z/2\mathbb Z)^2$,
so $\mathcal E$ admits a short/cubic Weierstrass model
$y^2=(x-\alpha_1)(x-\alpha_2)(x-\alpha_3)$ with distinct
$\alpha_1,\alpha_2,\alpha_3\in\mathbb F_\ell$, and at least one
$2$-torsion point—say $(\alpha_1,0)$—lies in $2\mathcal E(\mathbb F_\ell)$.
For any $Q=(u,v)\in\mathcal E(\mathbb F_\ell)$ with $[2]Q=(\alpha_1,0)$,
translating $x$ by $\alpha_1,\alpha_2,\alpha_3$ in
`odd_certificate_doubling_square` gives
$$\alpha_1-\alpha_2=\left(\frac{(u-\alpha_2)^2-(\alpha_1-\alpha_2)(\alpha_3-\alpha_2)}{2v}\right)^2,\quad
  \alpha_1-\alpha_3=\left(\frac{(u-\alpha_3)^2-(\alpha_1-\alpha_3)(\alpha_2-\alpha_3)}{2v}\right)^2,$$
so $\alpha_1-\alpha_2,\alpha_1-\alpha_3\in(\mathbb F_\ell^\times)^2$.
- If $\ell\equiv1\pmod4$, $-1\in(\mathbb F_\ell^\times)^2$, so setting
  $\alpha_0=\alpha_1$ gives $\alpha_2-\alpha_0,\alpha_3-\alpha_0\in(\mathbb F_\ell^\times)^2$.
- If $\ell\equiv3\pmod4$, $-1\notin(\mathbb F_\ell^\times)^2$, so for
  each $i\ne j$ exactly one of $\alpha_j-\alpha_i$ and $\alpha_i-\alpha_j$
  is a square in $\mathbb F_\ell^\times$. Orient the $3$-vertex complete
  graph on $\{\alpha_1,\alpha_2,\alpha_3\}$ by
  $\alpha_i\to\alpha_j\iff\alpha_j-\alpha_i\in(\mathbb F_\ell^\times)^2$.
  Because $\alpha_2\to\alpha_1$ and $\alpha_3\to\alpha_1$, vertex
  $\alpha_1$ has in-degree $2$, so this $3$-vertex tournament cannot be a
  directed $3$-cycle; it is transitive and therefore has a unique source
  vertex $\alpha_0\in\{\alpha_2,\alpha_3\}$ of out-degree $2$, meaning
  both remaining differences $\alpha'-\alpha_0,\alpha''-\alpha_0\in(\mathbb F_\ell^\times)^2$.

Translating $X=x-\alpha_0$ puts $\mathcal E$ into the isomorphic model
$y^2=X(X-\mu_1^2)(X-\mu_2^2)$ with $\mu_1,\mu_2\in\mathbb F_\ell^\times$
and $\mu_1^2\ne\mu_2^2$. Let $\mathcal P=(x_0,y_0)\in 2\mathcal E(\mathbb F_\ell)\setminus\mathcal E(\mathbb F_\ell)[2]$
on this model, so $y_0\ne0$ and $\mathcal P=[2]Q_0$ for some
$Q_0\in\mathcal E(\mathbb F_\ell)$. Again by `odd_certificate_doubling_square`
applied at the three roots $0,\mu_1^2,\mu_2^2$, we have $x_0=h_1^2$,
$x_0-\mu_1^2=w_2^2$, and $x_0-\mu_2^2=w_3^2$ for some
$h_1,w_2,w_3\in\mathbb F_\ell^\times$ (nonvanishing because $y_0^2=x_0(x_0-\mu_1^2)(x_0-\mu_2^2)\ne0$).
Since $(h_1w_2w_3)^2=y_0^2$, replacing $h_1$ by $-h_1$ if necessary
achieves $h_1w_2w_3=y_0$; and replacing $\mu_i$ by $-\mu_i$ affects
neither $\mu_i^2$ nor $y_0$. Now $(w_{i+1}/h_1)^2+(\mu_i/h_1)^2=1$ with
$\mu_i/h_1\ne0$, so $(w_{i+1}/h_1)^2\ne1$, i.e. $1+w_{i+1}/h_1\ne0$ and
$1-w_{i+1}/h_1\ne0$. Define
$$t_i=\frac{\mu_i/h_1}{1+w_{i+1}/h_1}\in\mathbb F_\ell^\times\qquad(i=1,2).$$
Using $(\mu_i/h_1)^2=1-(w_{i+1}/h_1)^2=(1-w_{i+1}/h_1)(1+w_{i+1}/h_1)$, we compute
$$1+t_i^2=1+\frac{1-w_{i+1}/h_1}{1+w_{i+1}/h_1}=\frac{2}{1+w_{i+1}/h_1}\ne0,$$
$$\frac{2t_i}{1+t_i^2}=\frac{\mu_i}{h_1},\qquad
  \frac{1-t_i^2}{1+t_i^2}=\frac{w_{i+1}}{h_1}.$$
Hence $R=h_1^2=x_0$, $Rs^2=\mu_1^2$, $Rr^2=\mu_2^2$, and
$Y_0=h_1^3(w_2/h_1)(w_3/h_1)=h_1w_2w_3=y_0$, with
$Y_0B\Delta\ne0$, so $(h_1,t_1,t_2)\in\mathcal V_\ell$ realizes $(\mathcal E,\mathcal P)$.

**(2) Realizing every multiple of $8$ in the Hasse interval.** Let
$\ell\ge23$ and $M=8k$ with $|t|\le2\sqrt\ell$, where $t=\ell+1-M$.
First observe that for $\ell\ge23$, $\ell+1-2\sqrt\ell\ge24-2\sqrt{23}>14$,
so every multiple of $8$ in the Hasse interval satisfies $M\ge16$; in
fact for $\ell=23$, $24-2\sqrt{23}>14.4$, and $16$ satisfies
$(16-24)^2=64<92=4\cdot23$, while for $\ell\ge29$,
$\ell+1-2\sqrt\ell\ge30-2\sqrt{29}>19$, so $M\ge24$. We construct an
elliptic curve $\mathcal E/\mathbb F_\ell$ with $\#\mathcal E(\mathbb F_\ell)=M$
and $2\mathcal E(\mathbb F_\ell)\setminus\mathcal E(\mathbb F_\ell)[2]\ne\emptyset$:

- **Ordinary case ($t\ne0$, so $\ell\nmid t$):** Let $\pi$ be a root of
  $X^2-tX+\ell=0$ in an imaginary quadratic field $K=\mathbb Q(\pi)$.
  The order $\mathbb Z[\pi]$ has discriminant $t^2-4\ell<0$ (note $|t|=2\sqrt\ell$ cannot occur for prime
  $\ell$). Consider $\alpha=(\pi-1)/2\in K$. Its trace and norm are
  $$\mathrm{Tr}_{K/\mathbb Q}(\alpha)=\frac{t-2}{2}=\frac{\ell-1}{2}-4k\in\mathbb Z,
    \qquad
    \mathrm{N}_{K/\mathbb Q}(\alpha)=\frac{(\pi-1)(\bar\pi-1)}{4}=\frac{\ell+1-t}{4}=2k\in\mathbb Z.$$
  Thus $\alpha$ is an algebraic integer, so $\mathcal O'=\mathbb Z[\alpha]$
  is an order in $K$ containing $\mathbb Z[\pi]$ with index $2$ (hence
  conductor prime to $\ell$). By Waterhouse's theorem
  ([Waterhouse, *Abelian varieties over finite fields*, Ann. Sci. ÉNS 2 (1969), Thm. 4.2](http://www.numdam.org/item/ASENS_1969_4_2_4_521_0/);
  see also [Schoof, *Nonsingular plane cubic curves over finite fields*, J. Combin. Theory Ser. A 46 (1987), Thm. 4.2–4.3](https://doi.org/10.1016/0097-3165(87)90003-3)),
  there exists an ordinary elliptic curve $\mathcal E/\mathbb F_\ell$
  with Frobenius trace $t$ (so $\#\mathcal E(\mathbb F_\ell)=\ell+1-t=8k$)
  and $\mathrm{End}_{\mathbb F_\ell}(\mathcal E)\cong\mathcal O'=\mathbb Z[(\pi-1)/2]$.
  Because $(\pi-1)/2\in\mathrm{End}_{\mathbb F_\ell}(\mathcal E)$,
  $\pi-1=2\psi$ vanishes identically on $\mathcal E(\overline{\mathbb F}_\ell)[2]$,
  so $\mathcal E(\mathbb F_\ell)[2]\cong(\mathbb Z/2\mathbb Z)^2$. If
  $M\ge24$, then $\#(2\mathcal E(\mathbb F_\ell))=M/4\ge6>4=\#\mathcal E(\mathbb F_\ell)[2]$,
  forcing $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z\subseteq\mathcal E(\mathbb F_\ell)$
  and $2\mathcal E(\mathbb F_\ell)\setminus\mathcal E(\mathbb F_\ell)[2]\ne\emptyset$.
  In the lone remaining case $\ell=23,M=16$ ($t=8$), $(\pi-1)/4$ is
  *not* integral because $\mathrm{N}((\pi-1)/4)=16/16=1$ whereas
  $\mathrm{Tr}((\pi-1)/4)=(8-2)/4=3/2\notin\mathbb Z$; hence $\pi\not\equiv1\pmod4$
  in $\mathcal O'$, so $\mathcal E(\mathbb F_{23})\not\cong(\mathbb Z/4\mathbb Z)^2$,
  forcing $\mathcal E(\mathbb F_{23})\cong\mathbb Z/2\mathbb Z\times\mathbb Z/8\mathbb Z$,
  for which again $2\mathcal E(\mathbb F_{23})\cong\mathbb Z/4\mathbb Z$
  contains elements outside $\mathcal E(\mathbb F_{23})[2]$!
- **Supersingular case ($t=0$, so $M=\ell+1\equiv0\pmod8$, i.e. $\ell\equiv7\pmod8$):**
  Take $\mathcal E_0:y^2=x^3-x=x(x-1)(x+1)$ over $\mathbb F_\ell$. Since
  $\ell\equiv7\pmod8$, $-1\notin(\mathbb F_\ell^\times)^2$, so for each
  pair $\{x,-x\}\subseteq\mathbb F_\ell\setminus\{0,1,-1\}$,
  $(-x)^3-(-x)=-(x^3-x)$, making exactly one member of $\{x,-x\}$ yield
  two affine points on $\mathcal E_0(\mathbb F_\ell)$. Adding the $4$
  two-torsion points $\{O,(0,0),(1,0),(-1,0)\}$ gives
  $\#\mathcal E_0(\mathbb F_\ell)=(\ell-3)+4=\ell+1=M\ge24$ (as $\ell\ge23$).
  Again $\#\mathcal E_0(\mathbb F_\ell)[2]=4$ and $M/4\ge6>4$, so
  $\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z\subseteq\mathcal E_0(\mathbb F_\ell)$
  and $2\mathcal E_0(\mathbb F_\ell)\setminus\mathcal E_0(\mathbb F_\ell)[2]\ne\emptyset$.

Applying (1) completes the proof. $\blacksquare$

---

## 5. Composite-modulus group law and the complete $2$-Sylow ladder

### Lemma 5.1 (State invariant of gcd-checked affine addition)

*Let $N=pq$ with distinct odd primes, and let $E:y^2=x^3+Ax^2+Bx$ have
$\gcd(B(A^2-4B),N)=1$. Represent a composite-modulus state either as the
formal symbol $O$ or as an affine pair $(x,y)\in(\mathbb Z/N\mathbb Z)^2$
satisfying $y^2\equiv x^3+Ax^2+Bx\pmod N$ (which lifts $(O,O)$ or
$((x\bmod p,y\bmod p),(x\bmod q,y\bmod q))\in E(\mathbb F_p)\times E(\mathbb F_q)$).
Given two such states $P_1,P_2$, the gcd-checked addition procedure
([Section 382, §3](odd-annihilator-square-certificate.md#3-exact-scalar-multiplication-without-a-hidden-inverse))
uses $O(n^2)$ bit work and either:*
1. *returns a verified proper factor $g\in\{p,q\}$ of $N$, or*
2. *returns a valid state $P_3$ whose modulo-$p$ and modulo-$q$
   projections equal $P_{1,p}+P_{2,p}\in E(\mathbb F_p)$ and
   $P_{1,q}+P_{2,q}\in E(\mathbb F_q)$ simultaneously.*

*In particular, if $P_{1,p}+P_{2,p}=O$ in $E(\mathbb F_p)$ while
$P_{1,q}+P_{2,q}\ne O$ in $E(\mathbb F_q)$ (or vice versa), outcome (2)
is impossible, so the procedure **must** return a proper factor of $N$.*

*Proof.* If either input is $O$, returning the other preserves the
invariant immediately. Suppose $P_1=(x_1,y_1)$ and $P_2=(x_2,y_2)$ are
both affine at both primes. Test $g_1=\gcd((x_2-x_1)\bmod N,\,N)$:
- If $1<g_1<N$, outcome (1) holds.
- If $g_1=1$, then $x_2\not\equiv x_1$ modulo both $p$ and $q$, so the
  distinct-abscissa chord formula with $\lambda\equiv(y_2-y_1)(x_2-x_1)^{-1}\pmod N$
  computes $P_{1,\ell}+P_{2,\ell}$ (which is affine) at both primes.
- If $g_1=N$, then $x_1\equiv x_2\pmod N$, so $y_1^2\equiv y_2^2\pmod N$,
  i.e. $(y_2-y_1)(y_2+y_1)\equiv0\pmod\ell$ at each $\ell\in\{p,q\}$.
  Test $g_2=\gcd((y_1+y_2)\bmod N,\,N)$:
  - If $1<g_2<N$, outcome (1) holds.
  - If $g_2=N$, then $y_2\equiv -y_1$ at both primes, so $P_{2,\ell}=-P_{1,\ell}$
    and $P_{1,\ell}+P_{2,\ell}=O$ at both primes; returning $O$ preserves
    the invariant.
  - If $g_2=1$, then $y_1+y_2\not\equiv0\pmod\ell$ at both primes, forcing
    $y_2\equiv y_1\not\equiv0\pmod\ell$ at both primes (hence $P_{1,\ell}=P_{2,\ell}\notin E(\mathbb F_\ell)[2]$).
    Since $\gcd(2,N)=1$, $2y_1\in(\mathbb Z/N\mathbb Z)^\times$, and the
    tangent formula $\lambda\equiv(3x_1^2+2Ax_1+B)(2y_1)^{-1}\pmod N$
    computes $[2]P_{1,\ell}$ (which is affine) at both primes.

Every no-factor return is either $(O,O)$ or affine at both primes, making
a mixed $(O,\text{affine})$ output impossible without an intervening
proper gcd. $\blacksquare$

### Complete $2$-Sylow ladder trial

Let $\mathcal G(N,R,Y_0,A,B;\omega_{\rm pub})$ be any public procedure
returning either a proper factor of $N$, `failure`, or an **odd** positive
integer $m$. After acquiring an accepted curve $(R,Y_0,A,B)$ and point
$P=(R,Y_0)$ via §2:

1. Run $\mathcal G$. Return any proper factor; on `failure`, reject.
2. Compute $C_0=[m]P$ by binary double-and-add using Lemma 5.1, returning
   any proper factor encountered.
3. **Branch $e=0$ ($C_0=O$):** Compute $Q=[(m+1)/2]P=(u,v)$ via Lemma 5.1
   (returning any proper factor). Compute $d_1\equiv(u^2-B)(2v)^{-1}\pmod N$
   (testing $\gcd(2v,N)$ first), and return $\gcd(d_1-h_1,N)$ if proper.
4. **Doubling ladder ($1\le e\le n$):** If $C_0\ne O$, iterate $e=1,\ldots,n$:
   compute $C_e=[2]C_{e-1}$ via Lemma 5.1 (returning any proper factor),
   and stop at the **first** $e$ with $C_e=O$. If no such $e\le n$ exists,
   reject. Otherwise let $C_{e-1}=(x_*,y_*)$ and test $g_x=\gcd(x_*,N)$:
   - If $1<g_x<N$, return $g_x$.
   - **Subbranch $g_x=1$:** Compute $d_\Delta\equiv 2x_*+A\pmod N$ and
     return $\gcd(d_\Delta-h_\Delta,N)$ if proper.
   - **Subbranch $g_x=N$ and $e\ge2$:** Let $C_{e-2}=(u,v)$ and return
     $\gcd(u-h_B,N)$ if proper.
   - **Subbranch $g_x=N$ and $e=1$:** Compute $P'=P+(0,0)=(BR^{-1},-BY_0R^{-2})$
     and $Q'=[(m+1)/2]P'=(u',v')$ via Lemma 5.1 (returning any proper
     factor). Compute $d'\equiv((u')^2-B)(2v')^{-1}\pmod N$ (testing
     $\gcd(2v',N)$ first), and return $\gcd(d'h_1-h_B,N)$ if proper.

### Theorem 5.2 (Full $2$-Sylow one-prime capture)

*Let $N=pq$ with distinct primes $p,q\ge13$. On a single raw execution of
the trial (starting from the uniform draw of $(h_1,t_1,t_2)\in\{0,\ldots,N-1\}^3$
and independent public coins $\omega_{\rm pub}$), define $S_\ell$
($\ell\in\{p,q\}$) to be the event that the unit gate of §2 passes,
$\mathcal G$ outputs an odd integer $m\ge1$ without failing or factoring
earlier, and $[2^{e_\ell}m]P=O$ in $E(\mathbb F_\ell)$ for some integer
$0\le e_\ell\le n$. Put $\Pi_N=\Pr(S_p\cup S_q)$. Then the probability
$s_N$ that the trial outputs a verified proper factor of $N$ satisfies*
$$s_N\;\ge\;\Pr(S_p\mathbin\triangle S_q)+\tfrac12\Pr(S_p\cap S_q)
     \;\ge\;\tfrac12\Pi_N,$$
*with no independence assumption on $(S_p,S_q)$.*

*Proof.* Partition $S_p\cup S_q$ according to the least nonnegative
integers $e_p,e_q\in\{0,\ldots,n\}\cup\{\infty\}$ satisfying
$[2^{e_\ell}m]P=O$ in $E(\mathbb F_\ell)$ (setting $e_\ell=\infty$ when
$S_\ell$ fails).

- **Case 1: $e_p\ne e_q$** (which contains all of $S_p\mathbin\triangle S_q$
  plus $(S_p\cap S_q)\cap\{e_p\ne e_q\}$). Let $k=\min(e_p,e_q)\in\{0,\ldots,n\}$.
  In the local elliptic groups, $[2^km]P$ is $O$ at one prime and
  non-identity (hence affine) at the other. By repeated application of
  Lemma 5.1, the binary computation of $C_0=[m]P$ together with the
  doublings $C_1,\ldots,C_k$ cannot reach step $k$ on its no-factor
  branch, so it returns a proper factor of $N$ with probability $1$.

- **Case 2: $e_p=e_q=0$.** On the sub-event where Lemma 5.1 returns a
  proper factor during $[m]P$ or $[(m+1)/2]P$, the trial succeeds. On the
  complementary sub-event—which depends **only** on the public tuple
  $(R,Y_0,A,B)$ and $\omega_{\rm pub}$—we have $[m]P=O$ at both primes,
  so $Q=[(m+1)/2]P=(u,v)$ satisfies $[2]Q=[m+1]P=P=(R,Y_0)$ at both
  primes. Because $Y_0\in(\mathbb Z/N\mathbb Z)^\times$, $P\notin E(\mathbb F_\ell)[2]$,
  so $Q\notin E(\mathbb F_\ell)[2]$ and $v\in(\mathbb Z/N\mathbb Z)^\times$;
  thus $\gcd(2v,N)=1$ is guaranteed to hold, and by
  `odd_certificate_doubling_square`,
  $$d_1^2\equiv\left(\frac{u^2-B}{2v}\right)^2\equiv x([2]Q)=R\equiv h_1^2\pmod N.$$
  Since $d_1$ is a deterministic function of $(N,R,Y_0,A,B,\omega_{\rm pub})$,
  Corollary 3.2(2) gives conditional success probability $1/2$.

- **Case 3: $e_p=e_q=e\ge1$.** Condition on $(R,Y_0,A,B,\omega_{\rm pub})$.
  If a proper factor is found before inspecting $C_{e-1}$, the trial
  succeeds across the entire $1024$-element fiber. Otherwise $C_{e-1}=(x_*,y_*)$
  is affine at both primes while $C_e=[2]C_{e-1}=O$ at both primes. In
  Lemma 5.1 applied to $C_{e-1}+C_{e-1}$, the only branch returning $O$
  has $\gcd(2y_*,N)=N$, so $y_*\equiv0\pmod N$ (as $\gcd(2,N)=1$). Since
  $y_*^2\equiv x_*^3+Ax_*^2+Bx_*\pmod N$, we have
  $$x_*(x_*^2+Ax_*+B)\equiv0\pmod N.$$
  Inspect $g_x=\gcd(x_*,N)$:
  - **Subcase 3a ($1<g_x<N$):** Returns proper factor $g_x$ with
    probability $1$.
  - **Subcase 3b ($g_x=1$):** Multiplying by $x_*^{-1}\bmod N$ gives
    $x_*^2+Ax_*+B\equiv0\pmod N$, whence
    $$d_\Delta^2=(2x_*+A)^2=4(x_*^2+Ax_*+B)+(A^2-4B)\equiv\Delta\equiv h_\Delta^2\pmod N.$$
    By Corollary 3.2(2), $\gcd(d_\Delta-h_\Delta,N)\in\{p,q\}$ with
    exact conditional probability $1/2$.
  - **Subcase 3c ($g_x=N$ and $e\ge2$):** Here $C_{e-1}=(0,0)$ at both
    primes, and $C_{e-2}=(u,v)$ doubled to $(0,0)$ via the tangent branch
    of Lemma 5.1, which certified $\gcd(2v,N)=1$. Hence
    $$0\equiv x([2]C_{e-2})\equiv\left(\frac{u^2-B}{2v}\right)^2\pmod N
      \implies (u^2-B)^2\equiv0\pmod N.$$
    Because $N=pq$ is squarefree ($p\ne q$), $p\mid(u^2-B)^2\implies p\mid(u^2-B)$
    and $q\mid(u^2-B)^2\implies q\mid(u^2-B)$, so $u^2\equiv B\equiv h_B^2\pmod N$.
    By Corollary 3.2(2), $\gcd(u-h_B,N)\in\{p,q\}$ with exact conditional
    probability $1/2$.
  - **Subcase 3d ($g_x=N$ and $e=1$):** Here $C_0=[m]P=(0,0)$ at both
    primes. Adding $P=(R,Y_0)$ and $(0,0)$ has chord abscissa difference
    $0-R=-R\in(\mathbb Z/N\mathbb Z)^\times$, so $\lambda\equiv Y_0R^{-1}\pmod N$
    gives $P'=P+(0,0)=(BR^{-1},\,-BY_0R^{-2})$ by
    `odd_order_torsion_translation`. Since $m$ is odd and $2(0,0)=O$,
    $[m](0,0)=(0,0)$, so
    $$[m]P'=[m]P+[m](0,0)=(0,0)+(0,0)=O$$
    at both primes. Moreover, $P'\notin E(\mathbb F_\ell)[2]$ at both
    primes (otherwise $P=P'+(0,0)\in E(\mathbb F_\ell)[2]$, contradicting
    $Y_0\not\equiv0\pmod\ell$). On the no-earlier-factor sub-event,
    $Q'=[(m+1)/2]P'=(u',v')$ satisfies $[2]Q'=P'$, forcing
    $v'\in(\mathbb Z/N\mathbb Z)^\times$, $\gcd(2v',N)=1$, and
    $$(d')^2\equiv\left(\frac{(u')^2-B}{2v'}\right)^2
            \equiv x([2]Q')=BR^{-1}\pmod N,$$
    i.e. $(d')^2R\equiv B\pmod N$. By Corollary 3.2(2),
    $\gcd(d'h_1-h_B,N)\in\{p,q\}$ with exact conditional probability $1/2$.

Averaging over $(R,Y_0,A,B,\omega_{\rm pub})$ across the disjoint pieces
of $S_p\cup S_q$ yields
$$\begin{aligned}
s_N &\ge \Pr(S_p\mathbin\triangle S_q)
         +1\cdot\Pr(S_p\cap S_q,\ e_p\ne e_q)
         +\tfrac12\Pr(S_p\cap S_q,\ e_p=e_q)\\
    &\ge \Pr(S_p\mathbin\triangle S_q)+\tfrac12\Pr(S_p\cap S_q)\\
    &= \tfrac12\Pr(S_p\cup S_q)+\tfrac12\Pr(S_p\mathbin\triangle S_q)
     \ge \tfrac12\Pi_N.\quad\blacksquare
\end{aligned}$$

---

## 6. Complete bit-complexity accounting and the $L$-smooth schedule

Let $\mu_N$ denote the unconditional expected bit work of one raw trial
(including rejected gate draws, generator $\mathcal G$, scalar
multiplications, the $2$-Sylow ladder, and final gcd checks).

### Proposition 6.1 (Stopping-time bound for independent restarts)

*If $\Pi_N>0$ and $\mu_N<\infty$, repeating independent raw trials until a
verified proper factor of $N$ is returned terminates almost surely with
total expected bit work*
$$\mathbb ET_N\;\le\;P_{\rm pre}(n)+\frac{2\mu_N}{\Pi_N},$$
*where $P_{\rm pre}(n)=O(n^2)$ is the deterministic preprocessing of §1,
even if the runtime of a single trial correlates arbitrarily with whether
that trial succeeds.*

*Proof.* Let $(W_t,I_t)_{t\ge1}$ be the i.i.d. sequence of complete bit
works $W_t\ge0$ ($\mathbb EW_t=\mu_N$) and success indicators
$I_t\in\{0,1\}$ ($\mathbb EI_t=s_N\ge\Pi_N/2>0$) of the independent raw
trials, and let $\tau=\inf\{t\ge1:I_t=1\}$. Then $\Pr(\tau>k)=(1-s_N)^k\to0$,
so $\tau<\infty$ almost surely and $\mathbb E\tau=1/s_N$. Crucially, the
event $\{\tau\ge t\}=\{I_1=\cdots=I_{t-1}=0\}$ depends **only** on trials
$1,\ldots,t-1$ and is therefore independent of $W_t$! By monotone
convergence (Wald's identity),
$$\mathbb E\!\left[\sum_{t=1}^\tau W_t\right]
  =\sum_{t=1}^\infty\mathbb E[W_t\mathbf 1_{\tau\ge t}]
  =\sum_{t=1}^\infty\mathbb EW_t\cdot\Pr(\tau\ge t)
  =\mu_N\mathbb E\tau=\frac{\mu_N}{s_N}\le\frac{2\mu_N}{\Pi_N}.\quad\blacksquare$$

### Explicit cost of the $L$-smooth schedule $m=M_{L,N}$

Fix an integer smoothness cutoff $L\ge3$ and choose the deterministic
generator $\mathcal G$ returning
$$M_{L,N}=\prod_{\substack{3\le r\le L\\r\text{ prime}}}r^{\lfloor\log_r N\rfloor}.$$

1. **Bit length and construction of $M_{L,N}$:** For each odd prime
   $r\le L$, $r^{\lfloor\log_r N\rfloor}\le N<2^n$, and there are fewer
   than $L$ odd primes up to $L$; hence
   $$b_M=\mathrm{bitlength}(M_{L,N})\le nL.$$
   Sieving odd primes up to $L$ takes $O(L\log\log(L+2))$ operations, and
   multiplying the prime powers sequentially (with schoolbook integer
   multiplication of an $O(nL)$-bit accumulator by an $O(n)$-bit factor
   $O(L)$ times) takes $O(L^2n^2)$ bit operations (or $\widetilde O(nL)$
   with a product tree). This can be computed **once** during
   preprocessing or per trial without changing $\mathrm{poly}(n,L)$.
2. **Per-trial group and gcd bit work:**
   - Sampling $(h_1,t_1,t_2)$ and running Steps 1–4 of §2 takes $O(n^2)$
     expected schoolbook bit work.
   - Computing $C_0=[M_{L,N}]P$ uses $\le2b_M\le2nL$ calls to Lemma 5.1,
     costing $O(Ln^3)$ bit work with schoolbook arithmetic.
   - The $2$-Sylow doubling ladder $C_1,\ldots,C_n$ uses at most $n$
     calls to Lemma 5.1, costing $O(n^3)$ bit work—**independent of $L$**.
   - Any terminal readout (`[(M_{L,N}+1)/2]P` or `[(M_{L,N}+1)/2]P'`)
     uses at most $2nL+O(1)$ calls to Lemma 5.1, costing $O(Ln^3)$ bit work.
   Hence $\mu_N=O(L^2n^2+Ln^3)=\mathrm{poly}(n,L)$.
3. **Equivalence of $S_\ell$ to unrestricted $L$-smoothness of $\mathrm{ord}_\ell(P)$:**
   Suppose $(h_1,t_1,t_2)\bmod\ell\in\mathcal V_\ell$ and
   $\mathrm{ord}_\ell(P)$ is $L$-smooth (every prime factor of
   $\mathrm{ord}_\ell(P)$ is $\le L$, **including $2$**!). Write
   $\mathrm{ord}_\ell(P)=2^{e_\ell}o_\ell$ with $o_\ell$ odd. By
   Proposition 4.1(3):
   - $e_\ell\le\lfloor\log_2(\ell+1+2\sqrt\ell)\rfloor-2
     \le\lfloor\log_2(2\ell)\rfloor-2<\mathrm{bitlength}(N)=n$;
   - For every odd prime $r\mid o_\ell$, $r\le L$ and
     $r^{v_r(o_\ell)}\le o_\ell<\ell/4<N$, so $v_r(o_\ell)\le\lfloor\log_r N\rfloor$,
     whence $o_\ell\mid M_{L,N}$.
   Therefore $\mathrm{ord}_\ell(P)=2^{e_\ell}o_\ell\mid 2^{e_\ell}M_{L,N}$
   with $0\le e_\ell\le n$, proving $[2^{e_\ell}M_{L,N}]P=O$ in
   $E(\mathbb F_\ell)$!

### Corollary 6.2 (Unrestricted one-prime $L$-smoothness reduction)

*For every semiprime $N=pq$ with distinct primes $p,q\ge13$ and every
cutoff $L\ge3$ for which the displayed capture probability is positive,
the complete $2$-Sylow algorithm with $m=M_{L,N}$ has expected bit work*
$$\mathbb ET_N\;\le\;O(n^2)+\frac{O(L^2n^2+Ln^3)}{\Pr_{\mathcal V_p\times\mathcal V_q}\bigl(\mathrm{ord}_p(P)\text{ is }L\text{-smooth }\lor\ \mathrm{ord}_q(P)\text{ is }L\text{-smooth}\bigr)}.$$

For $g(n)\ge1$, the suggested sufficient target of probability
$n^{-O(g(n))}$ at $L=n^{O(g(n))}$ is excluded for this source on balanced semiprimes when
$(g(n)\log n)^2=o(n)$. The [small-cutoff bound](full-two-sylow-smooth-capture-bound.md)
proves that its smooth-order event has probability at most
$\exp(-\Omega(n/(g(n)\log n)))$ in that regime. The displayed runtime
upper bound remains valid, but this event cannot supply its proposed
almost-polynomial rate. Sections 4–5 of that note also bound every
factor exit of the fixed reference schedule, including its early gcds.
They do not cover arbitrary curve-dependent annihilator selection.
