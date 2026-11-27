# Conditional annihilators and controlled coefficient feedback

**Working mathematical manuscript.** This draft develops reductions and experiments toward probabilistic semiprime factorization. It does not establish a polynomial-time algorithm. Statements marked **Lean-checked** have corresponding proofs in the repository; other proofs below are ordinary mathematical arguments.

## 1. Parameters and the missing theorem

Let `N = pq`, where `p` and `q` are distinct odd primes, and let `n = bitlength(N)`. We consider public computations using `N` and auxiliary parameters. Known factors of constructed experimental inputs are used only to certify inputs or diagnose outcomes.

Two routes are studied. The first constructs integers whose prime support covers a residual multiplicative order. The second lets coefficients of a polynomial quotient determine the next quotient to acquire. Each route reduces the main question to an explicit quantitative premise: sufficient support coverage, or sufficiently short paths to a separating state.

An algorithm with expected time polynomial in `n` would require both a polynomial cost for an attempt and an inverse-polynomial success probability, or a suitable progress theorem. Efficient arithmetic by itself supplies only the first part.

## 2. Geometric differences and support saturation

### Proposition 1: geometric support — Lean-checked

Let `b >= 2` and `m >= 2`. For a prime `r`, the following are equivalent:

1. `r` divides `b^j-b^i` for some `0 <= i < j <= m`;
2. `r | b`, or `r | b^k-1` for some `1 <= k <= m`.

Indeed,

$$
 b^j-b^i=b^i(b^{j-i}-1).
$$

A prime dividing this product divides `b` or the second factor. Conversely, the difference between indices zero and `k` supplies `b^k-1`, and the difference between indices one and two supplies the prime divisors of `b`.

Thus a quadratic family of differences has the same prime support as `m+1` source integers. Their total represented bit length is `O(m^2 log b)`. This is a support identity, not a claim that quadratic pair readout has disappeared in every application.

### Proposition 2: saturation — Lean-checked

For positive integers `a,S`, if

$$
 a<2^n,\qquad
 \forall r\text{ prime},\quad r\mid a\Longrightarrow r\mid S,
$$

then `a | S^n`.

For every prime divisor `r` of `a`, its multiplicity in `a` is at most `n`, because `r >= 2`. Its multiplicity in `S^n` is at least `n`. Comparison of all prime multiplicities proves divisibility. The case `a=1` is included.

### Proposition 3: residual support — Lean-checked

Let `a,S > 0` and `a < 2^n`, and let `E` be an arbitrary natural number. It is enough to require

$$
 \forall r\text{ prime},\quad
 r\mid\frac{a}{\gcd(a,E)}\Longrightarrow r\mid S.
$$

Then

$$
                         a\mid ES^n.
$$

The residual is positive and at most `a`, so Proposition 2 applies to it. Multiply its resulting divisibility by `gcd(a,E) | E`.

The source condition must be acquired without being given `a` or its factorization. The propositions establish the consequence of coverage; they do not supply coverage for arbitrary inputs.

## 3. Streaming the exponent

### Proposition 4: monoid identity and annihilation — Lean-checked

In any monoid, define

$$
 x_0=u^E,\qquad x_{j+1}=x_j^S.
$$

Then `x_j = u^(E S^j)`. Under Proposition 3's hypotheses and `u^a=1`, the `n`th stream value is one. No commutativity or exact-order hypothesis is required.

The natural-residue implementation reduces modulo `N` at every step. Lean proves its equality to modular powering with exponent `E S^j` for every natural modulus, including its degenerate cases. Numerical evaluations use efficient native modular powering; these evaluations are distinct from the general kernel-checked identity.

If `s = bitlength(S)`, binary powering charges `O(n s + bitlength(E))` modular multiplications for a full stream. Each multiplication also has its own bit cost at modulus size `n`. Avoiding storage of the final exponent saves space but does not eliminate this arithmetic. For geometric support at fixed base, the support-size bound is `O(m^2)`, yielding `O(n m^2)` modular-multiplication work for the powering portion. Source compilation and gcd readout are additional.

For the odd semiprime setting, testing `gcd(x_j-1,N)` permits an early proper divisor. At a global identity one may run the usual halving readout on the known annihilator. An earlier global halving miss remains a miss for later multiples: the intrinsic two-adic depths of the two component orders do not change. This early-stop argument is an ordinary proof here, not yet a Lean theorem.

## 4. An exact bound for fixed sources

Fix `S` independently of a fresh uniformly sampled `u` in `{1,...,N-1}`, and suppose source construction has not already produced a factor. Put

$$
 F=(N-1)S^n,\qquad
 H_\ell=\frac{\ell-1}{\gcd(\ell-1,F)}\quad(\ell=p,q).
$$

Conditional on `u` being a unit, its final component images are independent and uniform in cyclic groups of sizes `H_p,H_q`. Every earlier local identity persists to the final exponent, because the stream exponents form a divisibility chain. Therefore a factor from an intermediate identity or from halving after a global identity requires at least one final component identity. Consequently,

$$
 \Pr(\text{stream success}\mid u\text{ unit})
 \le \eta=H_p^{-1}+H_q^{-1}-(H_pH_q)^{-1}.
