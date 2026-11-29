# Adding the completion ratio does not create a canonical relation

The canonical normalized source also supplies the integral unit
$G(\alpha)/L_0(\alpha)$. If $G\ne L_0$, this unit and all the
original seed and helper units are independent modulo torsion.
If $G=L_0$, the added unit is literally one. Thus the completion
factor does not supply a missing seed relation in this source.

This is an ordinary extension of the
[canonical independence proof](normalized-seed-relation-rank.md).
The only new analytic step is an embedding near the completion
factor for every canonical value of its parameter. No numerical
root computation or experiment is used.

## 1. The actual additional unit and its image

Use the [canonical source](normalized-helper-ratio-source.md):
$N=pq\ge15$ is odd, $s\ge1$, $h\ge0$, and

$$
 \begin{gathered}
 L_0=Y+N,\qquad L_j=Y+N(2j+1),\qquad
 J=\prod_{j=1}^hL_j,\\
 k_i=Y^2+C_iY-1,\qquad H=\prod_{i=1}^s k_i,\qquad
 G=Y+t,\\
 F=2+L_0^2JHG,\qquad d=2s+h+3.
 \end{gathered}
$$

The $C_i$ are the canonical positive even lifts, with gaps at
least four. The parameter $t$ is odd, $0<t<2N$, and

$$
                1+t\equiv-2\left(\prod_iR_i\right)^{-1}
                         \pmod N.
$$

The source acquires the irreducible field
$K=\mathbb Q(\alpha)$, $F(\alpha)=0$, the order specialization
$\alpha\mapsto1\pmod N$, and the original units

$$
 U_i=\frac{k_i(\alpha)}{L_0(\alpha)^2},
 \qquad W_j=\frac{L_j(\alpha)}{L_0(\alpha)}.
$$

Put $D_G=(t-N)/2$ and $A_G=L_0JH$. Then
$G-L_0=2D_G$ and $F=2+L_0GA_G$.
The existing literal unit compiler gives

$$
 V_G=1-D_GGA_G,\qquad V_G^{-1}=1+D_GL_0A_G
                          \quad\text{in }\mathbb Z[\alpha],
$$

with

$$
                 V_G(\alpha)=\frac{G(\alpha)}{L_0(\alpha)}.
$$

These polynomials have degree at most $d-1$ and polynomial
coefficient bit length in the supplied source. Its modular image is

$$
                     V_G(\alpha)\longmapsto1+t
                              \equiv-\frac{2}{\prod_iR_i}.
$$

This image is not generally one, and it is not a new independently
saved square-root direction. When $t=N$, $D_G=0$ and $V_G=1$
as a polynomial.

The source product identity gives exactly

$$
       \left(\prod_iU_i\right)\left(\prod_jW_j\right)V_G
                    =-\frac{2}{L_0(\alpha)^d}.
$$

It does not identify that product with one or with torsion.
The independence proof below resolves the relation question
without treating this identity as a supplied annihilator.

## 2. An embedding near every distinct completion factor

Assume $t\ne N$. The completion center is distinct from the
reference center and every helper center: $t<2N$, whereas
the latter are at least $3N$. Distinct odd linear centers
are separated by at least two.

First suppose $t\ge7$. On the closed complex disk
$|z+t|\le1/2$, parity gives $|z+C_i|\ge1/2$, and hence

$$
 |k_i(z)|\ge |z|\,|z+C_i|-1
       \ge\frac{t-1/2}{2}-1\ge\frac94.
$$

Every other linear factor has magnitude at least $3/2$.
On the boundary, writing $P=F-2=L_0^2JHG$,

$$
                  |P(z)|
                    \ge\frac12\left(\frac32\right)^2\frac94
                    =\frac{81}{32}>2.
$$

The unused factors only increase this lower bound. The only
zero of $P$ in the disk is the simple zero of $G$.
Rouché's theorem therefore gives one zero $\alpha_G$ of $F$
in the open disk. At it, every other atom has magnitude
strictly greater than $3/2$.

For the remaining $t\in\{1,3,5\}$, use radius
$\varepsilon=1/16$. The following bounds hold on the entire
closed disk, not just its boundary. If $C_i>t$, put
$\delta=C_i-t\ge1$. Expanding at $-t$ gives

$$
 \begin{aligned}
 |k_i(z)|
 &\ge t\delta+1-\varepsilon(t+\delta)-\varepsilon^2\\
 &\ge2-2\varepsilon-\varepsilon^2>\frac32.
 \end{aligned}
$$

