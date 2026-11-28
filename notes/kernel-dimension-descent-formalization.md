# Finite kernel-descent dimension accounting

[KernelDimensionDescent.lean](../formalization/Wimmelbilder/KernelDimensionDescent.lean)
checks the natural-number potential behind the proposed
[half-turn certificate lift](halfturn-root-certificate-lifting.md).
It permits new independent dimensions at each stage and retains all
separate acquisition and evaluation costs. It does not formalize
rank-nullity, construct a kernel basis, or acquire a lower root certificate.

## 1. Actual supplied numerical trace

For a finite trace of $n$ stages, let $d_t$ be the retained dimension
before new acquisition, $a_t$ the number of new independent dimensions,
$r_t$ the removed rank, and $d_{t+1}$ the retained dimension after descent.
The supplied transition is
$$
                  d_{t+1}+r_t=d_t+a_t.
$$
The zero-stage case and zero-rank steps are included. The exact identities
checked in Lean are
$$
 \sum_{t<n}r_t+d_n=d_0+\sum_{t<n}a_t
$$
and
$$
 2\sum_{t<n}r_t d_{t+1}+\sum_{t<n}r_t^2+d_n^2
   =d_0^2+\sum_{t<n}(2d_ta_t+a_t^2).
$$
The one-step square identity follows by expanding
$(d_{t+1}+r_t)^2=(d_t+a_t)^2$; the finite sums are proved by induction.
No probabilistic premise enters these statements.

Write $S_n=d_0+\sum_{t<n}a_t$. The mass identity gives $d_t\le S_t$.
The checked acquisition-credit bound is
$$
 d_0^2+\sum_{t<n}(2d_ta_t+a_t^2)\le S_n^2.
$$
This uses the growing prefix $S_t$, not a bound solely on the final
retained dimension. For any supplied incidence counts
$I_t\le r_t d_{t+1}$, it follows that
$$
             2\sum_{t<n}I_t+\sum_{t<n}r_t^2+d_n^2\le S_n^2.
$$
Thus all newly acquired independent dimensions remain charged even when
later steps remove them.

When $a_t=0$, the module gives the exact two no-acquisition identities.
In particular
$2\sum r_t d_{t+1}=d_0^2-d_n^2-\sum r_t^2$,
with nonnegative differences justified by the additive identity.
If every counted stage has $r_t>0$, the checked count bound is
$n+d_n\le S_n$. Arbitrarily many zero-rank administrative steps are
not counted by that positive-step corollary.

## 2. Acquisition and other work are not erased

For supplied nonnegative charges
$$
                  C_t\le A_t+uI_t,
$$
where $A_t$ contains all work not covered by the stated per-incidence
unit charge, Lean proves
$$
 2\sum_{t<n}C_t+u\left(\sum_{t<n}r_t^2+d_n^2\right)
             \le 2\sum_{t<n}A_t+uS_n^2.
$$
The symbol $A_t$ here is a work charge, distinct from the dimension
increment $a_t$. It must retain descriptor acquisition, functional
coordinates, root-row construction, certificate/provenance reductions,
restrictions and scale actions, root constants, field rebuilds,
repeated operations and final evaluation as appropriate.
The formal statement does not supply a uniform unit cost $u$ for an
implementation or bound that separate sum.

This is a finite joint-size accounting result. It supplies no expected
dimension law, no independence assumption and no substitution of products
of marginal means for a mixed work moment.

## 3. Closure-only descent

The additional checked numerical implication is
$$
 d_{t+1}+r_t=d_t+a_t,\quad a_t\le r_t
                      \quad\Longrightarrow\quad d_{t+1}\le d_t.
$$
For a whole such trace with the further supplied bound $r_t\le d_t$,
Lean also proves
$$
 d_n\le d_0,\qquad
 d_0+\sum_{t<n}a_t\le(n+1)d_0,\qquad
 \sum_{t<n}I_t\le n d_0^2.
$$

The ordinary half-turn interpretation is as follows. For a square-zero
operator $q$ and an acquired space $E$, let $d=\dim E$,
$r=\dim q(E)$ and $i=\dim(E\cap q(E))$. Adjoining just $q(E)$ gives
$E^+=E+q(E)$, adds $a=r-i\le r$, and leaves $q(E^+)=q(E)$.
Its full restricted kernel has dimension
$d+a-r=d-i\le d$. The descended shared space is a restriction of that
full kernel, not merely of the image $q(E)$.

These dimension identifications and the required coefficient-certificate
lift are proved in the ordinary note; they are not assumptions silently
discharged by this numerical module. The transition may be used only when
the acquired lower coefficient certificate actually permits the specified
descent. Additional root seeds or scale images count as further
acquisition; they do not inherit $a\le r$ from the closure-only argument.

If there are at most $k$ legal width descents and no other feature
additions, the displayed finite bounds give gross independent dimension
at most $(k+1)d_0$ and mixed incidences at most $kd_0^2$.
Neither a bound on the number of width levels nor the ability to read
every projected target is asserted by Lean. Output vectors stay attached
to every incidence and constant; their bit operations require their own
unit or other-work charges.

## 4. Checked declarations and boundary

The module contains fourteen checked declarations: one-step square
balance, mass telescope, retained-dimension bound, exact square telescope,
acquisition-credit bound, mixed-incidence budget, separate-cost budget,
two no-acquisition identities, positive-step count, and four closure-only
consequences.

The algebraic certificate lifting, finite-dimensional kernel/image
identification, compact representation closure, correctness of root
constants, faithfulness of sampled coordinates and total expected runtime
remain separate mathematical or implementation obligations.
No numerical producer, arithmetic reference or prior control was rerun.

The pinned target and registered 138-module umbrella passed in session
91181. All fourteen declarations use only standard Lean axioms. The
check used the existing dependency cache; it did not build a new
finite-dimensional linear-algebra dependency tree.
