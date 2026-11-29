# Few exceptional exponents force a central common shift

The [two-supported source](two-supported-exponent-source.md) acquires
the pattern $b\mathbf1+\kappa_1e_1+\kappa_2e_2$. Before evaluating
its full positivity interval, one can restrict its common shift in
the natural range $0\le b\le s+1$. The restriction below is uniform
in the exceptional exponents and in the positive integer lifts.
It applies to nonnegative completions, including those with real zeros.

## 1. Statement

Let $h\ge1$, $s\ge5h+6$, and let $C_1,\ldots,C_s$ be distinct
positive integers with $C_i\ge s$. Put

$$
                         k_i(Y)=Y^2+C_iY-1.
$$

Choose a set $I$ of exactly $s-h$ common slots. Suppose an integral
monic polynomial $F$ of degree $2s+2$, with constant term one,
satisfies

$$
                  F\equiv Y^{2b}\pmod{k_i}\quad(i\in I),
                  \qquad 0\le b\le s+1,
$$

and is nonnegative on the whole real line. The other slots may
carry any integral unit-power remainders; the proof makes no
assumption about their exponents. Then

$$
                         s-h-2<2b<s+h+4.
$$

There are at most $h+3$ integer values of $b$ in this open interval.
The theorem does not claim that any of those values is admissible.

In particular, for two exceptional slots and $s\ge16$,

$$
                              s-4<2b<s+6,
$$

leaving at most five common shifts. This applies to every
$(\kappa_1,\kappa_2)$, including signed values. It does not restrict
shifts outside $[0,s+1]$ or sign-changing completions whose smaller
components might still qualify.

## 2. Excluding the lower shifts

Suppose $2b\le s-h-2$, and put

$$
                           G=\prod_{i\in I}k_i.
$$

The quadratics are distinct and irreducible over the rationals, hence
pairwise coprime there. Their monicity and the actual congruences
give an integer quotient

$$
                         F=Y^{2b}+GQ,
                         \qquad \deg Q=2h+2,
$$

where $Q$ is monic. This is literal polynomial division; it does
not assume an efficient interpolation oracle or pairwise comaximal
integer ideals.

At each integer point $x_i=-C_i$, for $i\in I$,

$$
                    k_j(x_i)=C_i(C_i-C_j)-1.
$$

The own factor equals $-1$. The other factors have magnitude at
least $C_i-1$ and change sign according to the order of $C_i,C_j$.
Consequently the nonzero integers $G(x_i)$ alternate in sign when
the common slots are ordered by their coefficients. Bernoulli's
inequality gives

$$
 \begin{split}
 |G(x_i)|
 &\ge(C_i-1)^{s-h-1}\\
 &\ge C_i^{s-h-2}(C_i-s+h+1)\\
 &\ge(h+1)C_i^{s-h-2}>C_i^{2b}.
 \end{split}
$$

Here $h\ge1$ supplies the strict inequality. All exponents in this
calculation are nonnegative under $s\ge5h+6$.

If the integer $Q(x_i)$ had the strict opposite sign from $G(x_i)$,
its magnitude would be at least one and the displayed bound would
give $F(x_i)<0$. Therefore $Q(x_i)$ has the same weak sign as
$G(x_i)$, with zero permitted. Each of the $s-h-1$ closed intervals
between neighboring test points contains a zero of $Q$. A single
zero can belong to at most two such intervals. Thus

$$
                            s-h-1\le2(2h+2)=4h+4.
$$

This contradicts $s\ge5h+6$. Notice that the argument required
only nonnegativity of $F$; zeros of the completed polynomial do
not remove the contradiction.

## 3. Excluding the upper shifts

Use the reciprocal polynomial

$$
                         F^\#(Y)=Y^{2s+2}F(-1/Y).
$$

It is integral and monic with constant term one. It is nonnegative
for nonzero real $Y$, and its value at zero is one. At a root $y$
of $k_i$, the number $-1/y$ is the other root of that same
quadratic. In a common slot,

$$
                     F^\#(y)=y^{2(s+1-b)}.
$$

Thus the new common shift is $b'=s+1-b$. If $2b\ge s+h+4$,
then $0\le2b'\le s-h-2$, contrary to Section 2. This proves
the upper inequality.

The reciprocal is used only for the impossibility argument. It
changes the modular evaluation point from one to minus one and
is not asserted to preserve the source's chosen congruence class.

## 4. What the restriction changes in the paid search

For the two-supported source, $w_j\ge6N$, $a,T\ge1$, and
$b_j=aw_j+1\ge6N+1$. Hence
$C_i\ge C_1=aBT\ge(6N+1)^{s-2}\ge s$ for $s\ge3$.
In the part of the search
with $0\le b\le s+1$, the whole nonnegative-family test therefore
needs at most

$$
                              5(2E_*+1)^2
$$

labeled triples when $|\kappa_1|,|\kappa_2|\le E_*$ and $s\ge16$.
If the separate cap $|b|\le E_*$ is also imposed, intersect the
five candidates with that cap. Retaining zero or equal exceptional
increments causes no problem; the theorem still uses the specified
two exceptional slots.

This improves the explicit candidate count and narrows the
admission theorem to central patterns. It supplies no probability
that a central interval is nonempty or meets the completion
congruence. The [critical-component search](critical-component-completion.md)
must still inspect its other prescribed triples: a sign-changing
critical completion can have an eligible smaller field even when
nonnegativity is impossible. The same guard applies to any other
component-selection rule outside the whole nonnegative target.

All statements in this note are ordinary algebraic and real-variable
proofs. They do not assert a new Lean theorem, a source rate, or a
complete factoring bound.

For the actual clustered two-supported source, the later
[nonnegative exclusion](two-supported-nonnegative-obstruction.md)
is stronger: the entire natural shift range is empty for $s\ge12$.
The generic sparse-pattern theorem above remains valid for its broader
coefficient hypotheses; its five-candidate bound is no longer an open
admission target for that particular source.
