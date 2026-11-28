# Half-turn polar completion: checked coefficient identities

[HalfturnPolarCompletion.lean](../formalization/Wimmelbilder/HalfturnPolarCompletion.lean)
checks actual bilinear and tensor identities supporting the ordinary
[half-turn root-certificate completion](halfturn-root-certificate-completion.md).
It uses a commutative coefficient ring $R$ of characteristic two and
$R$-modules. The bilinear map is arbitrary: symmetry or alternation of
the coefficient tensor is not assumed.

## 1. Cancellation and two polar rows

For an actual linear involution $J$, the module derives
$$
 J(x+Jx)=x+Jx,\qquad (x+Jx)+J(x+Jx)=0.
$$
Thus the square-zero property of $q=1+J$ follows from the stated
involution and characteristic two.

For an actual bilinear map $B$, define
$$
 D_T(x)=B(x,Tx),\qquad
 P_T(x,y)=B(x,Ty)+B(y,Tx).
$$
If $Jb=b$, the checked cancellation is
$$
                 P_{\mathrm{id}}(x,b)+P_J(x,b)=B(b,x+Jx).
$$
It needs only that particular fixed vector, not invariance of an acquired
working space. A supplied preimage $x+Jx=a$ gives $B(b,a)$ on the right.

Taking $B(x,y)=x\otimes y$, a linear section $s$ and inclusion $\iota$
with
$$
 s(a)+J s(a)=\iota(a),\qquad J\iota(b)=\iota(b),
$$
the actual tensor version is
$$
 P_{\mathrm{id}}(s(a),\iota(b))+P_J(s(a),\iota(b))
                         =\iota(b)\otimes\iota(a).
$$
This is a coefficient identity for the low-by-low block. Availability
of the section vectors and the two polar rows still has to be acquired
by the proposed compiler. The proof does not replace the full restricted
kernel by the image of $q$.

## 2. Paired diagonals and polars

Suppose the supplied linear scale map $T$ commutes with $J$:
$J(Tx)=T(Jx)$. Lean proves
$$
 D_T(x)+D_{JT}(x)=B(x,T(x+Jx))
$$
and
$$
 P_T(x,y)+P_{JT}(x,y)
   =B(x,T(y+Jy))+B(y,T(x+Jx)).
$$
These identities use bilinearity and the explicit commutation equation;
they do not require a scale-invariant working feature space. In fact
the paired identities themselves use no characteristic-two cancellation,
although the module states them in its characteristic-two setting.

Now let $s,\iota:W\to V$ and $C:W\to W$ be actual linear maps with
$$
 (1+J)s=\iota,\qquad T\iota=\iota C.
$$
The checked section identities substitute these equations into the paired
rows, producing $B(s(a),\iota(Ca))$ and the corresponding two-term polar
expression. No equivariance of $s$ is assumed: $Ts=sC$ is unnecessary.

## 3. An actual tensor-map lift, not a scalar answer

The cached tensor-product API permits the structural map itself:
$$
 F=s\otimes\iota:
       W\otimes_R W\longrightarrow V\otimes_R V.
$$
For $B$ the canonical top tensor map, Lean checks
$$
 \begin{aligned}
 F(a\otimes Ca)&=D_T(s(a))+D_{JT}(s(a)),\\
 F(a\otimes Cb+b\otimes Ca)
   &=P_T(s(a),s(b))+P_{JT}(s(a),s(b)).
 \end{aligned}
$$

Finally the finite coefficient-transport theorem takes a supplied exact
lower coefficient certificate
$Q=\sum_{i\in I}c_iG_i$ and proved generator lifts $F(G_i)=H_i$, and
derives
$$
                         F(Q)=\sum_{i\in I}c_iH_i.
$$
The preceding diagonal and polar theorems provide the actual generator
identities. The coefficients are retained unchanged. Output vectors
can be handled coordinatewise; sharing does not XOR away different
requested outputs.

A known scalar contraction of $Q$ does not imply this coefficient
certificate. Nor does the formal theorem acquire its source vectors,
coefficients or images. Top diagonal constants must still be computed
from the top arithmetic roots. Their relation to lower roots, and
multi-level complete lift-packet or subgroup-fiber formulas, remain
ordinary arguments; no root-count identity is asserted by this module.

## 4. Checked scope

The module contains thirteen declarations: characteristic-two module
cancellation, two involution consequences, the fixed-vector and section
two-polar identities, paired diagonal and polar identities, their two
section versions, three actual tensor specializations and finite
coefficient-certificate transport.

Only the explicitly displayed fixed-vector, involution, commutation,
section and intertwining hypotheses are used where required. No desired
feature-space invariance, faithful fingerprint, root-menu completeness,
compact recursive representation or acquisition-cost bound is assumed
implicitly. Those compiler and arithmetic obligations remain in the
ordinary notes. No numerical producer or arithmetic reference was called.
