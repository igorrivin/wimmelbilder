# Prime coordinates give a polynomial-cost private seed source

For an odd semiprime with distinct prime factors, the private-square
proposal can be restricted to two prime coordinates. Its acceptance
probability is inverse polynomial in the bit length. Both coordinates
are recognized by primality tests, so this source requires no recursive
coordinate factorization. Each accepted seed has exactly one top pair.

The enlarged point construction permits this change: its setup scale
can be chosen independently of the field degree, and its square
cofactors accommodate parents of size comparable to $\sqrt N$.
Shared-field construction remains a separate requirement.

## 1. The actual proposal

First handle even inputs, prime inputs and prime squares by exact
integer arithmetic and primality testing. In the argument below
$N=pq$ with distinct odd primes; the algorithm does not know them.
Put

$$
 n=\mathrm{bitlength}(N),\qquad H=\lfloor\sqrt N/4\rfloor.
$$

Draw $h$ uniformly from $\{1,\ldots,N-1\}$. A nontrivial
$\gcd(h,N)$ is a factor exit. Otherwise release only
$R=h^2\bmod N$, saving $h$ privately, and form

$$
 \Lambda_R=\{(u,v)\in\mathbb Z^2:u-Rv\equiv0\pmod N\}.
$$

Its acquired basis is $(N,0),(R,1)$ and its determinant is $N$.
Exact two-dimensional lattice reduction finds a shortest nonzero
vector in polynomial bit work. Use a deterministic tie rule and
orient the vector so that $v>0$ when possible. Accept only when

$$
 H/2<u,v\le H,\qquad u,v\text{ prime},\qquad u\ne v,
 \qquad \gcd(uv,N)=1.
$$

The primality tests are exact and polynomial. A proper gcd found
while checking the coordinates may be returned as a factor.
All other outcomes restart the whole proposal. No factorization
of a composite coordinate is attempted.

## 2. Counting accepted square images

Let $\mathcal S$ be the primes in $(H/2,H]$ that are units modulo
$N$, and put $S=|\mathcal S|$. This set is used only in the proof;
the program neither enumerates it nor identifies hidden square classes.

The unit group modulo $N$ has four square classes. Indeed each odd
prime field has two classes, and the Chinese remainder isomorphism
gives their product. If the four class populations of $\mathcal S$
are $S_1,\ldots,S_4$, Cauchy--Schwarz gives

$$
              \sum_{i=1}^4 S_i^2\ge S^2/4.
$$

Remove the $S$ diagonal pairs. There remain at least
$S^2/4-S$ ordered pairs of distinct primes $(u,v)$ whose quotient
$u/v$ is a square modulo $N$.

Different such pairs give different residues. If
$u_1v_2\equiv u_2v_1\pmod N$, the difference has absolute value
less than $H^2<N$, so it is zero as an integer. Coprimality of
each prime pair then gives $u_1=u_2$ and $v_1=v_2$.

For a counted pair, $(u,v)$ is the unique shortest vector of
$\Lambda_{u/v}$ up to sign. Its squared Euclidean length is at
most $2H^2<N$. Any independent vector $w$ of no larger length
would give

$$
     0<N\le|\det((u,v),w)|
               \le\|(u,v)\|\,\|w\|\le2H^2<N,
$$

a contradiction. A shorter parallel integer vector is impossible
because $\gcd(u,v)=1$. The actual shortest-vector algorithm therefore
returns this pair with the chosen positive orientation.

Every square unit modulo this semiprime has exactly four roots.
Each counted image thus has four preimages among the actual
$N-1$ equally likely proposals. Consequently

$$
 \Pr(\text{accepted prime-coordinate seed})
       \ge\frac{S^2-4S}{N-1}.
$$

This is a fixed-input statement. It averages the algorithm's
randomness, not the prime factors of $N$.

## 3. An explicit polynomial probability bound

The [Rosser--Schoenfeld prime-counting bounds, Theorem 1 and
Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
imply, for $\log H\ge100$,

$$
                   \pi(H)-\pi(H/2)>\frac{H}{4\log H}.
$$

For example $\log(H/2)\ge(99/100)\log H$, and their upper
bound at $H/2$ is at most
$(103/198)H/\log H$, while their lower bound at $H$ is
$H/\log H$. Removing at most two primes dividing $N$ gives,
for this fixed sufficiently large range,

$$
 S\ge\frac{H}{8\log H}\ge\frac{\sqrt N}{40\log N},
 \qquad S\ge8.
$$

Here $H\ge\sqrt N/5$ once $\sqrt N\ge20$. It follows that

$$
 \boxed{\Pr(\text{accepted seed})
                      \ge\frac1{3200(\log N)^2}.}
$$

One may use the stronger executable threshold $H\ge2^{200}$
in place of the logarithmic condition. Smaller inputs form a
fixed finite range, handled by the separately charged total
fallback; this does not change the asymptotic polynomial claim.
No floating-point logarithm is required by the sampler.

Each trial uses polynomial bit work: sampling, gcd, modular
squaring, exact two-dimensional reduction and two primality tests.
Uniform bounded-integer sampling itself has constant expected
padding overhead. Thus fresh whole trials produce an accepted seed
or a proper factor in polynomial expected work in $n$.
There is no recursion on coordinates of size $\sqrt N$.

## 4. Private fibers and the new top interface

Every acceptance test depends on $h$ only through its released
square $R$. Conditional on all the public data, an accepted
private $h$ is therefore uniform on the full four-element root
fiber of $R$. Fresh accepted seeds retain independent such fibers.
Later public computations, including failed field constructions,
preserve that statement. Reusing a saved root does not supply a
new independent seed.

Each accepted row has exactly

$$
                     R=u/v=h^2\pmod N,
$$

with two known, distinct unit primes. It is one complete saved-seed
pair, with occurrence signs $(1,-1)$.

The [square-cofactor point theorem](square-rational-cofactor-point-source.md)
applies with $M=N^2$, $P_{\min}=\lfloor H/2\rfloor$ and
$P_{\max}=H$. Its common-environment error is
$O(N^{-5/4}(\log N)^3)$, and its primitive-loss guard tends to
zero. The [flexible-scale field construction](flexible-scale-unit-source.md)
supplies the required coefficient source independently of $M$.
These are new source laws, with their own proved costs.

If its two points satisfy
$G(P_1)=-u z_1^2$, $G(P_2)=-v z_2^2$, the global-unit ratio obeys

$$
                  R=(z_2/z_1)^2\psi(\eta).
$$

The corrected saved root is $h z_1/z_2$. It is still uniform
on the full root fiber of the corrected released square.
There are no rational cofactor parity columns in this row.

For example, two such rows in one cubic field with one real
embedding would lie in a torsion-free unit subgroup of rank at
most one. An exact relation with an odd row coefficient would
then give the existing factor readout with probability at least
$1/2$. This implication still requires an acquired common field,
compatible target values, its signature, a common modular map,
and the proved cost of finding them. The independent pair source
does not construct that common field.

The counting, lattice, primality, probability and expected-work
arguments here are ordinary proofs. No complete factoring bound
or Lean complexity theorem is asserted by this note.
