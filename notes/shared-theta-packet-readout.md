# Working note: exact packets and the retained arithmetic readout

This records three tested groupings of the remaining shared readout.
Each grouping has a short exact description. None of the identities
below supplies a new polynomial acquisition bound. The distinction is
between constructing packet labels and acquiring their values.

## 1. Dyadic frequency packets

Let $N=pq$ for distinct odd primes $p<q$, let $T=2^n>N$, and put
$M=T^2=2^{2n}$. Supply
$I\subseteq[2,\lfloor\sqrt N\rfloor]$, and write
$I_o=\{P\in I:P\text{ odd}\}$ and $a=|I_o|$.
Consider the exact target-coefficient integrand

$$
 X(t)=\sum_{P\in I_o}\sum_{0\le Q<T}
                    e^{2\pi it(PQ-N)/M},\qquad t\in\mathbb Z/M\mathbb Z.
$$

Restricting $P$ to odd values and adding the row $Q=0$ preserve the
target coefficient. In particular $Q=0$ is a known zero-mean Fourier
row, not a pointwise identity for the positive squared-defect Gaussian.
There is no product alias modulo $M$, so

$$
 M^{-1}\sum_{t\bmod M}X(t)=[p\in I].
$$

For $0\le j\le2n$, let

$$
 C_j=\#\{(P,Q)\in I_o\times[0,T):PQ\equiv N\pmod{2^j}\}.
$$

Thus $C_0=aT$. Frequencies of exact additive order $2^j$ have the
form $t=2^{2n-j}u$ with $u$ odd modulo $2^j$. Their actual packet sum is

$$
 A_j=\sum_{\substack{u\bmod2^j\\u\text{ odd}}}
                  X(2^{2n-j}u)
     =2^j C_j-2^{j-1}C_{j-1},\qquad j\ge1.
$$

Indeed, for each integer defect $d$, subtracting the even frequencies
from all frequencies gives

$$
 \sum_{\substack{u\bmod2^j\\u\text{ odd}}}e^{2\pi iud/2^j}
 =2^j[2^j\mid d]-2^{j-1}[2^{j-1}\mid d].
$$

This proves the packet identity without any probabilistic assumption.
Including the zero-frequency packet $A_0=aT$, the sums telescope to

$$
 \sum_{j=0}^{2n}A_j=2^{2n}C_{2n}.
$$

**The acquired part.** For $1\le j\le n$, every $P\in I_o$ is a
unit modulo $2^j$, and $[0,T)$ contains exactly $T/2^j$ complete residue
systems. Hence

$$
 C_j=aT/2^j,\qquad A_j=0\quad(1\le j\le n).
$$

These packet values, the zero packet and their labels have polynomial
bit acquisition cost. In fact each individual nonzero frequency of
order at most $T$ gives $X(t)=0$ by the complete $Q$-sum.

**The remaining part.** When $n<j\le2n$, the same inverse has only one
canonical representative, and the interval is shorter than its modulus:

$$
 C_j=\#\{P\in I_o:[NP^{-1}]_{2^j}<T\}.
$$

These are exactly sharp dyadic inverse-window counts, with $j-n$ upper
bits required to vanish. They form a decreasing filtration starting at
$C_n=a$ and ending at $C_{2n}=[p\in I]$. Knowing that there are only
$n$ remaining packet labels does not acquire any of these counts.
A direct fallback enumerates $I_o$ and computes the required modular
inverses in $|I_o|\,\mathrm{poly}(n)$ bit work. The existing single-entry
quadratic constructor does not supply the complete primitive-frequency
average in the definition of $A_j$. Replacing that average by the
displayed $C_j$ formula therefore returns the previously retained
[inverse-window interface](fourier-readout-acquisition.md), not a new
evaluation algorithm.

## 2. One Smith type and a nontrivial multiplicity

An index-$N$ sublattice of $\mathbb Z^2$ has a unique column Hermite
normal form

