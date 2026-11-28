# Checked order of anchored carry endpoints

[AnchoredCarryIntervalOrder.lean](../formalization/Wimmelbilder/AnchoredCarryIntervalOrder.lean)
checks the natural arithmetic core of
[the joined-block interval interface](joined-carry-interval-order.md).
Its endpoint is defined using the actual product quotient,

$$
                  C(q,z,a_0,b)=zb+\lfloor a_0b/q\rfloor.
$$

The eleven reported theorems prove:

1. A supplied low congruence $a_0b\equiv v\pmod q$ with $v<q$
   gives the actual quotient identity
   $q\lfloor a_0b/q\rfloor+v=a_0b$.
2. With $0<q$, $a_0<q$ and $b>0$, that quotient is strictly below $b$.
3. The defined endpoint satisfies $qC+v=(qz+a_0)b$; conversely any
   natural endpoint satisfying this equation equals the defined endpoint.
4. If $b<q$ and $qz+a_0>0$, the endpoint is strictly below the retained
   multiplicand. The guard is derived from the actual equation.
5. If $q\le2z$ and $b'\ge b+2$, the defined endpoint for $b'$ is
   strictly larger than that for $b$, using the quotient bound. In
   particular distinct odd selectors in increasing order have increasing
   endpoints. No assumed ordering of the inverse low-word map is used.
6. For $t>0$, $m\ge2t$ and a leading-one high word
   $z\ge2^{m-t-1}$, one has $2^t\le2z$.
7. The guarded suffix equation $w=C+aB$, $C<a$, $a>0$, is equivalent
   to $C=w\bmod a$ and $B=\lfloor w/a\rfloor$.
8. In any commutative group, the actual map $b\mapsto vb^{-1}$ is
   an involutive equivalence. Its graph is exactly $ab=v$, and its image
   preserves the cardinality of every supplied finite set.

The low congruence is an explicit premise in the natural endpoint
statements. Its dyadic inverse parameterization, the original carry-path
reconstruction and the group equivalence have their stated respective
roles; the module does not assume the desired full endpoint equation as
its entire result. The right endpoint in the monotonicity lemma is even
allowed an arbitrary nonnegative product quotient, so the actual inverse
residue specialization is covered.

Binary-search construction and its bit cost, the interval/count/unrank
application, exact weighted inverse-rectangle contraction, and the
identity-minor separator-rank bound remain ordinary proofs in the note.
No general suffix closure or polynomial factorization runtime is checked.
The group equivalence does not itself count an intersection of a factor
interval and an inverse-image interval.

The target and unchanged registered umbrella passed session 24185, exit
status zero, with eleven standard-or-subset axiom reports and no warnings.
Dependencies were already cached. Drafts 89349 and 10947 exposed only
elaboration/proof-script issues; the final monotonicity proof is a direct
chain of natural inequalities. No numerical experiment or fresh dependency
build ran. Registry changes and the updated umbrella remain separate.

The module is now registered. The updated 197-module umbrella passed
session 90038, exit zero, against the existing checked targets.
Only the umbrella was re-elaborated in that integration check.