The second inequality follows since the preceding expression
is increasing separately in $t,\delta\ge1$.
If $C_i<t$, put $e=t-C_i\ge1$. Then $t\ge3$, and

$$
 \begin{aligned}
 |k_i(z)|
 &\ge te-1-\varepsilon(t+e)-\varepsilon^2\\
 &\ge2-4\varepsilon-\varepsilon^2>\frac32.
 \end{aligned}
$$

Here the expression is increasing in $t\ge3,e\ge1$.
Equality $C_i=t$ is impossible by parity.
The reference factor has magnitude at least
$N-t-\varepsilon\ge10-\varepsilon$, and every helper factor
has magnitude greater than $3/2$. Thus on the circle

$$
              |P(z)|>
                 \varepsilon(10-\varepsilon)^2\frac32>2.
$$

Again $G$ is the only zero of $P$ in the disk, so Rouché
gives an embedding $\alpha_G$ with every other atom of
magnitude greater than $3/2$. In both cases the zero is
also real, since the disk and polynomial are invariant
under conjugation and the zero count is one.

## 3. The weighted-extrema proof with the added exponent

Suppose a product of the $s+h+1$ units
$U_i,W_j,V_G$ is torsion. Let its exponents be $u_i,w_j,v$.
For $t\ne N$, all the underlying linear atoms are distinct,
and the raw exponents are

$$
 e_{k_i}=u_i,\qquad e_{L_j}=w_j,\qquad e_G=v,\qquad
 e_{L_0}=-2\sum_i u_i-\sum_jw_j-v.
$$

They still have exact degree balance
$\sum_a\delta_ae_a=0$. Give each raw atom its multiplicity
$m_a$ in $P$ and put $q_a=e_a/m_a$. A nonzero relation has
a positive maximum $q_+$ and a negative minimum $q_-$.
At every embedding, exactly as in the original proof,

$$
 \begin{aligned}
 0&=q_b\log2+
          \sum_{a\ne b}m_a(q_a-q_b)\log|a(\alpha)|,\\
 \sum_{a\ne b}m_a\delta_a(q_a-q_b)&=-dq_b.
 \end{aligned}
$$

The original helper and reference embeddings, and now
Section 2's completion embedding, give

$$
             \frac{\log|a(\alpha_b)|}{\delta_a}
                 >\frac12\log(3/2)>\frac{\log2}{d}
                       \qquad(a\ne b).
$$

The same finite weighted-defect argument excludes either
extremum at every linear atom, including $G$.
For $s=1$ this is already impossible, since both extrema
would have to be the same seed coordinate.

For $s\ge2$, use the original embedding
$\beta_i\in(-C_i-1/2,-C_i)$ at a maximum seed.
All other quadratics have magnitude greater than seven.
At most one distinct linear center has magnitude below one,
and that magnitude is greater than $1/2$.
Let its multiplicity be $m_*$, or zero if it is absent.
For a minimum seed $j$, put $\Delta=q_+-q_->q_+$.
The same row bound is

$$
 0\le q_+\log2-\Delta\log|k_j(\beta_i)|
                                    +m_*\Delta\log2<0.
$$

If $m_*\le1$, the strict bound follows from
$|k_j(\beta_i)|>7>2^{m_*+1}$. If $m_*\ge2$, the
small factor is the reference, $C_i=N-1\ge14$, and
the original bound $|k_j(\beta_i)|>48>16$ suffices.
All original embedding estimates concern $P$ itself and
are unchanged. In this row argument, the old condition
$e_G=0$ was unnecessary: all that is used is
$q_-\le q_G\le q_+$. Its former use was to exclude a
linear extremum at $G$, now supplied by Section 2.

This contradiction proves independence of the enlarged list
for every $t\ne N$.

## 4. Exact scope for further source work

When $t=N$, the original $s+h$ units remain independent
and the extra row is the literal unit one. As a supplied
kernel helper it has zero original-seed incidence, so its
relation contributes no seed direction. Assigning a nonzero
incidence to that same unit would require a separately acquired
public seed-monomial relation; the duplicate representation
does not establish one.

Consequently the completion ratio supplies no new seed-relation
direction on this canonical list, even before asking whether
its modular image has an available saved root. This conclusion
is pointwise under every public retry rule within the stated
canonical family. It does not classify the additional quadratic
atoms in the [complete catalogue](complete-normalized-quadratic-atoms.md),
nor new relations after selection of a
[common component](two-model-common-component.md).

The old finite extrema companion already proves the algebraic
sum implications used here. The new disk bounds, the embedding
at $G$, and this enlarged independence theorem remain ordinary;
no additional Lean theorem or computation is claimed.
