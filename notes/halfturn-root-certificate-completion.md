# Completing half-turn coefficients with shared root packets

This ordinary construction continues
[the coefficient-lifting argument](halfturn-root-certificate-lifting.md).
It supplies exact zero-block certificates, compiles complete and clipped
scale packets, and identifies the new coefficient operation required by
a two-section lift. It changes no frozen numerical menu.

## 1. Sections, generators and their constants

Let $G_M$ be the odd residues modulo $M=2^k$. All functions and tensors
have coefficients in $\mathbb F_2$. For dyadic $H\mid M$, $H\ge2$,
let $s_H^M$ extend a function on canonical odd residues $0<x<H$ by
zero outside that interval. Let $\iota_H^M$ pull it back by reduction
modulo $H$. These are different linear maps.

For one step $M=2H$, put $j=1+H$, $J=T_j$ and $q=1+J$, where
$T_cf(x)=f(c^{-1}x)$. Then
$$
 q s_H^M=\iota_H^M,\qquad J\iota_H^M=\iota_H^M,
 \qquad qT_c=T_cq.
$$
Define actual coefficient rows
$$
 D_c(f)=f\otimes T_cf,\qquad
 P_c(f,g)=f\otimes T_cg+g\otimes T_cf.
$$
Their top inverse-kernel values are respectively
$$
 r_{M,c,N}(f)=\sum_{x^2=c^{-1}N\bmod M}f(x),\qquad 0.
$$
The diagonal formula pairs the involution $x\mapsto c^{-1}N/x$;
at a fixed point, $f(x)^2=f(x)$. It holds for every binary function,
not only for an interval indicator.

If $a,b\in\ker q$ and $x=s_H^M(\mathrm{res}\,a)$, expansion gives
$$
 \boxed{P_1(x,b)+P_j(x,b)=b\otimes a.}
$$
Indeed the two $x\otimes b$ terms cancel, leaving
$b\otimes(x+Jx)=b\otimes a$. Thus the low-by-low block has a genuine
two-polar coefficient certificate with zero constant. Acquiring $x$ and
the relevant operands is still part of the construction.

For lower tensors define $F_H^M=s_H^M\otimes\iota_H^M$. In a single
step, with $c$ any supplied top lift of its lower residue,
$$
 \begin{aligned}
 F_H^M(D_c(a))&=D_c(s_H^Ma)+D_{jc}(s_H^Ma),\\
 F_H^M(P_c(a,b))&=P_c(s_H^Ma,s_H^Mb)+P_{jc}(s_H^Ma,s_H^Mb).
 \end{aligned}
$$
No equivariance $T_cs=sT_c$ is assumed. Only the inclusion intertwines
the scale action. The diagonal constants on the right sum to the lower
root constant; the polar constants are zero. Also
$K_M(N;F_H^MQ)=K_H(N;Q)$ for every supplied lower tensor $Q$.

## 2. Compile a complete scale fiber without expanding its leaves

Write
$$
 C_{M,H}(c)=\{c'\in G_M:c'\equiv c\pmod H\},
 \qquad c\in G_H.
$$
For a supplied lower seed $a$, the complete diagonal packet satisfies
$$
 \boxed{\sum_{c'\in C_{M,H}(c)}D_{c'}(s_H^Ma)
     =(s_H^Ma)\otimes\iota_H^M(T_ca)=F_H^M(D_c(a)).}
$$
To prove the coefficient equality, fix the second argument $y\in G_M$.
As $c'$ runs over the scale fiber, $c'^{-1}y$ runs exactly once over
the lifts of $z=c^{-1}y\bmod H$. Exactly one lies in the canonical
section, namely $z$. Their section values therefore sum to $a(z)$.
The corresponding polar packet is
$$
 \sum_{c'\in C_{M,H}(c)}P_{c'}(s_H^Ma,s_H^Mb)
     =F_H^M(P_c(a,b)).
$$

