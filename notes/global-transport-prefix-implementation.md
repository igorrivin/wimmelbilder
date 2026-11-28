# Literal-coordinate global transport experiment

`code/global_transport_prefix.py` implements the complete $W=0$ menu of
the global transport construction for bounded small inputs. It is an
exact finite coordinate oracle, not the proposed polynomial-width feature
acquisition routine. The module performs no calls on import. At this
source checkpoint it has undergone syntax compilation and independent
static review, without import or invocation. The producer hash is
`5cc67870fe76bbdf373d660fa267e6ed05e622c22a2f8a81e6108cb356a2b644`.

`acquire(N,caps=None)` assumes that $N$ is a product of two distinct odd
primes. It does not factor $N$ or test that promise; the promise supplies
the annular count-one row. Inputs below 15, even inputs and nonintegers
are returned as invalid. Integer cap values are bounded to 64 bits;
the literal implementation rejects a configured width above eight before
constructing its domain. Actual allowed width and point caps are checked
before enumerating odd residues.

The first upper-child cut refines every original dyadic source annulus.
All cofactor-window boundaries survive, including empty windows. The
target atoms partition the total cofactor interval. The scale set contains
the identity and all ratios of odd source/target atom endpoints, with
their inverses. Empty masks remain explicit zero labels. Literal odd-point
evaluation acquires a basis of the original atom space first, then extends
it by every labelled transported atom. Basis functions remain actual
stored masks, and every feature retains its exact coordinates.

Known rows consist of the count-one promise, independently checkable
product-range zeros, and the whole zero differences
$Q+(T_a\otimes T_{a^{-1}})Q$ for all source/target atom rectangles and
every nonidentity selected scale. The roots $x^2=N\bmod2^h$ are scanned
only in this bounded finite oracle. Their basis evaluations supply the
coefficient-diagonal correction. No factor-prefix answer is read from the
inverse graph or from a supplied divisor.

Three nested menus are retained. A uses the original feature span and its
complete symmetric readout, plus the original known rows. B uses the full
transported feature span and its symmetric readout, with the same original
known rows. C adds every transport difference. Necessarily A and B have
the same target relation space and values: intersecting the larger
symmetric space with the original tensor square gives exactly the
original symmetric space. C measures the actual extra transport gain.

Each menu uses all alternating coordinates $i<j$, stored at index $id+j$.
For every known row its scalar is corrected by the actual basis diagonal.
Gaussian reduction scans **all** retained pivots, so its remainder map is
linear. Stopping at the first free leading coordinate would not suffice
when later target remainders are combined. Every diagonal obligation is
reduced, with original-known-row provenance. Dependency elimination then
acquires its full relation basis. The requested upper-child combination
has an answer only if its complete reduced coefficient vector is zero.
Its value and original-row coefficients are retained.

All source geometries, features, basis masks, original row terms and
values, diagonal terms and completed menu certificates remain in the
returned certificate. A resource exit retains the completed acquisition
prefix and all attempted work, with its stage and rejected reservation;
it omits the top-level completed answer. An interrupted local mask or
matrix calculation is not advertised as a completed certificate. An
unexpected internal exception is a fatal diagnostic outcome for controls.

The defaults are eight input bits, 128 odd points, 2,048 feature labels,
128 basis functions, 16,384 tensor bit positions, 20,000 known rows,
100 million selected operations, $10^{14}$ selected bit-work units and
one billion logical payload bits. Geometry scratch, permanent feature and
row records, root/diagonal scans, elimination rows, provenance, retained
target remainders and per-menu scratch have explicit guards and charges.
Logical retention is conservative and cumulative even after local scratch
could be released; it is not Python RSS. Loading, archive serialization,
independent truth-vector verification and replay require separate budgets
in the future driver. No timing or probability claim follows from this
source.
