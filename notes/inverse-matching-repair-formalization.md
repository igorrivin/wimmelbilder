# Checked inverse matchings for noninvolutive scales

[`InverseMatchingRepair.lean`](../formalization/Wimmelbilder/InverseMatchingRepair.lean)
checks twelve statements about actual finite sums on three supplied orbit
embeddings. It supports the arithmetic construction in
[the small-order group obstruction](small-order-scale-overlay-obstruction.md).
The scale is not assumed to square to one. Arithmetic orbit placement,
small-atom avoidance, proper query signatures and complexity remain separate
application obligations.

## 1. The functional is an actual sum

For a finite group $G$, embeddings $a,b:G\to X$ and a coefficient function
$Q:X\times X\to\mathbb F_2$, define

$$
 Z_{a,b}(Q)=\sum_{g\in G}
       \bigl(Q(a_g,b_{g^{-1}})+Q(b_{g^{-1}},a_g)\bigr).
$$

For three embeddings the source defines

$$
 Z(Q)=Z_{a,b}(Q)+Z_{a,o}(Q)+Z_{b,o}(Q).
$$

It constructs the corresponding linear map on the actual coefficient
functions. Multiplicities are retained; injectivity and disjointness are
not needed for its algebraic cancellation statements. Those properties are
needed in the arithmetic application to establish the desired target
signature and the support of allowed coordinates.

## 2. Inverse matching cancels arbitrary group scales

For a finite commutative group, actual reindexing by
$g\mapsto\beta^{-1}g$ proves

$$
 \sum_g A(g)B(\beta g^{-1})
       =\sum_g B(g^{-1})A(\beta g).
$$

If a supplied action on $X$ satisfies
$\mathrm{act}(a_g)=a_{\beta g}$ and likewise for $b$, these are the two
oriented sums in the diagonal coefficient row
$Q(x,y)=f(x)f(\mathrm{act}(y))$. Their sum is zero in characteristic two.
The three-pair functional therefore annihilates every such diagonal when
all three embeddings are equivariant. It also annihilates the actual
same-scale polar, obtained by expanding the diagonal of $f+h$ and subtracting
the two individual diagonals.

There is no hypothesis $\beta^2=1$ or a supplied final row-pairing identity.
Commutativity and actual equivariance are retained. The inverse-action
convention in the arithmetic note is obtained by replacing $\beta$ with
$\beta^{-1}$; the statement holds for every group element.

## 3. Margins, symmetry and coarse atoms

Reindexing by inversion gives

$$
 Z_{a,b}(f(x))=\sum_g f(a_g)+\sum_g f(b_g).
$$

In the three-pair sum every orbit marginal appears twice, so all left
margins vanish. Transposition gives all right margins. The source directly
checks cancellation of every ordinary symmetry row $Q(x,y)+Q(y,x)$.

For any possibly noninjective atom map $\alpha:X\to A$, the source proves
that the actual coarse atom diagonal

$$
 [\alpha(x)=s]\,[\alpha(y)=s]
$$

has zero pairing. Thus merging supported point vertices into one atom does
not introduce a diagonal perturbation. It also proves that an entire atom
star $[\alpha(x)=s]w(y)$ vanishes when all three selected orbits avoid $s$.
These are actual function statements, not an assumption that a hypothetical
refined partition has every desired known row.

The finite matrix pushforward and its general pairing identity are ordinary
finite-sum applications. The source does not construct the actual atom
partition or prove that the selected orbits avoid all bounded-size atoms.

## 4. Original query signature

For a supplied original query row, the source derives $Z(Q)=1$ when its
actual oriented crossing tests are one only at $g=1$ in the $a$-to-$b$
matching, and every reverse crossing and hub coefficient is zero. The
arithmetic note proves these tests from the low-domain displacement and
three disjoint orbits. The Lean theorem does not assume the final query
signature, but it does require those concrete edge tests.

Pairing two query witnesses, preserving the count-one promise, transferring
the actual affine assignment, and the all-label ambiguity conclusion are
ordinary applications of these finite identities and the checked general
repair/readout interfaces. Inherited base zeros and orbit acquisition must
be verified for the stated menu. Additional refined range-zero tests or
unlisted valued rows are not covered automatically.

## 5. Validation

The final target and unchanged registered umbrella passed in session
`92490`, exit code 0. All twelve reported statements use only the standard
axioms `propext`, `Classical.choice`, and `Quot.sound`, with no warnings,
fresh dependency builds or numerical observations. The earlier nine-statement
core passed in `72931`; a subsequent draft hit an elaboration heartbeat
limit in a redundant unfolding step. The final source replaced that step
with direct edgewise cancellation and was checked successfully.
Root owns registration and the integrated umbrella check.

Root registered the module and checked the resulting 191-module umbrella
in session `66440`, exit code 0. This integration imported checked target
artifacts; it did not recompile every registered module or run observations.