The diagonal packet's actual arithmetic value is
$$
 \boxed{\sum_{c'\in C_{M,H}(c)}r_{M,c',N}(s_H^Ma)
       =\sum_{x^2=c^{-1}N\bmod H}a(x).}
$$
For each canonical $x<H$, the only upper scale whose root equation can
hold is $c_x=Nx^{-2}\bmod M$. It lies in this fiber exactly when
$x^2=c^{-1}N\bmod H$. There are at most four such lower roots, at
most two for $H=4$, and one for $H=2$. A polar packet has value zero.

Thus a complete packet is represented by $(M,H,c,a)$, its coefficient
type and output vector, with a retained evaluator for $a$. It needs
lower root acquisition and at most four seed evaluations, not $M/H$
upper root calls. Full packets need no upper modular inversion merely
to compute this value. All input widths, root work, seed evaluations
and output operations remain charged.

Sections and inclusions compose:
$F_K^MF_H^K=F_H^M$. Repeated paired lifting therefore produces one
complete packet. For example, repeatedly lifting the singleton tensor
at modulus two gives $\delta_1\otimes1$ at modulus $M$, with formal
expansion $\sum_{c\in G_M}D_c(\delta_1)$. Its $M/2$ distinct leaves
do not cancel, but the compiled packet evaluates to one at its single
lower root. Leaf expansion is unnecessary for this example.

## 3. Clipped packets retain the same lower-root bound

Let $C\subseteq C_{M,H}(c)$ be supplied by an exact membership
representation. Define
$$
 R_C^M(a)=\sum_{c'\in C}D_{c'}(s_H^Ma).
$$
For $y\in G_M$, put
$$
 z=c^{-1}y\bmod H\quad(0<z<H),\qquad c_y=yz^{-1}\bmod M.
$$
The same unique-section argument proves the exact rank-one coefficient
description
$$
 R_C^M(a)=(s_H^Ma)\otimes g_{C,a},
 \qquad g_{C,a}(y)=a(z)[c_y\in C].
$$
Its value is
$$
 \boxed{K_M(N;R_C^M(a))=
   \sum_{x^2=c^{-1}N\bmod H}
       a(x)[Nx^{-2}\bmod M\in C].}
$$
This is at most four lower-root candidates followed by upper modular
inversions and membership tests. A canonical scale interval
$C=C_{M,H}(c)\cap[\ell,u)$ is one simple polynomial-time membership
representation. An arbitrary succinct description is not assumed to
have a cheap membership test; its actual cost is part of the bound.
The clipped polar packet still has value zero, term by term.

This class has useful exact closure operations. Applying $F_K^M$ to
a lower clipped packet replaces its scale set by the full preimage
under reduction $G_M\to G_K$. Generator-wise canonical lifting instead
keeps just the canonical representatives of that scale set. In both
cases the seed becomes the same section from its original base modulus
$H$, so the lower-root formula remains valid. A membership circuit can
retain reductions and canonical-range tests without listing their
accepted scales. Its nodes and evaluation work are charged. Linear
combinations of packets retain their distinct coefficient/output vectors.

Clipping is therefore not, by itself, a new difficult inverse counter.
However, the compact root-value formula does not automatically acquire
the functional coordinates or generating function of $g_{C,a}$ on the
whole upper domain. Those are different tasks.

## 4. The exact correction for extending both operands by zero

Let $H\mid K$ and $M=2K$. Consider a complete packet at modulus $K$,
and let $U=s_K^M\otimes s_K^M$. Let $L$ denote generator-wise lifting
of its root rows, using the canonical odd scale representatives $c'<K$.
Put
$$
 C=\{c'<K:c'\equiv c\pmod H\},\qquad a_0=s_H^Ka.
$$
By Section 3, $L$ of the lower packet is the clipped upper packet
$R_C^M(a)$. Its second factor is $a(z)[c_y<K]$.
By contrast, $U$ of the lower packet has second factor $a(z)[y<K]$.
These are generally different coefficient functions.

