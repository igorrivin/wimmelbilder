# The zero-exponent boundary helper family is irreducible

The degree boundary in the
[prime-helper component selector](prime-helper-component-selector.md)
does not yield reducible completions for its actual positive source.
Every integer parameter is excluded by the following argument. The
conditional component-helper rank theorem and finite factor/remainder
identities remain valid, but this family's reducible-model admission
event is empty.

This proof is ordinary mathematics. It uses actual integer evaluations,
coefficient sign variations and the prescribed seed resultants. It
does not rely on an experiment or a new Lean claim.

## 1. Family and the actual two-factor identity

Let $k\ge1$, $s=2k$, $h=3k$, and $N\ge5$. Choose distinct positive
integers $\ell_1,\ldots,\ell_h$ and put

$$
 a_j=N\ell_j,\qquad
 B(Y)=Y\prod_{j=1}^h(Y+a_j).
$$

Choose integers $C_i\ge2$ coprime to $N$, and define

$$
 k_i(Y)=Y^2+C_iY-1,\qquad
 H(Y)=\prod_{i=1}^{2k}k_i(Y),\qquad
 F_t(Y)=1+B(Y)H(Y)(Y+t).
$$

The $C_i$ need not be distinct: $H$ has $2k$ positive real roots
counted with multiplicity, which is the count used below. The helper
centers, including zero, are separated by at least five. Also
$C_i\ne a_j$ for every $i,j$.

We prove that **$F_t$ is irreducible over $\mathbb Q$ for every
integer $t$**, without requiring its modular-root congruence.

Suppose otherwise. Every monic irreducible integer factor $f$ takes
values $\pm1$ at the nodes $0,-a_1,\ldots,-a_h$, because $F_t$
takes value one there. The difference of two integer inputs divides
the difference of their factor values. Since their distance exceeds
two, all these values of $f$ have the same sign $\epsilon$.
Successive monic division therefore gives

$$
                  f=\epsilon+BU,
                  \qquad U\in\mathbb Z[Y]\text{ monic}.
$$

In particular every factor has degree at least $3k+1$. Since
$\deg F_t=7k+2<3(3k+1)$, reducibility means exactly two
irreducible factors, counted with multiplicity. Their signs agree
because their product at a helper node is one. Thus

$$
 F_t=(\epsilon+BU)(\epsilon+BV),\qquad
 \epsilon\in\{1,-1\},\qquad
 \deg U+\deg V=k,
$$

with $U,V$ monic integer polynomials. Canceling $B$ gives the
literal identity

$$
                  H(Y)(Y+t)=\epsilon(U+V)+BUV.
$$

Write $v(P)$ for coefficient sign variations after zero coefficients
are removed. Multiplication by $Y+a$, $a>0$, cannot increase this
count; multiplication by $Y$ only shifts it. Changing only the
lowest $q$ coefficients adds at most $q$ variations. These elementary
facts are proved in the linked selector note. Descartes' rule gives

$$
                              v(H)\ge2k.
$$

## 2. A parameter outside the helper centers is impossible

The additional exact value $F_t(-t)=1$ implies that each of its two
factors also has value $\pm1$ at $-t$.

Suppose $t\notin\{0,a_1,\ldots,a_h\}$. Then $B(-t)$ is a
nonzero integer of absolute value greater than two. Indeed all its
integer factors have absolute value at least one, and two helper
nodes separated by at least five force one of their distances from
$-t$ to be at least three.

Since

$$
               \epsilon+B(-t)U(-t)\in\{1,-1\},
$$

the only possible difference from $\epsilon$ is zero. Hence
$U(-t)=0$, and similarly $V(-t)=0$. Both quotients are therefore
nonconstant. Write

$$
                 U=(Y+t)U_1,\qquad V=(Y+t)V_1
$$

with integral monic $U_1,V_1$. Necessarily $k\ge2$. Dividing
the factor identity by $Y+t$ gives

$$
                  H=\epsilon(U_1+V_1)+B(Y+t)U_1V_1.
$$

The polynomial $(Y+t)U_1V_1$ has degree $k-1$, so its variation
count is at most $k-1$, regardless of the sign of $t$.
Multiplication by $B$ cannot increase it. The added polynomial
has degree at most $k-2$ and changes at most $k-1$ low
coefficients. Thus $v(H)\le2k-2$, contradicting the positive-root count.
This uses a degree bound, not a claim about multiplying an arbitrary
polynomial by a signed linear factor.

