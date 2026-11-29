# Consecutive conic images and cubic unit admission

The one-pair conic source acquires two independent complete private
root fibers, but its public images do not usually admit a monic
constant-unit cubic with the desired modular root. There is an exact
fixed-degree obstruction: under the source's actual accepted-conic
law, the probability of any such cubic is at most

$$
                     \min\left(1,\frac{100}{|S_p||S_q|}\right).
$$

For primes $p,q\ge11$ this is at most $6400/N$, where $N=pq$.
The bound allows the integer lift and every cubic coefficient to be
chosen after seeing the public source value. It does not rule out a
different source that deliberately acquires the exceptional images.

## 1. The exact source and admission event

Let $N=pq$ for distinct primes greater than five. The
[conic source](interleaved-conic-block-source.md) with one pair
publishes $r,r+1$, both unit squares, and retains independent uniform
private roots within their two full four-root fibers. At each prime
$\ell\in\{p,q\}$ its public value is uniform on

$$
 S_\ell=\{r\in\mathbb F_\ell:r,r+1\text{ are nonzero squares}\},
 \qquad |S_\ell|=(\ell-3-\nu_\ell)/4\ge(\ell-5)/4,
$$

where $\nu_\ell$ is the number of square roots of $-1$ in
$\mathbb F_\ell$. The two prime coordinates are independent.
This is the virtual accepted-conic law; proper-factor exits remain
separate from the admission event being bounded.

Choose any integer lift $A\equiv r\pmod N$ and put $B=A+1$.
Consider any monic integer cubic

$$
                  K(Y)=Y^3+aY^2+bY+c,\qquad c\in\{1,-1\},
$$

with

$$
 K(1)\equiv0\pmod N,\qquad
 \mathrm{Res}(K,Y^2+AY-1)=\epsilon_A,\qquad
 \mathrm{Res}(K,Y^2+BY-1)=\epsilon_B,
 \qquad \epsilon_A,\epsilon_B\in\{1,-1\}.
$$

These signed unit-resultant conditions are necessary for the proposed
whole-cubic unit construction. We allow both signs independently;
we do not restrict to the smaller common-parity family obtained from
$Y^bW^v$. Reducible cubics and arbitrary coefficient heights are also
allowed in this necessary event.

## 2. Reduce at the actual modular root

Over either prime field, the modular-root condition gives

$$
               K(Y)=(Y-1)(Y^2+dY-c),\qquad d=a+1.
$$

For $q_C(Y)=Y^2+CY-1$, the second factor has remainder

$$
                         (d-C)Y+(1-c).
$$

The norm of $UY+V$ in this quadratic algebra is
$V^2-CUV-U^2$, and the norm of $Y-1$ is $C$.
Multiplicativity therefore proves the literal residue identity

$$
 \mathrm{Res}(K,q_C)
 =C\left((1-c)^2-C(d-C)(1-c)-(d-C)^2\right).
$$

This calculation is valid even when the quadratic splits or has a
repeated root. It uses its multiplication norm, not a field assumption.

## 3. Constant term one: a fixed quartic

If $c=1$, put $z=d-A$, $e=-\epsilon_A$ and
$f=-\epsilon_B$. The two norm equations become

$$
                         Az^2=e,\qquad (A+1)(z-1)^2=f.
$$

In particular $z$ is nonzero in either prime field. Eliminating
$A=e/z^2$ yields

$$
       z^4-2z^3+(1+e-f)z^2-2ez+e=0.
$$

For each of the four sign pairs, this is a monic quartic over every
prime field. It has at most four roots, each of which determines
at most one public value $A=e/z^2$. Thus there are at most four
allowed public values per sign pair and prime. No factoring of an
integer or root acquisition modulo $N$ is asserted by this counting
argument.

## 4. Constant term minus one: a fixed cubic

If $c=-1$, the norm identity simplifies to

$$
                         \mathrm{Res}(K,q_C)
                              =C(C^2+4-d^2).
$$

Since $A$ and $A+1$ are units, eliminating $d^2$ gives

$$
 A(A+1)(2A+1)=(\epsilon_B-\epsilon_A)A-\epsilon_A.
$$

For each sign pair this is a cubic with leading coefficient two.
It is nonzero over every odd prime field, so it permits at most
three public values there. Requiring the eliminated square $d^2$
to exist can only reduce this set.

For example, when the two signs agree, the condition is
$A(A+1)(2A+1)=-\epsilon_A$. When they are opposite, it factors
as $(2A+1)(A(A+1)-1)=0$ or
$(2A+1)(A(A+1)+1)=0$. None of these conditions is supplied
automatically by the conic equation.

## 5. The actual source probability and its scope

Fixing $c$ and both integer norm signs fixes the same sign case at
both prime coordinates. Independence of the two source coordinates
and their exact uniform laws therefore give the union bound

$$
 \Pr(\text{some qualifying cubic exists})
 \le \frac{4\cdot4^2+4\cdot3^2}{|S_p||S_q|}
 =\frac{100}{|S_p||S_q|}
 \le\frac{1600}{(p-5)(q-5)}.
$$

For $p,q\ge11$, $(p-5)(q-5)\ge N/4$, giving the stated
$6400/N$ bound. The trivial upper bound one always remains available.
Adaptive choices of lift, cubic, signs, or coefficients do not change
the conclusion: every admitted public value belongs to the fixed
union just counted. No uniform law on terminal cubic parameters is
used.

This is an upper bound for one newly acquired conic pair under the
stated law, not a lower bound for all algorithms or a claim about
proper-factor exits. Additional public rejection can concentrate on
the exceptional set only by charging that rejection. Reusing the
same pair does not acquire fresh independent private roots.

The finite cubic menu can still be acquired by the exact integer
polynomial equations. The present calculation shows that such a menu
does not itself provide a polynomial useful-admission rate for this
fresh one-pair source. A source forcing the exceptional images would
need its own acquired construction and full conditional root-fiber
proof. No Lean claim, numerical experiment or complexity improvement
is made in this note.
