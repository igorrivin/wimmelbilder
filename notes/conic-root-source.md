# A complete private-root source for positive quadratic atoms

The public parameter of a positive quadratic can be sampled together
with a private square root in polynomial expected work. Unlike assigning
an arbitrary known square root to a manufactured value, the construction
retains every root in the conditional fiber. It changes the distribution
of public squares and does not by itself construct a common-ideal atom
family or improve the complete factoring bound.

The existing [Cayley feedback core](../formalization/Wimmelbilder/CayleyFeedback.lean)
concerns powering identities over a field. The source here instead uses
an explicit bijection over a finite composite ring and its complete
conditional root fibers.

## 1. The actual source and its inverse

Let $N=pq$ for distinct odd primes, with $\gcd(N,6)=1$ as after the
stated preprocessing. Write $R=\mathbb Z/N\mathbb Z$ and
$U=R^\times$. The inverse of two is public. For uniform $t\in U$,
compute privately

$$
       h=(t+t^{-1})/2,\qquad v=(t-t^{-1})/2.
$$

Expose $v$ and retain $h$. The identities are

$$
       h+v=t,\qquad h-v=t^{-1},\qquad h^2=v^2+1.
$$

Conversely, every pair $(h,v)\in R^2$ satisfying $h^2-v^2=1$
gives a unit $t=h+v$ with inverse $h-v$. Substitution into the displayed
formulas recovers the same pair. This is a bijection between $U$ and
the full affine conic, including its nonunit $h$ coordinates.

Consequently, for any fixed public $v$, the map from its parameter
fiber to

$$
                         \{h\in R:h^2=v^2+1\}
$$

is a bijection. Uniform $t$ therefore gives a uniform private root
conditional on $v$. No roots modulo an unknown factor are computed.
The crucial identity $(h+v)(h-v)=1$ proves that no possible root is
discarded by a separate parameter-unit condition.

If $h$ is a unit, this fiber has exactly four elements and is a coset
of $K_N=\{z\in U:z^2=1\}$. Unit status depends only on $v$, because
$h$ is a unit exactly when $v^2+1$ is a unit. Thus discarding a nonunit
$h$ fiber does not favor one root inside a surviving fiber. For this
semiprime, its gcd with $N$ also depends only on $v$.

Choose the canonical integer lift $\widetilde v\in[0,N)$ and form

$$
                H_v(T)=(T+\widetilde v)^2+1\in\mathbb Z[T].
$$

This monic quadratic is strictly positive on the real line, has
discriminant $-4$, and satisfies $H_v(0)\equiv h^2\pmod N$.
Its coefficients have $O(\log N)$ bits. Constructing it, including
the square of $\widetilde v$, is paid polynomial work.

## 2. Exact success probabilities and actual bit cost

For $r\in\{p,q\}$, let $a_r$ be the number of solutions of
$t^2=-1$ in $\mathbb F_r^\times$. Thus $a_r=0$ for $r\equiv3$
modulo four and $a_r=2$ for $r\equiv1$ modulo four. These quantities
are for analysis; the algorithm does not know $p,q$ or compute them.
Since $h=0$ modulo $r$ exactly when $t^2=-1$ modulo $r$, uniform
unit parameters have the exact probabilities

$$
 P_{\rm root}=
     \left(1-\frac{a_p}{p-1}\right)
     \left(1-\frac{a_q}{q-1}\right),\qquad
 P_{\rm retry}=\frac{a_pa_q}{(p-1)(q-1)},
$$

$$
 P_{\rm factor}=
     \frac{a_p}{p-1}\left(1-\frac{a_q}{q-1}\right)
       +\left(1-\frac{a_p}{p-1}\right)\frac{a_q}{q-1}.
$$

Here a root output means $h$ is a unit; a retry means $h=0$ in $R$;
otherwise $\gcd(h,N)$ is a proper factor. Since $p,q\ge5$,
$P_{\rm root}\ge1/4$ and $P_{\rm retry}\le1/4$.

There is no unit-sampling oracle in the implementation. In each raw
trial, sample an exact uniform integer $t\in\{1,\ldots,N-1\}$ by
fair-bit interval rejection. Compute $g=\gcd(t,N)$ and return it if
proper. Otherwise compute $t^{-1}$ by extended Euclid, then $h,v$.
Return a proper $\gcd(h,N)$ if found, output $(v,h)$ if that gcd is
one, and retry if it is $N$.

The raw-trial root-output probability is exactly

$$
       \frac{(p-1-a_p)(q-1-a_q)}{N-1},
$$

and its retry probability is exactly $a_pa_q/(N-1)$. Every other raw
outcome is a proper factor. Thus a trial returns a root or factor with
probability $1-a_pa_q/(N-1)$, bounded below by $3/4$ here.
The expected number of raw trials is its reciprocal, not an uncharged
rejection step.

Every modular integer has $n=\mathrm{bitlength}(N)$ bits. Range
generation has constant expected repetitions, and gcd, inversion,
addition, multiplication and coefficient construction have polynomial
bit cost. A conservative padded Euclidean implementation uses
$O(n^3)$ bit work per raw trial, so the complete root-or-factor source
has expected $O(n^3)$ work for every fixed admitted $N$. The renewal
bound charges actual unsuccessful trials and does not require the
trial duration to be independent of its outcome.

The private computation must expose only $v$, the public square,
and the specified success or factor outcome. Pad the bounded gcd,
inverse and arithmetic routines to a public polynomial schedule, and
erase $t$ and temporary inverse data after saving $h$. This prevents
an extra timing or intermediate-value transcript from revealing a
particular lift. Fair-bit interval retries precede the final uniform
parameter and use independent fresh blocks.

## 3. The retained joint law and its scope

Conditional on a root output, $v$ is uniform on

$$
 \mathcal V_N=\{v\in R:v^2+1\in U^2\},
$$

because each such $v$ has exactly four parameter preimages. Here $U^2$
denotes the squares of units. Conditional on that $v$, all four roots
remain equally likely. The output square $v^2+1$ is generally not
uniform in $U^2$: its mass also reflects how many $v$ have that square.
No earlier uniform-square density estimate may be transplanted to this
new law without checking it.

For independent fresh calls, conditional on their public tuple
$(v_1,\ldots,v_s)$ and root outputs, the saved $h_i$ have the product
of the full square-fiber laws. Public subsequent choices may use all
these offsets, the squares, and fresh public coins. Such choices do
not distinguish private lifts. Public rejection based on this data
also preserves the conditional product fibers, although its total
acceptance work must be charged. A proper-factor exit ends the task;
it is not counted as a failed root proposal.

The source therefore supplies one actual independent seed direction
per successful call for the [shared-root readout](shared-root-quotient-readout.md),
despite the nonuniform public-square distribution. It does not supply
a relation, ideal equality, a unit-rank deficit, or a faster complete
factoring algorithm. Those must be derived for a joint field/atom
construction using these actual quadratic inputs and this actual
source law. Repeated products or quotient rows retain their true
seed-incidence matrix.

The [finite conic core](../formalization/Wimmelbilder/ConicRootSource.lean)
checks the actual coordinates, inverse unit, full conic equivalence,
fixed-offset root-fiber equivalence and cardinality, and fiberwise unit
test over a commutative ring with unit two. Its
[scope note](conic-root-source-formalization.md) leaves the CRT count,
sampling law, padding, bit costs, and joint arithmetic construction
ordinary, as used above.
