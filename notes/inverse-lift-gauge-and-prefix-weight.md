# Removing the inverse lift bit retains the original prefix weight

There is an exact change of sheet coordinates for the inverse map. It
removes the lift bit except at two possible lower roots. Its selector,
however, contains the inverse relation itself. On the entire original
oriented safe-rectangle family, the transformed mixed term is precisely
the original weighted inverse rectangle. A separate reflected-inverse
symmetry does give a small root readout for a restricted family of
weights. These are ordinary identities, not a new counting implementation
or a prefix-progress theorem.

## 1. Actual dyadic conjugacy and its defects

Let $Q=2^h$, $h\ge3$, $K=2Q$, and let $N$ be odd. Use canonical odd
representatives $0<y<Q$ and set

$$
 z=\phi(y)=Ny^{-1}\bmod Q,\qquad
 t(y)=\left(\frac{yz-N}{Q}\right)\bmod2.
$$

The quotient is an integer and may be negative. Its parity retains
$N\bmod2Q$, not just $N\bmod Q$. Since $yz$ is symmetric and
$\phi^2=1$, one has $t\circ\phi=t$. Direct multiplication gives the
actual upper inverse map in sheet coordinates:

$$
 \Phi_K(y+Q\epsilon)
       =\phi(y)+Q\bigl(\epsilon+t(y)\bmod2\bigr).
$$

Define binary functions

$$
 \sigma(y)=t(y)[y<\phi(y)],\qquad
 d(y)=t(y)[\phi(y)=y].
$$

For a nonfixed pair, precisely one of $y<\phi(y)$ and
$\phi(y)<y$ holds. At a fixed point both indicators are zero. Therefore

$$
                  t+\sigma+\sigma\circ\phi=d.
$$

The actual bijection

$$
 \Theta_\sigma(y,e)=y+Q(e+\sigma(y)\bmod2)
$$

conjugates the upper inverse to

$$
        (y,e)\longmapsto(\phi(y),e+d(y)).
$$

The defect is not an uncomputed dense function. If $N\not\equiv1\pmod8$,
the lower inverse has no fixed points and $d=0$. Otherwise there are four
lower roots of $y^2=N\pmod Q$. Exactly two also obey
$y^2=N\pmod{2Q}$, each giving two upper fixed points; the other two have
$t=1$ and give the two defect points. Thus the defect has exactly zero or
two lower points. The four upper roots and these lower exceptions can be
acquired by the existing dyadic root method.

## 2. The same tensor coefficient still has to be read

Let $H$ be the physical lower-half indicator, let an up-arrow denote
periodic inclusion, and put $F=H+\sigma^\uparrow$. This is a complement
selector. Write $\kappa_Q(u,v)=\sum_y u(y)v(\phi(y))$ over
$\mathbb F_2$. Summing the two actual upper sheets gives

$$
 \kappa_K(Fu^\uparrow,Fv^\uparrow)
          =\kappa_Q((1+d)u,v),
 \qquad
 \kappa_K(Fu^\uparrow,v^\uparrow)=\kappa_Q(u,v),
 \qquad
 \kappa_K(u^\uparrow,v^\uparrow)=0.
$$

This makes the kernel matrix simpler in the new coordinates. But the
original section changes by

$$
                    Hu^\uparrow=Fu^\uparrow+(\sigma u)^\uparrow.
$$

Consequently the original section-by-section value is still

$$
 \begin{aligned}
 \kappa_K(Hu^\uparrow,Hv^\uparrow)
   & =\kappa_Q((1+d)u,v)+\kappa_Q(\sigma u,v)+\kappa_Q(u,\sigma v)\\
   & =\kappa_Q((1+t)u,v).
 \end{aligned}
$$

The second equality uses the shared inverse argument in all terms. It
does not permit separate sampling or independent replacement of the
two restrictions. This is the same retained coefficient issue exposed by
[the two-sheet interface](half-turn-mask-formalization.md) and
[coefficient completion](halfturn-root-certificate-completion.md).

For actual safe rectangles $A\times B$ with every $a\in A$ smaller than
every $b\in B$, their inverse-graph support has $y<\phi(y)$. On that
support,

$$
              \sigma(y)=t(y),\qquad \sigma(\phi(y))=0,
              \qquad d(y)=0.
$$