$$
 \begin{pmatrix}a&b\\0&d\end{pmatrix},
 \qquad ad=N,\quad a,d>0,\quad0\le b<a.
$$

Since $N$ is squarefree, its Smith factors $s_1\mid s_2$ with
$s_1s_2=N$ must have $s_1=1,s_2=N$. Thus all these matrices have the
single Smith type represented by $\mathrm{diag}(1,N)$. This is a real
orbit compression, but it retains the HNF multiplicity

$$
 \#\{L\subseteq\mathbb Z^2:[\mathbb Z^2:L]=N\}
       =\sum_{a\mid N}a=\sigma_1(N)=N+1+p+q.
$$

The index-$N$ lattice interpretation of the Hecke operator is described
in [Sutherland's primary lecture notes, §24.2](https://math.mit.edu/classes/18.783/2013/LectureNotes24.pdf).
The count above follows directly from the displayed HNF, independently
of any analytic modular-form evaluation.

The exact prefix is also retained in this language:

$$
 \sum_{\substack{ad=N\\0\le b<a}}
                  \frac{[a\in I]}a
 =\sum_{a\mid N}[a\in I]=[p\in I].
$$

Each eligible $a$ contributes $a$ copies, each with weight $1/a$.
Acquiring this weighted trace is consequently the original count
problem. Dropping the weight or the prefix changes the requested
quantity; replacing the whole orbit by a single representative drops
its multiplicity.

Even the unweighted multiplicity would give the factors: from an exact
$\sigma_1(N)$, compute $p+q=\sigma_1(N)-N-1$ and solve the resulting
quadratic. The explicit HNF list has $\sigma_1(N)>N$ members, so
enumerating that list has numerical-size cost. A short double-coset
description alone is not an acquired trace. No lower bound on a
different, genuinely shared trace algorithm is asserted here.

## 3. Subtracting the universal Ramanujan background

For an integer $r\ge1$, define the complete Ramanujan sum

$$
 c_r(N)=\sum_{\substack{u\bmod r\\(u,r)=1}}
                             e^{2\pi iuN/r}
       =\sum_{d\mid(r,N)}d\mu(r/d).
$$

For a positive integer $s$, absolute convergence permits the exact
rearrangement

$$
 \sum_{r\ge1}\frac{c_r(N)}{r^{s+1}}
 =\sum_{d\mid N}d^{-s}\sum_{k\ge1}\frac{\mu(k)}{k^{s+1}}
 =\frac{\sigma_{-s}(N)}{\zeta(s+1)}.
$$

The complete-sum identity and this derivation are also given in
[Murty, *Ramanujan series for arithmetical functions*, pp. 21–23](https://hrj.episciences.org/180/pdf).
Subtracting the case whose complete sums are $\mu(r)$ gives

$$
 \sigma_{-s}(N)-1
 =\zeta(s+1)\sum_{r\ge1}
                    \frac{c_r(N)-\mu(r)}{r^{s+1}}.
$$

For $N=pq$, every $r<p$ is coprime to $N$, so every summand in this
subtracted prefix vanishes. The first nonzero term is at $r=p$,
where $c_p(N)-\mu(p)=p$. The full answer is

$$
 \sigma_{-s}(N)-1=p^{-s}+q^{-s}+N^{-s}.
$$

Thus taking a larger weight $s$ improves convergence but does not put
factor information into the terms with $r<p$. Truncating the subtracted
series before that modulus returns zero, whereas the desired correction
is positive. This observation is specific to that truncation strategy;
it does not rule out a different exact resummation.

The values of $\mu(r)$ and the complete sums are not supplied by an
oracle here. Enumerating a finite range can be paid by a sieve and exact
gcd arithmetic, with work polynomial in the **numerical** range and
$\log N$. Replacing the infinite series by
$\sigma_{-s}(N)$ merely names its unacquired value. No new shared
acquisition bound, generic impossibility statement or numerical evidence
is claimed by any of these three identities.