$$

The probability of an initial nonunit is exactly

$$
 \nu=\frac{p+q-2}{N-1}.
$$

Hence raw success is at most `nu+(1-nu)eta`. This is an upper bound, since a global identity need not yield a factor. The argument is an ordinary proof here. It does not apply unchanged to `S=S(u)` selected from the same sample.

On the two constructed large inputs, the three measured recipes leave this bound between `2^(-1018)` and `2^(-2040)`. This is a limitation of those input/recipe combinations, not of all structured sources or all probabilistic methods.

## 5. Coefficient-dependent control

For a unit `c` and a small numerical degree `L`, acquire

$$
 f_c(T)=(1+T)^N-1-T^N\pmod{T^L-c}.
$$

A basic feedback action selects two unit coefficients and replaces `c` by `c(f_i/f_j)^L`. A broader control set also permits exponent one. At even `L`, the basic action preserves the Jacobi character of `c`; a ratio of coefficients with opposite characters, raised to exponent one, reverses it. A character change certifies departure from that class, not successful separation of the two prime components.

For the canonical transport used in rectangular coefficient readout, let positive integers `r,s` define the dimensions and let `u,v` be commuting units. The weights are

$$
 w_k=u^{\lfloor k/r\rfloor}v^{\lfloor(N-k)/s\rfloor}.
$$

**Lean-checked recurrence.** For `k<N`,

$$
 w_{k+1}=w_k
 (\text{if }r\mid k+1\text{ then }u\text{ else }1)
 (\text{if }s\mid N-k\text{ then }v^{-1}\text{ else }1).
$$

With one initial power and a cached inverse, transport takes at most two boundary multiplications per step. Acquiring the quotient, computing the lift, multiplying coefficients by weights, and reading minors remain separately charged.

### Proposition 5: controlled success — Lean-checked

Consider a deterministic transition map on states, with a finite set of available actions at each state, and a predicate identifying success. At each nonsuccessful step choose freshly and uniformly from the available actions. If every set has at most `B >= 1` actions and a successful word of length at most `d` is available from the current state, then

$$
                          \Pr(\text{success within }d)\ge B^{-d}.
$$

Proof follows a successful branch by induction. Its probability is bounded below by `1/B` at each step; the probabilities of all other branches are nonnegative. Empty action sets at unsuccessful states have success probability zero and cannot satisfy the reachability premise. The Lean development also proves that the recursively defined rational probability lies between zero and one.

The state can contain both local components and the action can be shared. Thus the proposition does not require independence of their trajectories. With at most 60 actions and a separating word of length at most two, the checked numerical consequence is `1/3600`.

The missing arithmetic theorem is reachability with suitable quantitative bounds. If `B` is polynomial in `n` and `d` is bounded, or if `B` is constant and `d=O(log n)`, then the displayed conditional probability is inverse polynomial. Neither parameter regime is established for arbitrary semiprimes here. A theorem covering only an inverse-polynomial fraction of initial states would also suffice when combined with that fraction and the control bound.

## 6. Experiments and next proof obligations

The historical full-size order experiment ran twelve complete streams, with six separately represented final-exponent checks. The largest exponent had 4,743,933 bits. Stream times ranged from approximately 0.11 to 14.57 seconds. All twelve streams missed.

The coefficient experiment acquired 42 distinct new quotients at numerical degrees 6, 12, and 24, after sharing identical queries. Sixteen trajectories of three readouts and both additional degree-24 acquisitions missed. At 4096 bits, native quotient-power observations were approximately 0.231 seconds at degree 6, 0.918 seconds at degree 12, and 1.854 seconds for the single degree-24 observation. These are measured costs on one system, not asymptotic evidence for a success rate.

The portable code retains constructed fixtures and historical results, and distinguishes its own replay checks from those historical measurements. In particular, its explicit minor enumeration has the same tested mathematical family but does not inherit historical timings of a different readout implementation.

The two concrete next proof obligations are:

1. a source-generation theorem giving sufficient residual-support coverage at acceptable probability and bit cost;
2. a coefficient-control theorem providing short separating paths for enough initial states.

The existing Lean results state exactly how either premise would be used. They leave those premises visible.

## 7. Focused-sprint extension: sample-selected relations

The newer [relation-completion note](../notes/sprint-relations.md) proves a conditional reduction that does not assume a uniform distribution after selecting a relation. If a procedure returns a verified positive relation `u^M=1` on a fraction `tau` of uniform unit samples, multiplying `M` by `(B!)^n` produces a full-group annihilator on probability at least `tau-2n/B`. A fresh readout then supplies the stated factorization probability. The exponent and its construction are fully charged.

An [accepted-relation batch](../notes/sprint-sources.md) reduces the necessary small-prime cutoff at the cost of collecting logarithmically many accepted relations. The scalar relations must still be acquired efficiently with a proved inverse-polynomial probability; the reduction does not construct that acquisition procedure. The deterministic completion and finite-coordinate probability lemmas are now included in Lean. The full reduction, sampling implementation, and total expected bit complexity are not yet a single formalized theorem.
