# Checked cofactor selection and progression children

[ProgressionCofactorChildren.lean](../formalization/Wimmelbilder/ProgressionCofactorChildren.lean)
checks actual finite cofactor selection, grid evaluation and child-product
transfer. The elementary selection uses no subresultant theorem. It reuses
[ProgressionPrefixBlocks.lean](../formalization/Wimmelbilder/ProgressionPrefixBlocks.lean)
and its exact progression product

$$
P_{r,D}(k)=\prod_{j<k}(r+Dj),\qquad Q_k(a)=P_{a,1}(k).
$$

For a finite index set $S$, supplied values $v_i$ and labels $\alpha_i$,
the module defines the actual cofactor moments

$$
C_i=\prod_{j\in S\setminus\{i\}}v_j,\qquad
U=\sum_{i\in S}C_i,\qquad W=\sum_{i\in S}\alpha_iC_i.
$$

For a commutative ring, a unit $u$, and natural $d$, it also defines
the actual evaluated grid product

$$
G_{a,u,d}(z)=\prod_{s<d}\bigl(z-(a+s)u^{-1}\bigr).
$$

Both definitions expand the displayed finite products and sums, without
assuming their final values or an acquired root. Eight statements establish:

1. In any commutative semiring, if $i_0\in S$ and $v_{i_0}=0$, then
   $(U,W)=(C_{i_0},\alpha_{i_0}C_{i_0})$. Every other cofactor contains
   the actual zero factor. This identity allows additional zeros.
2. In a nontrivial commutative semiring with no zero divisors, if this
   is the only zero among the supplied values, then $U\ne0$ and
   $W=\alpha_{i_0}U$. The selected cofactor is proved nonzero from
   its actual remaining factors.
3. The exact scaled evaluation

   $$
   u^dG_{a,u,d}(z)=(-1)^dQ_d(a-uz).
   $$

4. Consequently $G_{a,u,d}(z)=0$ if and only if $Q_d(a-uz)=0$.
   Only the explicit units $u$ and $-1$ are cancelled, so this
   statement is valid even in a ring with zero divisors.
5. When the value of $u$ is the natural scalar $d$, the actual root
   labels satisfy

   $$
   (a+s)u^{-1}=-j\quad\Longleftrightarrow\quad a+(s+dj)=0.
   $$

6. In a nontrivial commutative ring with no zero divisors,

   $$
   Q_d(a-dz)=0\ \land\ Q_m(z)=0
   \quad\Longrightarrow\quad Q_{dm}(a)=0.
   $$

   The proof extracts actual zero-factor witnesses $s<d$ and $j<m$,
   proves $s+dj<dm$, and identifies that factor of the parent product.
   It does not assume the final parent-zero conclusion.
7. Its contrapositive gives
   $Q_{dm}(a)\ne0\Rightarrow
   Q_d(a-dz)\ne0\ \lor\ Q_m(z)\ne0$.
8. Combining this with the scaled grid identity gives
   $Q_{dm}(a)\ne0\Rightarrow
   G_{a,u,d}(z)\ne0\ \lor\ Q_m(z)\ne0$ when $u=d$.

The last three statements apply to the prime-field component where
the parent rectangle is nonzero. They are not asserted directly over
the composite ring $\mathbb Z/(pq)\mathbb Z$, which has zero divisors.
Empty products and zero lengths are included in the finite statements.

The ordinary descent applies the cofactor moments to
$\alpha_s=(a+s)/d$ and $v_s=Q_m(\alpha_s)$. It separately proves the
unique-zero hypothesis in one prime component, performs the public
gcd/unit check on $U$, and uses $z=W/U$ only in the unit branch. The
finite selection theorem identifies its root in that component;
the grid identities and the nonzero-parent theorem then supply the
child transfer in the other component.

The short-progression simplicity, CRT case split, proper-gcd conclusion,
tail selection and complete tree-size bound remain ordinary. In
particular, the module does not acquire the cofactor moments or assume
their acquisition to be cheap. No oracle, polynomial-time algorithm
or expected-cost conclusion is supplied.

The six grid/child statements passed the pinned target and unchanged
registered umbrella in session `87278`, before the elementary cofactor
statements and filename update. That first draft needed only an explicit
implication in its final nonzero corollary; no hypothesis or arithmetic
statement changed. The target used cached dependencies, including the
finite zero-product lemma. No numerical observation or fresh dependency
build was performed.

The final renamed module with all eight statements and the unchanged
registered umbrella passed in session `37928`, with eight standard or
subset axiom reports and no warnings. The cofactor extension passed on
its first check and required no additional imports.

The final source and mathematical scope passed independent review. After
registration, the umbrella importing all 213 proof modules passed in
session `20353`, using the already checked target artifact.
