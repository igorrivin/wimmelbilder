# Checked dependency constraints for labelled Gram forms

The source [LabelledGramDescent.lean](../formalization/Wimmelbilder/LabelledGramDescent.lean)
formalizes an actual bilinear descent criterion. It uses only the cached
`Mathlib.LinearAlgebra.Span.Basic` dependency. No numerical observation,
feature acquisition or experiment is part of the check.

## Exact checked statement

Let R be a commutative ring, L the module of labels, U the actual feature
module and X the value module. Let E:L→U be a surjective linear map and
B:L→L→X an actual bilinear map satisfying B(x,y)=B(y,x). The source
constructs and proves unique a bilinear map D:U→U→X satisfying

$$
                         D(Ex,Ey)=B(x,y)
$$

if and only if

$$
                   Ek=0\quad\Longrightarrow\quad B(k,x)=0
                   \quad\text{for every }x.
$$

The forward direction follows from bilinearity of D. In the reverse
direction, the dependency condition first makes B constant on each
evaluation fiber in its first coordinate; symmetry supplies the second
coordinate. The construction chooses arbitrary preimages of elements of
U. It then derives both linearity laws from fiber invariance. A linear
section is neither supplied nor assumed. The descended form is symmetric,
and surjectivity proves uniqueness on all of U.

The source also proves the finite-check interface without assuming that
either supplied list is independent. If generators e_i span L and
dependencies d_j span ker E, then the full annihilation condition is
equivalent to the generator-level checks

$$
                           B(d_j,e_i)=0
                           \quad\text{for all }j,i.
$$

Two span inductions establish sufficiency. Necessity follows because
every d_j actually belongs to ker E. The index types in Lean are general;
for finite supplied lists this is exactly a finite family of equations.
The declarations do not obtain those lists or their spanning certificates
from an oracle.

## Application and boundary

For the sparse transport compiler, take L=F₂^I and let E send a label
vector to its linear combination of the actual supplied masks. U is
their full span, so E is surjective by construction. A symmetric matrix
G defines the labelled bilinear form B. With canonical label generators,
the checked dependency constraints become

$$
                         \sum_i (d_j)_i G_{i\ell}=0.
$$

Thus dependencies cannot be ignored or replaced by an assumption that
distinct labels are independent. Conversely these constraints suffice
for a symmetric labelled form to be well defined on the actual feature
space. This is the descent step of the ordinary
[dependency Gram compiler](transport-dependency-gram-compiler.md).

Prescribed root diagonals, valued source rows and transport-difference
equations are additional constraints on G. Their arithmetic validity,
the finite matrix representation, Gaussian elimination and the claim
that a particular menu completely determines a target remain outside
this module. In particular a formal solution or homogeneous witness need
not be realized by another modular inverse graph. The source proves no
useful dependence, support gain, expected cost or factoring result.

The arbitrary-preimage construction is a proof of existence, not the
runtime representation of the compiler. Acquiring faithful common
coordinates, dependency certificates, root values and provenance still
requires its own charged procedure. If coordinates are sampled, the
application retains its separately stated joint-faithfulness condition.

## Check record

The module prints axiom reports for twelve statements: right-kernel
annihilation, first-fiber invariance, two-fiber congruence, the spanning
generator test, the dependency-generator test, representative evaluation,
descent evaluation, descended symmetry, necessity, uniqueness, the full
descent equivalence and its generator-level equivalence. The parent owns
registry and umbrella edits. The final target plus the existing registered
umbrella passed in session 67920, exit 0. All twelve reports use only
standard axioms (`propext`, `Classical.choice`, `Quot.sound`); none uses
`sorryAx`. No fresh dependency build or numerical observation ran.
The module was subsequently registered. The 166-module umbrella passed
in session `77488`, reusing the checked target object. Independent review
passed the statements, construction and stated application boundary.