## 3. A positive helper-center parameter is impossible

Now let $t\in\{0,a_1,\ldots,a_h\}$, and write
$B=(Y+t)B_1$. Evaluating the factor identity at $-t$ shows that
$U+V$ is divisible by $Y+t$. Thus the integer polynomial

$$
                   W=\frac{U+V}{Y+t}
$$

satisfies

$$
                            H=B_1UV+\epsilon W.
$$

All factors of $B_1$ have nonnegative centers. If both $U,V$
are nonconstant, $\deg W\le k-2$. The two terms in this identity then
give $v(H)\le k+(k-1)<2k$, a contradiction.

After exchanging the factors, the only remaining case is

$$
               U=1,\quad\deg V=k,\quad V(-t)=-1,
               \quad W=\frac{V+1}{Y+t},\quad\deg W=k-1.
$$

Suppose $t>0$. Then $t\ge5$. If $v(V)=k$, all $k+1$
coefficients of the monic degree-$k$ polynomial $V$ are nonzero
and alternate in sign. All their contributions to $V(-t)$ have
the same sign, giving

$$
                            |V(-t)|\ge t^k>1,
$$

contrary to $V(-t)=-1$. Hence $v(V)\le k-1$. Multiplication
by $B_1$ cannot increase variations, and adding $\epsilon W$
changes at most $k$ low coefficients. The same identity again gives
$v(H)\le2k-1$, contradicting the positive-root count.

## 4. The last parameter forces a nonunit seed resultant

It remains to consider $t=0$ in the constant-quotient case.
Here

$$
 B_1=B/Y=\prod_{j=1}^h(Y+a_j),\qquad V(0)=-1,
 \qquad W=(V+1)/Y.
$$

The preceding variation bounds force $v(V)=k$. Consequently $k$ is odd
and the linear coefficient $V_1=[Y]V$ is positive. Taking the
constant coefficient in $H=B_1V+\epsilon W$, using $H(0)=1$, gives

$$
              1=-B_1(0)+\epsilon V_1,
              \qquad\epsilon V_1=1+B_1(0)>0.
$$

It follows that $\epsilon=1$. The supposed factorization of $F_0$
therefore contains the actual factor

$$
                                f=1+B.
$$

Choose any seed quadratic $q(Y)=Y^2+CY-1$. Its positive root
$y$ has $B(y)>0$, so $f(y)>1$. Its negative root $z$ satisfies

$$
                              -C-1/2<z<-C.
$$

Since the integers $C,a_j$ are different, every
$|z+a_j|>1/2$. Separation of the centers by at least five means
at most one of these distances is less than $5/2$. Consequently

$$
 |B(z)|=|z|\prod_j|z+a_j|
       >2\cdot\frac12\left(\frac52\right)^{h-1}
       \ge\frac{25}{4}>2,
$$

where $h=3k\ge3$. Thus $|f(z)|\ge|B(z)|-1>1$, and

$$
                    |\mathrm{Res}(f,q)|=|f(y)f(z)|>1.
$$

But $F_0\equiv1\pmod q$, so $\mathrm{Res}(F_0,q)=1$.
Resultant multiplicativity over the actual monic integer factors
forces every factor resultant, including $\mathrm{Res}(f,q)$,
to be $\pm1$. This is the final contradiction.

## 5. Consequence and precise scope

All integer parameters have been excluded, including every signed
lift satisfying the modular-root congruence. Thus the reducible
boundary family at $h=3s/2$ has zero admission probability under
every source supported on the stated input conditions. This is
stronger than an upper bound on the density of a modular filter.

The [component helper-rank theorem](prime-helper-relation-acquisition.md)
and the checked [factor/remainder core](prime-helper-selector-formalization.md)
remain valid implications. This argument shows that their reducible
boundary input is never produced by this particular $P=1$ family.
It does not exclude useful relations acquired directly in an
irreducible completion, different helper counts below the boundary,
nonconstant integral seed interpolants, or modified helper geometry.
Early proper-factor exits are also separate from the empty
reducible-model event. No unconditional factoring-time bound is
inferred.
