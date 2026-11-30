# A full-fiber conic unit source with a zero square kernel

There is a polynomial expected-work source for one norm-one global unit
in a one-real cubic, together with a complete private square-root fiber
of its modular image. It uses no auxiliary integer factorization. For
the actual odd-parameter cubic below, however, the unit is never a
square in its number field. Its one-row global-square kernel is
therefore identically zero. This identifies the exact outcome of this
source; it gives neither a complete factoring improvement nor a bound
on other modular readouts or earlier factor exits.

## 1. The actual source and its retained roots

Let $N=pq$ with distinct odd primes. Trial division through three
returns a factor or leaves $p,q\ge5$. In each raw trial draw $t$
uniformly from $1,\ldots,N-1$. A proper $\gcd(t,N)$ is a factor
exit. Otherwise compute, privately,

$$
 h=(t+t^{-1})/2,\qquad v=(t-t^{-1})/2\pmod N.
$$

Test $\gcd(h,N)$. Return a proper factor, restart if this gcd is
$N$, and continue if it is one. Publish $v$ and the unit square
$R=v^2+1$, retaining $h$ privately. The identities

$$
 h^2-v^2=1,\qquad t=h+v,\qquad t^{-1}=h-v
$$

give a bijection between unit parameters and all points of the affine
conic. In particular, for every fixed admitted public $v$, each of
the four roots $h^2=v^2+1$ has exactly one parameter preimage. The
unit test is constant on this fiber. Thus the retained root is
uniform on its complete four-element fiber, conditional on the full
public output. The parameter and inverse data are not published;
bounded modular routines can be padded to a public polynomial schedule.

The exact counting and implementation are those of the
[conic root source](conic-root-source.md). Explicitly, put
$a_\ell=\#\{t\in\mathbb F_\ell^\times:t^2=-1\}\in\{0,2\}$.
A raw trial outputs a root with probability

$$
 \frac{(p-1-a_p)(q-1-a_q)}{N-1}
$$

and retries with probability $a_pa_q/(N-1)$. Every other outcome
is a proper factor. The retry probability is at most $1/4$, so
complete root-or-factor acquisition has polynomial expected bit work,
including failed proposals. Conditional on a root output, $v$ is
uniform on the eligible conic-image set, since each eligible value
has four preimages. Fresh failed trials do not change the final
conditional fiber law.

Now compute publicly

$$
 a\equiv-\frac{v(v^2+2)}{v^2+1}\pmod N,
 \qquad 1\le a<2N,\qquad a\text{ odd}.
$$

This lift is acquired directly: take the residue in $[0,N)$ and
add $N$ exactly when it is even. The denominator is $R$, already a
unit. The coefficient $a$ and the following field data depend only
on $v$, so publishing them preserves the complete private root fiber.

## 2. The cubic, unit, inverse and common map

Set

$$
 f_a(X)=X^3+aX^2+2X+a,\qquad
 K=\mathbb Q(\alpha),\qquad f_a(\alpha)=0.
$$

Its reduction modulo two is $X^3+X^2+1$, which has no root in
$\mathbb F_2$ and is irreducible. Thus $K$ is a cubic field.
Its discriminant is

$$
 \mathrm{Disc}(f_a)=-4a^4+13a^2-32
       =-\frac{(8a^2-13)^2+343}{16}<0.
$$

Consequently the field has one real embedding. The chosen residue
for $a$ gives $f_a(v)=0\pmod N$, so evaluation defines the public
ring map

$$
 \psi:\mathbb Z[\alpha]\longrightarrow\mathbb Z/N\mathbb Z,
 \qquad \psi(\alpha)=v.
$$

For $\eta=\alpha^2+1$, the literal polynomial identity

$$
 (X^2+1)(X^2+aX+1)-Xf_a(X)=1
$$

gives the inverse $\eta^{-1}=\alpha^2+a\alpha+1$ in the same
order. In particular $\eta$ is a global unit and its specialization
is precisely $R=h^2$. No discriminant or derivative inverse is used
by this map.

The equation for $\alpha$ also gives

$$
 \alpha(\eta+1)+a\eta=0,
 \qquad
 \eta^3+(1-a^2)\eta^2-\eta-1=0.
$$

