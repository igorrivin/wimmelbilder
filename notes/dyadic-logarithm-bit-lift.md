# Acquiring the base-three endpoint by binary lifting

This is the ordinary endpoint-acquisition algorithm used by the proposed
boundary catalogue. It does not require an unpriced discrete-log oracle
or an enumeration of the dyadic unit group. No producer or numerical
control is executed here.

Let $K=2^h$, $h\ge3$, and take a canonical odd lift $b<2K$ with
$b\bmod8\in\{1,3\}$. We seek the unique
$\lambda\in[0,K/2)$ satisfying $3^\lambda=b\pmod{2K}$.
Write $m=h+1$ and choose $p=0$ for residue one and $p=1$ for residue
three. Then

$$
 u=b3^{-p}\bmod2^m\equiv1\pmod8,
 \qquad \lambda=p+2k.
$$

The inverse of three can be acquired without another exponentiation:
$(1+q2^m)/3$, with $q=1$ when $m$ is odd and $q=2$ when $m$ is even.
Indeed $2^m\equiv(-1)^m\pmod3$, so this is an integer, its product
with three is one modulo $2^m$, and it lies in $[1,2^m)$.

## The exact bit invariant

For each $j\ge0$ there is an odd natural $v_j$ with

$$
 9^{2^j}=1+2^{j+3}v_j.
$$

The base case is $v_0=1$. Squaring gives
$v_{j+1}=v_j+2^{j+2}v_j^2$, which remains odd. Consequently

$$
 9^{2^j}\equiv1+2^{j+3}\pmod{2^{j+4}},
 \qquad
 z9^{2^j}\equiv z+2^{j+3}\pmod{2^{j+4}}
 \quad(z\text{ odd}).
$$

These are the arithmetic facts that make a digit choice possible: the
multiplier preserves all previous bits and toggles the next bit of every
odd current value.

Start with $k=0$, $v=1$, $w=9\bmod2^m$. At iteration
$j=0,\ldots,h-3$, retain

$$
 v=9^k\bmod2^m,\quad 0\le k<2^j,\quad
 v\equiv u\pmod{2^{j+3}},\quad w=9^{2^j}\bmod2^m.
$$

Compare bit $j+3$ of $v$ and $u$. If they differ, set
$k\leftarrow k+2^j$ and $v\leftarrow vw\bmod2^m$; otherwise leave
both unchanged. Then square $w$ modulo $2^m$. The displayed congruence
proves the invariant at the next precision. After the last iteration,
$v=u$ modulo $2^m$ and $k<2^{h-2}$. The returned
$\lambda=p+2k$ is in the required range. Future lifting powers leave
all already fixed bits unchanged, so the same induction gives uniqueness.
At $h=3$ there is exactly one base-nine bit; no separate search is needed.

Verify $3^\lambda\bmod2K=b$ directly before adopting the descriptor.
The chosen-bit prefix and current states suffice; an archive of every
full-width intermediate is unnecessary for this algorithm. Any actual
certificate format must still retain enough information for its declared
replay contract.

There are $O(h)$ modular products and squarings on $O(h)$-bit integers,
one parity-removal multiplication, and a final binary modular-power
verification. A conservative schoolbook bound is $O(h^3)$ bit work and
$O(h)$ live arithmetic bits apart from the input, output and retained
certificate. Reading, comparison, cap/failure and certificate work is
charged by the implementing wrapper. This endpoint acquisition does not
prove that the resulting features localize a prefix or gain a tensor
relation.

`DyadicLogBitLift` checks the exact odd-coefficient induction and its two
next-bit congruences. The complete loop invariant, inverse-of-three
formula, endpoint conversion, uniqueness and complexity above remain
ordinary proofs; they are not hidden in a supplied logarithm premise.