Translation $y\mapsto y+K$ fixes $z$ and sends $c_y$ to $c_y+K$
modulo $M$. Both half-interval indicators flip. Their difference is
therefore $K$-periodic. On the canonical lower half define
$$
 e_a(y)=a(z)[c_y\ge K],\qquad
 z=c^{-1}y\bmod H,\quad c_y=yz^{-1}\bmod(2K),\quad 0<y<K.
$$
The resulting exact coefficient correction is
$$
 \boxed{U\bigl(F_H^K(D_c(a))\bigr)
       =R_C^M(a)+F_K^M(a_0\otimes e_a).}
$$
For polar packets it is
$$
 U\bigl(F_H^K(P_c(a,b))\bigr)
   =L\bigl(F_H^K(P_c(a,b))\bigr)
      +F_K^M(a_0\otimes e_b+b_0\otimes e_a).
$$
The first term has the clipped packet root value already acquired;
the correction is an actual lower inverse-kernel tensor. Neither its
mask nor its correlation with the first operand may be discarded.

For a lower clipped set $C_0\subseteq C_{K,H}(c)$, the same calculation
works with
$$
                  e_{C_0,a}(y)=a(z)[c_y\in C_0+K].
$$
Indeed the lower packet's target value uses
$[c_y\bmod K\in C_0]$, while the canonical upper lift uses
$[c_y\in C_0]$. Their difference on $y<K$ is the displayed shifted
membership test. Thus the correction retains the whole original scale
predicate; no independent choice of its factors is introduced.

Here is a more explicit acquisition interface. Choose $0<c<H$ and
write the integer
$$
             t=(y-cz)/H,
$$
which can be negative. Then
$$
 c_y=c+H\bigl(tz^{-1}\bmod(2K/H)\bigr).
$$
The complete-packet carry condition is therefore
$[tz^{-1}\bmod(2K/H)\ge K/H]$. The residue $z$ varies with $y$;
this is an exact variable-inverse carry predicate, not a fixed-slope
interval identity.

For the single-scale case $H=K$, it simplifies further. The lower
scale $c$ is fixed, $y=cz\bmod K$, and
$$
 e_a(y)=a(z)[(cz\bmod2K)\ge K].
$$
This is the fixed-scale image of $a$ multiplied by one explicit
modular carry mask. Even here, its generating function is a product
or intersection of predicates, not automatically one mask in the
current raw feature language. For genuine packets $H<K$, the shared
acquisition problem is the displayed correlated carry mask. Pointwise
evaluation is polynomial in the supplied widths; acquiring its whole
functional coordinates or fingerprint needs a separate construction.

## 5. Completing an entire shared tensor basis

The identities give a concrete finite completion procedure, rather than
only a statement about one scalar answer. The following package makes
its required closure explicit.

At a lower modulus $K$, retain a finite function space $W$, coordinates
in one shared basis, and an exact coefficient certificate for every
ordered basis tensor in $W\otimes W$. Represent those certificates by
root generators or the compiled packets above. Retain their seeds,
scales, output coefficients and packet membership descriptions.
Require that every lower operand, including section seeds and scale
companions, and every lower carry correction needed when lifting these
certificates have acquired coordinates in $W$.
This is a finite list of explicit linear image/coordinate checks. It
does not mean that a lower scalar answer supplies a coefficient proof.

Then all tensors on the upper space
$$
                       E=s_K^MW+\iota_K^MW
$$
have exact certificates, constructed using the same lower table.
This sum is direct: if $s(a)=\iota(b)$, restriction to the upper half
gives $b=0$, and then $a=0$. Thus $\dim E=2\dim W$.

An arbitrary previously acquired space $E_0$ need not lie in this
canonical completion when $W$ is only
$\mathrm{res}\,\ker(q|_{E_0+qE_0})$. For a function with half
restrictions $f_0,f_1$, the exact decomposition is
$$
                     f=s(f_0+f_1)+\iota(f_1).
