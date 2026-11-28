# Checked arithmetic for the boundary carry pool

`formalization/Wimmelbilder/BoundaryCarryPool.lean` checks the actual
scale construction and integer quotient bands used in
[the boundary-directed pool](boundary-directed-carry-pool.md). It imports
the existing arithmetic environment; it does not modify a producer,
experiment, or published theorem.

The first three declarations define

$$
 c_0=2\left\lfloor\frac{K+a-1}{2a}\right\rfloor+1
$$

and prove that it is odd, that $K\le c_0a<K+2a$ for $a>0$, and that
it is the least odd natural $c$ satisfying $K\le ca$. The division
formula itself is checked, including exact-divisibility cases; no
abstract odd-ceiling oracle is supplied.

`boundary_odd_ceiling_admissible` uses the explicit geometric assumptions
$3\le a\le r$, $r+2\le2a$, and $r^2<K$ to prove all the defining
pool inequalities for this constructed scale:

$$
 c_0<K,\qquad c_0(a-2)<K\le c_0a,\qquad c_0r<2K.
$$

The next four declarations prove the exact quotient zero or one on odd
$x\le r$, its carry bit, the constructed-scale specialization, and
equality of this local pattern for any two admissible scales. The oddness
of $a$ and $x$ is explicit where it is needed to infer $x\le a-2$ below
the boundary. No conclusion concerns values outside the stated range.

The last two declarations use actual integer inequalities, not supplied
parity annotations. Every admissible scale has quotient exactly two
when $2a\le x$ and $2x\le3r$, and quotient exactly three when
$3a\le x\le2r$. These outside-band statements do not require $x$ to
be odd. The inclusive upper endpoints are justified by $cr<2K$.

The arithmetic application to the upper-child schedule, interval pool
endpoints/cardinality, uniform rank sampling, guarded orbit descriptors,
outside witness existence and the resulting function-span obstruction
remain ordinary proofs. In particular the module does not claim a
probability law for useful gain, global support, a tensor value, or an
expected runtime. The ordinary note's uniform sampler ranges over an
explicit nonempty odd interval, not an unacquired conditioning event.

The final pinned target and then-current umbrella check passed in session
49871 with exit status zero. All ten printed declarations use only the
standard axioms `propext`, `Classical.choice` and `Quot.sound` as needed;
there were no warnings. An earlier product-bound proof needed an explicit
nonnegativity fact for the Euclidean remainder. The first eight statements
then passed in session 71871, before the two requested outside-band
statements were added and checked in the final run. No statement was
weakened, no fresh dependency build was performed, and no numerical
observation was executed. After registration with `AlignedPrefixKernel`,
the 160-module umbrella passed session 14660 with exit zero. That check
re-elaborated only the umbrella against the checked cached proof objects.