The latter follows by squaring the former and substituting
$\alpha^2=\eta-1$. The element $\eta$ is not rational: otherwise
$\alpha$ would satisfy a quadratic equation over $\mathbb Q$.
The displayed monic cubic is therefore its minimal polynomial, and
$\mathrm N_{K/\mathbb Q}(\eta)=1$. Also $\eta\ne1$, since that
would force $\alpha=0$ while $a\ne0$.

All coefficients and modular residues have $O(n)$ bits, where
$n=\mathrm{bitlength}(N)$. The field has fixed degree. In addition
to the charged conic trials, the lift, cubic, inverse and map require
only polynomial bit work. This source has one nontrivial norm-one
unit and one independent retained seed direction; a one-real cubic's
norm-one unit group has rank one.

## 3. Odd parameter forces a nonsquare

Suppose that $\beta^2=\eta$ for some $\beta\in K$. Since
$\eta$ is integral, $\beta$ is integral. Its norm is $1$ or $-1$;
replacing $\beta$ by $-\beta$ if necessary makes its norm $1$,
because the field degree is odd. Also $\beta$ is nonrational, so
its characteristic polynomial has the form

$$
 X^3-tX^2+sX-1,\qquad t,s\in\mathbb Z.
$$

The elementary symmetric identities for the squares of its three
conjugates give

$$
 t^2-2s=a^2-1,\qquad s^2-2t=-1.
$$

Indeed these are the trace and the second coefficient of the
minimal polynomial of $\eta$ found above. Since $a$ is odd, the
first equality makes $t$ even. The second then implies
$s^2\equiv3\pmod4$, impossible for an integer square.

Thus $\eta\notin K^{\times2}$ for every output field. The actual
binary square kernel on the supplied row is exactly

$$
 \{e\in\mathbb F_2:\eta^e\in K^{\times2}\}=\{0\}.
$$

The conic sampler's private-root law is intact; the failure is the
absence of an algebraic square relation in this family. Inverses,
powers or copied rows of this one unit do not create an additional
independent seed direction. The statement does not exclude proper
gcd exits, other public modular square certificates, or a different
joint field and unit source. It does not transfer any existing
shared-field probability law to the conic distribution.

## 4. The finite Lean proof

[CubicConicUnitParity.lean](../formalization/Wimmelbilder/CubicConicUnitParity.lean)
checks the following five statements.

| Theorem | Exact checked scope |
|---|---|
| `cubic_conic_unit_inverse_identity` | The literal inverse identity in any commutative ring. |
| `cubic_conic_eta_equation` | The equation for $`\eta=x^2+1`$ derived from the original cubic root equation by polynomial factorization. |
| `cubic_conic_squared_root_traces` | Both elementary symmetric identities for the squares of three actual ring elements. |
| `cubic_conic_trace_pair_even` | The two displayed integer trace equations imply $`a`$ is even. |
| `cubic_conic_discriminant_negative` | The fraction-free sum-of-squares identity and negativity of the literal quartic expression in an ordered ring. |

In particular, the first and third statements do not assume the
identities they establish. The trace theorem takes actual integer
equations as premises and derives evenness; it does not assume the
desired parity or a nonsquare conclusion.

The conic source and its probability law, irreducibility, the cubic
discriminant formula, integrality of a hypothetical root, and the
interpretation of its coefficients as integer traces and norm are
ordinary proofs above. Together with the finite identities they give
the field-square conclusion. The Lean module alone does not assert a
number-field square test, a source probability or an expected-work
theorem.

The first target-only pinned check exited zero, without warnings or
repairs, and reported five theorem axiom sets. They contain only
subsets of `propext`, `Classical.choice`, and `Quot.sound`.
Source SHA-256:
`6c06e3c48925502f6eab2281488e513b4980bab04ff6873227fc1902fd22b838`.
Saved-log SHA-256:
`069f9837deb593757c23a6781d1f62af6fa56cb8979cd6ec395a5646eeb2981a`.
There are no custom axioms or placeholders. Independent review checked
the actual source against that successful log. No dependency build or
numerical experiment was required.

The integrated 353-module umbrella also passed, with all nine dependency
pins verified and already compiled targets reused. No numerical
observation was run.
