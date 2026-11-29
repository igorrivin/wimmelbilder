# Square-relation density from separated prime products

The acquired two-thirds-window sampler and shared smoothness test admit a stronger elementary density estimate. Keeping prime-bin labels through the product count reduces the representation multiplicity from a factorial bound to $2^J$. With ordinary dense elimination this gives, for every fixed distinct odd semiprime $N$,

$$
\mathbb E T_N\le
\exp\!\left((\sqrt{3/2}+o(1))
              \sqrt{\log N\log\log N}\right).
$$

This improves the complete calculation in the
[batch acquisition note](batched-square-relation-acquisition.md), by a finite counting argument and a different public prime base. It uses the same classical sampler and arithmetic algorithms. It is not a new best general factoring bound; the [Lenstra–Pomerance comparison, Theorem 10.5](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf), has constant $1+o(1)$. No numerical experiment, implemented engine or Lean complexity theorem is claimed here.

## 1. The actual finite product family

The subsequent [sparse-kernel construction](sparse-square-relation-kernel.md)
uses this same finite density theorem with retuned bins and a quadratic
dependency cost. Its complete coefficient is $2/\sqrt3$; the proof below
retains the dense-elimination schedule for comparison.

Let $N=pq$ with distinct odd primes. Choose integers $H,J,Y$ satisfying $J\ge1$, $2\le H<N/2$, and

$$
                  Y^{2J}\le(H-1)R^{J(J-1)},
\qquad R=256.
$$

For $0\le j<J$, let

$$
\mathcal F_j
=\{\ell:\ell\text{ is prime},\quad Y/R^{j+1}<\ell\le Y/R^j\},
\qquad h_j=|\mathcal F_j|,
\qquad\mathcal F=\bigcup_{j<J}\mathcal F_j,
\qquad h=|\mathcal F|.
$$

The bins are disjoint, including their endpoints. Their tests can be performed as the integer inequalities $R^{j+1}\ell>Y$ and $R^j\ell\le Y$. In the application all base primes are below $N$. First check their gcds with $N$ and return a proper divisor if one occurs. In the remaining branch every base prime is a unit. Assume for the finite density statement that every bin is nonempty.

A word chooses one prime $a_j\in\mathcal F_j$ from each bin. There are

$$
                         M=\prod_{j<J}h_j
$$

words. Give a word the square class of $\prod_j a_j$ in
$G=(\mathbb Z/N\mathbb Z)^\times/((\mathbb Z/N\mathbb Z)^\times)^2$.
The Chinese remainder theorem shows that $G$ has four elements and every element has square one. This fact is used only in the proof; the algorithm never computes these classes or uses $p,q$.

If $m_g$ is the number of words in class $g$, then

$$
\#\{(a,b):\text{the two words have the same class}\}
=\sum_{g\in G}m_g^2\ge\frac{M^2}{4}.
$$

Every such pair gives the positive integer

$$
                     w=\prod_{j<J}a_jb_j.
$$

It is a unit quadratic residue modulo $N$, is supported on the acquired prime base, and satisfies

$$
w\le\prod_{j<J}(Y/R^j)^2
=Y^{2J}R^{-J(J-1)}\le H-1.
$$

There is no modular wrap in this product bound.

For a fixed integer product $w$, the number of word-pair representations is at most $2^J$. To see this, fix one representation. Unique prime factorization and disjoint bin membership determine, in every bin, the unordered pair of prime occurrences contributing to $w$. Any other representation must either keep that pair's assignment to the two words or swap it. If the two primes coincide, the swap produces no new representation. Thus the full fiber is contained in the image of the $J$ independent binary swaps. This argument preserves the bin labels; it does not replace them by an arbitrary ordering of $2J$ primes.

Consequently the number of distinct positive base-smooth unit quadratic residues below $H$ obeys

$$
                         V_H\ge\frac{M^2}{4\cdot2^J}.
$$

