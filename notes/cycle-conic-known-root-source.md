# A paid conic source with public cross-product roots

For any requested $k\ge1$, this construction acquires public unit
squares $R_i$ and unit residues $t_i$ satisfying

$$
t_i^2=R_i(1-R_{i+1})\pmod N,\qquad i\pmod k.
$$

It retains private roots $h_i^2=R_i$ which, conditional on the
complete public transcript, are independent and uniform on all $4^k$
choices. Its expected work is $k\,\mathrm{poly}(n)$, where
$n=\mathrm{bitlength}(N)$. The public roots $t_i$ are acquired during
sampling, rather than extracted afterward from arbitrary supplied
$R_i$.

This is an actual correlated source. It does not yet acquire a useful
square certificate or improve the complete factoring bound.

## 1. Sample each circle independently, with its own retries

Assume $N=pq$ for distinct primes $p,q\ge13$, after trial division
through eleven. For each row independently draw $u$ uniformly modulo
$N$ and require all three residues

$$
u,\qquad 1+u^2,\qquad 1-u^2
$$

to be units. Each gate uses an actual gcd. A proper gcd returns a
factor; otherwise a failed gate rejects this row's proposal.

On the source branch compute privately

$$
h=\frac{2u}{1+u^2},\qquad a=\frac{1-u^2}{1+u^2}.
$$

Both are units and $h^2+a^2=1$. Retain the pair privately until
all rows have completed. Rejected rows do not cause completed rows
to be resampled in the reference source.

At a prime $\ell\ge13$, exactly

$$
\ell-4-\chi_\ell(-1)
$$

residues pass: exclude zero, the two roots of $u^2=1$, and the
$1+\chi_\ell(-1)$ roots of $u^2=-1$. The excluded sets are disjoint.
Thus each row passes with probability at least

$$
(1-5/p)(1-5/q)\ge(8/13)^2.
$$

This pays a constant expected number of proposals per row. In
particular, the acquisition does not pay the product of the $k$ row
probabilities.

To specify the exact source law, use the reference implementation
which rejects every failed unit gate. Returning a proper factor
instead is an additional terminal success; it does not require
conditioning the reference law on avoiding those exits.

## 2. The accepted circle law is exact

The parametrization is a bijection onto the set of circle points
with both coordinates units. Its inverse is

$$
u=\frac{h}{1+a}.
$$

Indeed $(1-a)(1+a)=h^2$ makes $1+a$ a unit, and
$1+u^2=2/(1+a)$ and $1-u^2=2a/(1+a)$ are units too.
Consequently uniform accepted parameters give exactly uniform
unit-coordinate circle points. Independent rows give their product
law.

The row's public square $R=h^2$ is uniform on

$$
\{r\pmod N:r,\ 1-r\text{ are nonzero squares at both primes}\}.
$$

For each eligible $r$, the roots of $r$ and of $1-r$ give exactly
sixteen equally likely circle points.

## 3. Publish cross-products without spending the saved directions

After sampling all rows, publish only

$$
R_i=h_i^2,\qquad t_i=h_i a_{i+1},
$$

with cyclic indexing. The parameters $u_i$ and complementary roots
$a_i$ remain private. The displayed cross-product identities follow
immediately.

Fix the entire returned public tuple $(R_i,t_i)_i$. For an arbitrary
choice of roots $h_i^2=R_i$, define

$$
a_{i+1}=t_i/h_i.
$$

The public identities imply $a_{i+1}^2=1-R_{i+1}$. These are unit
circle points, hence have unique valid parameter preimages. Every
one of the $4^k$ choices has exactly the same proposal mass.
Therefore the retained $h_i$ have the full conditional product-fiber
law, despite publishing the cross-products.

Only these $k$ saved directions are counted. The $a_i$ are not
additional independent private seeds after the $t_i$ have been
published. Every later source or relation choice must preserve the
stated conditional law.

## 4. The two-row variable-constant specialization

For $k=2$, choose any public integer $c$ satisfying

$$
c=-R_1R_2\pmod N.
$$

Then the source already supplies public unit roots of both shifted
images:

$$
t_1^2=R_1+c,\qquad t_2^2=R_2+c\pmod N.
$$

One may additionally impose $c=2\pmod4$ by CRT, since $N$ is odd.
This gives a known prime occurring exactly once in $c$, if an
Eisenstein construction needs it. Selecting such a lift is public
and does not alter any saved root fiber.

This specialization supplies compatibility data for paired
quadratic seed atoms and linear helper atoms with known square
images. It does not make a coordinate of norm $c$ a global unit;
any subsequent unit claims still need explicit integral inverses.

The public identities alone also do not yield a useful seed parity.
For example, the product relation among all cross-products cancels
against their defining private incidences. A useful acquired
algebraic relation must have nonzero incidence in the surviving
$k$ saved directions. Counting atoms or their original $2k$
private coordinates would not establish that.

The next question for this source is whether an acquired common
field or a modular operation supplies such a relation at a paid
rate. Its compatibility and conditional root law are the conclusions
proved here; useful relation acquisition remains open.
