# The number of fixed reduced charts in a shared theta integral

The [normalized Gaussian constructor](rational-gaussian-theta-acquisition.md)
reduces each supplied rational period in polynomial bit work. Integrating
an entire one-parameter family is a different operation. The following
exact bound prices one concrete attempt: partition the parameter interval
into pieces, attach a fixed integer symplectic matrix to each piece, and
use a uniform positive lower eigenvalue bound after reduction.

This is a bound on that explicit chart representation. It is not a lower
bound for quadrature, for a shared analytic resummation, or for the
squared-product acquisition problem.

## 1. An anisotropic family and one fixed chart

Let $Y$ be a real symmetric positive-definite two-by-two matrix, and put

$$
 H=\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad \tau(t)=tH+iY\quad(0\le t\le1),
 \qquad \epsilon=\|Y\|.
$$

Here $\|\cdot\|$ is the Euclidean operator norm. Fix $c>0$, assume
$\epsilon<c$, and fix an integer symplectic matrix

$$
 \gamma=\begin{pmatrix}A&B\\C&D\end{pmatrix}\in\mathrm{Sp}_4(\mathbb Z).
$$

Write $W(t)=C\tau(t)+D$ and $Y_\gamma(t)=\Im(\gamma\tau(t))$.
The exact imaginary-part transformation is

$$
 Y_\gamma(t)=W(t)^{-*}Y W(t)^{-1},
 \qquad Y=W(t)^*Y_\gamma(t)W(t).
$$

If $Y_\gamma(t)\ge cI$, then

$$
 cW(t)^*W(t)\le Y\le\epsilon I,
 \qquad \|W(t)\|\le\sqrt{\epsilon/c}.
$$

The case $C=0$ cannot satisfy this condition: the symplectic identities
make $D$ an invertible integer matrix, hence $\|D\|\ge1$, whereas the
last bound is strictly less than one. Therefore $C\ne0$. As $H$ is an
integer invertible matrix, $CH$ has a nonzero integer entry, say $a$.
Let $d$ be the corresponding entry of $D$. The same norm bound gives

$$
 |at+d|\le\sqrt{\epsilon/c},\qquad |a|\ge1.
$$

Consequently **all** values of $t$ for which this fixed chart has
$Y_\gamma(t)\ge cI$ lie in one interval of length at most
$2\sqrt{\epsilon/c}$. The successful set may be smaller or disconnected;
that does not weaken its measure bound. This argument permits arbitrary
symplectic matrices, not only coordinatewise elliptic reductions or the
particular matrices selected by a reduction algorithm.

## 2. A finite chart cover

Suppose a list of $s$ fixed matrices supplies such a reduced chart on
every point of a measurable subset $E\subseteq[0,1]$. Summing the
individual interval lengths gives

$$
 |E|\le2s\sqrt{\epsilon/c},
 \qquad
 s\ge\frac{|E|}{2}\sqrt{c/\epsilon}.
$$

In particular a full cover requires
$s\ge\tfrac12\sqrt{c/\epsilon}$. Covering only a fixed positive
fraction of the interval has the same order of growth. The matrices
may depend on the original input and their regions may overlap. An
adaptive computation of a new chart for each sampled point is still
allowed by the pointwise constructor; this theorem concerns explicitly
covering the continuum by a finite list of fixed reduced charts.

## 3. The broad coordinate Gaussian is an actual instance

In the [squared-product target](squared-product-gaussian-target.md),
start with the public interval

$$
 I=[2,\lfloor\sqrt N\rfloor],\qquad Q\in[1,T-1],\qquad
 T=2^{\mathrm{bitlength}(N)}>N.
$$

The rational mask construction retains its coarse Gaussian term for
each coordinate. Their widths satisfy

$$
 R_P\le s_P<2R_P,\quad R_P=\lfloor\sqrt N\rfloor-1,
 \qquad
 R_Q\le s_Q<2R_Q,\quad R_Q=T-1.
$$

Every quadrature node in the product of these two coarse terms has
Gaussian quadratic matrix

$$
 Y=\begin{pmatrix}s_P^{-2}&0\\0&s_Q^{-2}\end{pmatrix}.
$$

Its centers and rational scalar coefficient do not change this matrix.
Multiplying by $e^{2\pi itPQ}$ gives exactly the period family
$\tau(t)=tH+iY$ above; the corresponding theta argument can be retained
without changing the chart bound.

For the distinct-semiprime inputs under consideration,
$s_P=\Theta(\sqrt N)$ and $s_Q=\Theta(T)$, so
$\epsilon=\|Y\|=\Theta(N^{-1})$. At least one coarse-node coefficient
is nonzero, since the quadrature weights sum to the nonzero integral of
the constant polynomial. In particular this family is not an artificial
period introduced independently of the mask construction.

Taking any fixed reduction threshold, such as $c=1/4$, forces
$\Omega(\sqrt N)$ fixed charts for all sufficiently large $N$.
The count on the entire initial interval is already known to be one;
the same bound applies to the first half-interval actually requested by
bisection, whose length is still $\Theta(\sqrt N)$, with changed centers
but the same order of Gaussian widths.
The finitely many small inputs do not affect the asymptotic statement.
For an isotropic width-$T$ coordinate atom, the analogous bound is
$\Omega(T)$.

## 4. What remains open

The successful single-entry algorithm and this chart count are
compatible: a single requested rational $t$ still has a polynomial-bit
description and a polynomial-cost reduction. What fails is the inference
that polynomial cost per reduction yields a polynomial-size chart list
for the full Fourier integral.

This does not require an integration algorithm to form that list. It
does not rule out cancellation between charts, an integral identity
that groups many charts, a different representation of the produced
Gaussian terms, or a factor-specific method. It also does not lower-bound
the number of samples of an arbitrary numerical integration rule.
The new quadratic polygon evaluator alone supplies none of those shared
operations, and the present bound isolates exactly the numerical growth
in explicit fixed-chart subdivision.