Thus the first new mixed term is exactly the original carry-weighted
inverse rectangle, and the other mixed term is zero. The assertion holds
simultaneously for every linear combination of queries supported in
$y<z$. Sharing one $\sigma$ across all original lower-factor/cofactor
prefixes does not itself cancel this weight. Cancelling a query against
its transpose gives the familiar symmetric/root readout; it does not
recover the original orientation separately.

## 3. A genuine reflected-inverse cancellation

There is a narrower positive readout. Let $\nu(y)=Q-y$. If
$yz-N=Qk$, then

$$
 \frac{(Q-y)(Q-z)-N}{Q}=k+Q-y-z.
$$

The added term is even. Hence $t\circ\nu=t$, and $\phi$ commutes with
$\nu$. Define the involution $\psi=\nu\circ\phi$. The inequalities
$Q-z<Q-y$ and $y<z$ are equivalent, so

$$
                          \sigma\circ\psi=\sigma.
$$

For any binary weight $w$ with $w\circ\psi=w$, pair the nonfixed
$\psi$-orbits. The exact weighted sum is

$$
 \sum_y\sigma(y)w(y)
   =\sum_{y^2=-N\bmod Q}\sigma(y)w(y).
$$

At such a root, $\phi(y)=Q-y$ and
$t(y)=1-((y^2+N)/Q\bmod2)$. Thus $\sigma(y)=1$ exactly when

$$
                      y<Q/2,\qquad y^2=-N\pmod{2Q}.
$$

For $Q\ge8$, there are no such points unless $N\equiv7\pmod8$.
In that case the four roots modulo $2Q$ reduce to two opposite roots
modulo $Q$, exactly one of which lies below $Q/2$. Denote that point by
$r_N$. Therefore

$$
 \sum_y\sigma(y)w(y)=
 \begin{cases}
 w(r_N),&N\equiv7\pmod8,\\
 0,&\text{otherwise}.
 \end{cases}
$$

In particular the unweighted parity of $\sigma$ is
$[N\equiv7\pmod8]$. A concrete readable family is
$w(y)=u(y)u(Q-\phi(y))$; its weighted value is $u(r_N)$ in the
nonzero case. The corresponding polar
$u(y)v(Q-\phi(y))+v(y)u(Q-\phi(y))$ has value zero. These are actual
root readouts, assuming the supplied operands can be evaluated at the
acquired root. Arbitrary interval weights or generating-function weights
are not $\psi$-invariant. Pairing a safe query with its reflected,
transposed rectangle can cancel their sum, but does not supply the two
original answers individually.

The finite cancellation here is an application of the already checked
[weighted involution theorem](weighted-symmetric-readout-formalization.md).
Its reflected-diagonal specialization is the existing $-N$ root readout
from [negation-orbit extension, Section 2](negation-orbit-extension.md).
The additional conclusion here is its exact interpretation for the gauge
selector and general supplied invariant weights, not a new general
inverse counter. No new generic formalization is needed for it. In the
top-class geometry $A,B\subseteq[1,d]$ with $d<Q/4$, the map $\psi$
sends every contributing source point above $3Q/4$; that original
rectangle weight cannot be invariant unless it is empty.

## 4. Exact acquisition boundary

Point membership in $\sigma$ requires one dyadic inverse and polynomial
bit work. Counting or fingerprinting a restricted $\sigma$ is different.
Its support has the exact witness description

$$
 0<y<z<Q,\qquad y,z\text{ odd},\qquad
                     yz=N+Q(2k+1),\qquad k\in\mathbb Z.
$$

The inverse partner is unique, so there is no multiplicity error in this
description. But the equation contains the product of two variable
coordinates. The existing fixed-dimensional **linear** quotient-polytope
compiler does not apply. Bitwise expansion makes the dimension grow with
the input width; calling the three-variable quadratic equation a bounded
linear polytope would be incorrect.

Even when both coordinates are restricted to an original safe rectangle,
the weighted term remains an actual inverse-graph restriction. In the
usual top chart $Q<N<2Q$ with $0<yz<2N$, its odd quotient branches are
$yz=N-Q$ and $yz=N+Q$. This is a description of the extra product
equations, not an acquired count of their solutions.

The root readout of Section 3 therefore gives a useful exact subfamily,
while the general query-restricted mask and its field fingerprint remain
unacquired by the present fixed-overlay machinery. No broad counting
algorithm, all-prefix compression or progress law follows from the
small defect set alone.