$$
The old restricted-kernel space contains $f_0+f_1$, but need not
contain $f_1$. Acquiring both canonical half restrictions can therefore
introduce additional lower directions. The earlier nonincrease theorem
used the actual retained preimages and the full restricted kernel; it
does not automatically bound growth of this larger canonical completion.
All additional restriction, section-closure, seed and companion
directions count in the acquisition increments $a_t$.

The certificate construction is:

1. For a pure section tensor $s(a)\otimes s(b)$, take the retained lower
   certificate of $a\otimes b$, apply $U$, and rewrite each generator
   using its canonical root lift and the carry formula of Section 4.
   All resulting carry tensors lie in the same $W\otimes W$. Read their
   coefficient certificates from the retained table and lift them by
   $F$, using the paired-generator or packet identities.
2. A mixed tensor $s(a)\otimes\iota(b)$ is $F(a\otimes b)$ directly.
   For the reverse orientation, add the zero polar row
   $P_1(\iota(b),s(a))$ to put it in this orientation.
3. A low-by-low tensor has the two-polar certificate in Section 1.

These operations cover the entire upper tensor basis, so every requested
output is transported by linearity. Projected and carry subproblems
refer to one lower coefficient table; they are not independent recursive
branches. A returned top root constant is acquired from its actual
root or compiled packet rule. An $F$ node may instead reuse the already
certified lower contraction. Lower constants are never substituted for
unpaired top constants.

This is a constructive closure theorem for the stated finite package.
There is an unconditional finite completion: take $W$ to be the full
lower function space. In its singleton basis,
$$
                  \delta_x\otimes\delta_y=D_{yx^{-1}}(\delta_x),
$$
so every coefficient certificate exists explicitly, and all carry
functions are in $W$. This fallback has dimension $K/2$ and can require
exponential work in $\log K$; it is not the intended compact algorithm.

For a smaller supplied family, the concrete next task is to acquire
the listed carry images and a complete shared coefficient table without
growing to that full space. The preceding norm/rank accounting controls
its costs only after those actual acquisitions are retained. It does
not prove that the small family is closed under these new carry maps.

## 6. Costs, sharing and the remaining question

Three sizes must be kept distinct: the number of stored packet/linear
nodes, the size of a fully expanded root-row expression, and the cost
of acquiring/evaluating the stored nodes. Complete packet contraction
and clipped packet contraction are now explicit algorithms; they do
not pay for expanded scale leaves. Membership, seed evaluation and
root precision remain charged. A seed or membership function given by
a large expression is not free merely because it has a name.

Given a lower table with $A$ explicit certificate incidences and
acquired carry coordinates in dimension $d$, one may share those
incidences and form all upper corrections with ordinary polynomial
binary linear algebra in $A,d$ and the number of output coordinates.
Materialized provenance, cached node values and repeated reductions
are included. This is a bound in the acquired package size, not a proof
that its size is polynomial in the input bit length. Across widths,
new carry images, scales, section seeds and certificate nodes must all
enter the cumulative acquisition ledger.

The positive compiled class therefore includes arbitrary chains of
complete lifts and canonical scale clipping, with the exact lower-root
readout above. It also supplies an explicit shared-basis completion
rule once its carry images are acquired. The unresolved operation is
the acquisition and closure of those correlated carry coefficients
under the two-section lift, together with the total size of the shared
certificate table. No general inverse-kernel evaluator or expected
factorization bound follows from packet readability alone.

[HalfturnPolarCompletion](halfturn-polar-completion-formalization.md)
formalizes the local bilinear identities, actual tensor map $s\otimes
\iota$, and finite coefficient-certificate transport under explicit
section and action hypotheses. The modular packet compiler, clipping
formula, carry correction and recursive package construction in this
note are ordinary proofs. No numerical call accompanies this note.