The [Lean companion](separated-prime-products-formalization.md) proves
the coordinate match-or-swap conclusion from actual prime disjointness,
the resulting fiber bound, and the four-class image-count inequality.
The CRT interpretation, product-window estimate, sampling and complete
complexity calculation remain ordinary proofs.

No good pair, square class or factorization of $N$ must be acquired to use this lower bound. Its role is to price acceptance in the independently acquired proposal algorithm.

## 2. Root-window acceptance

Use the exact uniform sampler on all nonzero roots whose centered squares lie in $[-H,H)$, with the finite conventions in [Section 7 of the batch note](batched-square-relation-acquisition.md#7-complete-composition-at-the-two-thirds-scale). Its set has at most $8H$ points. Each of the $V_H$ unit quadratic residues above contributes four points. Accept only positive base-smooth residues. The actual probability on this fixed input therefore satisfies

$$
\boxed{\displaystyle
\rho_H\ge\frac{M^2}{8H\,2^J}.}
$$

The products used for the lower bound are not the proposal distribution: no square roots of these products are constructed. The proposals still come from the root-complete window sampler. Thus, conditional on each accepted residue and the entire past, its fresh root remains uniform among four possibilities.

In particular the batch algorithm's dependency readout retains conditional factor success $1/2$. With expected proposal work $A_H(N)$ and base preparation $T_{\mathcal F}$, the previously proved bound applies without modification:

$$
\mathbb E T_N\le T_{\mathcal F}
+\widetilde O\!\left(
\frac{h\bigl(A_H(N)+\mathrm{poly}(n)\bigr)}{\rho_H}
+h^3\mathrm{poly}(n)\right),
\qquad n=\mathrm{bitlength}(N).
$$

Each batch contains $h$ raw proposals, including those with negative centered squares. No extra draws to fill a positive-only batch are omitted from this cost. Accepted factorization, original-row storage, dense binary elimination, modular square-root readout and the last batch's unused proposals remain charged.

## 3. An elementary populated-bin bound

Only weak Chebyshev estimates are needed. Here is an elementary justification with fixed constants. Write

$$
\theta(x)=\sum_{\ell\le x,\ \ell\text{ prime}}\log\ell,
\qquad
\psi(x)=\sum_{\ell^a\le x,\ \ell\text{ prime},\ a\ge1}\log\ell.
$$

For an integer $m\ge1$, each term in the prime-adic valuation formula for $\binom{2m}{m}$ is zero or one. Hence this binomial coefficient divides the least common multiple of $1,\ldots,2m$. The central binomial coefficient is at least $2^{2m}/(2m+1)$, giving

$$
\psi(2m)\ge2m\log2-\log(2m+1).
$$

Conversely, every prime power in $(m,2m]$ contributes its prime's logarithm to that valuation. Thus

$$
\psi(2m)-\psi(m)\le\log\binom{2m}{m}\le2m\log2.
$$

Summing over dyadic intervals proves $\psi(x)\le4x\log2$ for $x\ge1$. Also $\psi(x)-\theta(x)=O(\sqrt x\log^2x)$: all contributing primes are at most $\sqrt x$, with at most $\log_2x$ possible exponents. Taking $m=\lfloor x/2\rfloor$ in the lower bound therefore yields, for all sufficiently large $x$,

$$
\frac{x}{4\log x}\le\pi(x)\le\frac{8x}{\log x}.
$$

For the upper inequality use
$\pi(x)\le\sqrt x+2\theta(x)/\log x$; the lower follows from
$\theta(x)\le\pi(x)\log x$. These deliberately loose constants suffice.

For all sufficiently large $x$ with $x\ge R^2$, both prime-counting bounds apply at $x$ and $x/R$, and $\log(x/R)\ge\tfrac12\log x$. Consequently

$$
\pi(x)-\pi(x/R)
\ge\left(\frac14-\frac{16}{R}\right)\frac{x}{\log x}
\ge\frac{x}{8\log x}.
$$

With $x=Y/R^j$, this proves

$$
                   h_j\ge\frac{Y}{8R^j\log Y}
$$

as soon as the smallest endpoint is sufficiently large. There is no prime number theorem or unproved prime-gap input. The algorithm checks actual bin membership; it does not need the asymptotic inequalities to decide which primes to use.

## 4. Public parameter choice and full cost

Set

$$
H=4\lceil\sqrt[3]{N}\rceil^2,
\qquad n_H=\mathrm{bitlength}(H),
\qquad
J=\max\left(1,\left\lfloor
\sqrt{\left\lfloor n_H/\lceil\log_2n_H\rceil\right\rfloor}
\right\rfloor\right),
$$

and then choose the exact integer root

$$
Y=\left\lfloor
\bigl((H-1)R^{J(J-1)}\bigr)^{1/(2J)}
\right\rfloor.
$$

Handle $2H\ge N$ by trial division. Sieve up to $Y$ and construct the displayed bins; if $Y\ge N$ or a bin is empty, use trial division as well. These are public guards. The estimates below show that the guarded exceptional cases occur only for finitely many inputs. Base-prime gcd tests may instead finish immediately.

The radicand has $O(\log H+J^2)$ bits. Put $v=\log H$ and $t_H=\sqrt{v\log v}$. The binary schedule satisfies

$$
J=(1+o(1))\sqrt{v/\log v}.
$$

If $Y_*$ is the positive real root before rounding, then

$$
\log Y_*=
\frac{\log(H-1)}{2J}+\frac{J-1}{2}\log R.
$$

Since $Y=\lfloor Y_*\rfloor$, the error in $2J\log Y$ is $O(J/Y_*)=o(1)$. Thus

$$
2J\log Y-J(J-1)\log R=v+o(1),
\qquad
\log Y=(1/2+o(1))t_H.
$$

Even the smallest bin endpoint tends to infinity:
$\log(Y/R^J)=(1/2+o(1))t_H$, because $J=o(t_H)$.
The populated-bin bound therefore applies to every bin for all sufficiently large $N$. Also $Y<N$ eventually. The guards leave no exceptional infinite input family.

The acquired base has $h\le Y$ and contains the first bin, so

$$
\log h=(1/2+o(1))t_H.
$$

Meanwhile the finite lower bound on each $h_j$ gives

$$
\begin{aligned}
2\log M
&\ge 2J\log Y-J(J-1)\log R
       -2J\log\log Y-2J\log8\\
&=v-(1+o(1))t_H.
\end{aligned}
$$

Here $2J\log\log Y=(1+o(1))t_H$, and the losses $O(J)$, including the binary-swap term $J\log2$, are $o(t_H)$. Substitution into the exact window density yields

$$
                      \rho_H\ge\exp(-(1+o(1))t_H).
$$

All preparation is paid. Computing the radicand and its integer root has polynomial bit cost in $n$; its length is $O(v+J^2)=O(v)$. A sieve, gcd tests and explicit bin construction cost at most $Y\,\mathrm{poly}(n)$ and write at most that much data. The Vallée/Gentry proposal cost is polynomial in the original input length. Thus the two dominant terms satisfy

$$
h/\rho_H\le\exp((3/2+o(1))t_H),
\qquad
h^3=\exp((3/2+o(1))t_H).
$$

The complete expected bit bound is therefore

$$
\mathbb E T_N
\le\exp((3/2+o(1))t_H)
=\exp\!\left((\sqrt{3/2}+o(1))
              \sqrt{\log N\log\log N}\right).
$$

This argument shares counting information, not a list of the word pairs. It neither enumerates $M^2$ products nor learns which words have the same hidden square class. The independently acquired sampler and the finite density inequality together pay for the actual relation stream. Smoothness rejection remains, and no sampler below the two-thirds residue scale is obtained.
