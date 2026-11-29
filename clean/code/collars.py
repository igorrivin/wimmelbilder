"""Hyperbola collars, exact Euclidean floor-sum lattice counting, and O(N^(1/3)) adaptive factoring.

Corresponds to:
- Lean modules: `Wimmelbilder.Collars.EndpointTangentCollars`, `CollarLineReadout`,
  `CollarGramVolume`, `ProductWindowCandidates`, `IndexedCollarSlack`.
- Manuscript: Section 2 (Geometric Collar Route).

Public factoring routines receive ONLY the semiprime N (never its factors).
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt


def exact_floor_sum(length: int, m: int, a: int, b: int) -> int:
    """Compute sum_{i=0}^{length-1} floor((a * i + b) / m) in O(log m) arithmetic steps.

    Supports arbitrary signed integers `a`, `b`, `length >= 0`, and `m > 0` via
    Euclidean reciprocity (counting lattice points by horizontal strips).
    """
    if length < 0 or m <= 0:
        raise ValueError("Requires length >= 0 and m > 0")
    if length == 0:
        return 0
    qa, a0 = divmod(a, m)
    qb, b0 = divmod(b, m)
    base = qa * length * (length - 1) // 2 + qb * length
    if a0 == 0:
        return base
    y_max = (a0 * (length - 1) + b0) // m
    if y_max == 0:
        return base
    return base + length * y_max - exact_floor_sum(y_max, a0, m, m - b0 + a0 - 1)



@dataclass(frozen=True)
class AffineBound:
    """Represents the rational affine function P -> slope * P + intercept."""
    slope: Fraction
    intercept: Fraction

    def at_odd(self, u_offset: int, u_start: int) -> tuple[int, int, int]:
        """Express f(2*(u_start + i) + 1) as (a*i + b) / m with m > 0."""
        val0 = self.slope * (2 * u_start + 1) + self.intercept
        step = self.slope * 2
        m = val0.denominator * step.denominator // gcd(val0.denominator, step.denominator)
        a = int(step * m)
        b = int(val0 * m)
        return m, a, b


@dataclass(frozen=True)
class CollarPiece:
    """An endpoint-tangent collar node over odd P in [p_lo, p_hi] and Q in [q_lo, q_hi].

    Retains integer pairs (P, Q) with P odd, p_lo <= P <= p_hi, q_lo <= Q <= q_hi, and
    max_i lower_bounds[i](P) <= Q <= min_j upper_bounds[j](P).
    """
    N: int
    a: Fraction
    b: Fraction
    p_lo: int
    p_hi: int
    q_lo: int
    q_hi: int
    extra_lowers: tuple[AffineBound, ...] = ()
    extra_uppers: tuple[AffineBound, ...] = ()

    @property
    def lower_bounds(self) -> tuple[AffineBound, ...]:
        # Endpoint tangents L_v(P) = N*(2v - P)/v^2 = (-N/v^2)*P + 2N/v
        la = AffineBound(slope=-Fraction(self.N, 1) / (self.a * self.a),
                         intercept=Fraction(2 * self.N, 1) / self.a)
        lb = AffineBound(slope=-Fraction(self.N, 1) / (self.b * self.b),
                         intercept=Fraction(2 * self.N, 1) / self.b)
        qmin = AffineBound(slope=Fraction(0), intercept=Fraction(self.q_lo))
        return (la, lb, qmin) + self.extra_lowers

    @property
    def upper_bounds(self) -> tuple[AffineBound, ...]:
        # Endpoint secant U_{a,b}(P) = N*(a + b - P)/(ab) = (-N/(ab))*P + N*(a+b)/(ab)
        uab = AffineBound(slope=-Fraction(self.N, 1) / (self.a * self.b),
                          intercept=Fraction(self.N, 1) * (self.a + self.b) / (self.a * self.b))
        qmax = AffineBound(slope=Fraction(0), intercept=Fraction(self.q_hi))
        return (uab, qmax) + self.extra_uppers


def _ceil_fraction(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def _floor_fraction(x: Fraction) -> int:
    return x.numerator // x.denominator


def count_collar_piece(piece: CollarPiece, work: dict[str, int] | None = None) -> int:
    """Count integer lattice points (P, Q) in `piece` without enumerating P or Q.

    Splits the u-interval (where P = 2u + 1) at all pairwise crossings of the
    constant-size lists of lower and upper affine bounds, then evaluates two
    Euclidean floor sums on each sub-interval where single active bounds govern.
    """
    if work is not None:
        work["piece_counts"] = work.get("piece_counts", 0) + 1

    # Odd P = 2*u + 1 in [p_lo, p_hi]
    u_lo = (piece.p_lo if piece.p_lo % 2 == 1 else piece.p_lo + 1) // 2
    u_hi = (piece.p_hi if piece.p_hi % 2 == 1 else piece.p_hi - 1) // 2
    if u_lo > u_hi or piece.q_lo > piece.q_hi:
        return 0

    lowers = piece.lower_bounds
    uppers = piece.upper_bounds
    all_bounds = list(lowers) + list(uppers)

    # Collect all integer split points u in (u_lo, u_hi] induced by line intersections
    cuts = {u_lo, u_hi + 1}
    for i in range(len(all_bounds)):
        for j in range(i + 1, len(all_bounds)):
            f1, f2 = all_bounds[i], all_bounds[j]
            if f1.slope != f2.slope:
                p_cross = (f2.intercept - f1.intercept) / (f1.slope - f2.slope)
                u_cross = (p_cross - 1) / 2
                # Split right after floor(u_cross) so ordering is invariant on [u0, u1)
                c = _floor_fraction(u_cross) + 1
                if u_lo < c <= u_hi:
                    cuts.add(c)
                # If exact integer crossing, isolate that integer u into its own 1-point cell
                if u_cross.denominator == 1:
                    u_int = int(u_cross)
                    if u_lo <= u_int <= u_hi:
                        cuts.add(u_int)
                        if u_int + 1 <= u_hi + 1:
                            cuts.add(u_int + 1)

    sorted_cuts = sorted(cuts)
    total = 0
    for u0, u1 in zip(sorted_cuts, sorted_cuts[1:]):
        length = u1 - u0
        if length <= 0:
            continue
        # Sample at midpoint of [u0, u1 - 1] in rational u-space to pick unique active L, U
        p_sample = Fraction(2 * u0 + length - 1 + 1, 1)  # 2 * ((u0 + u1 - 1)/2) + 1 = u0 + u1
        best_l = max(lowers, key=lambda b: b.slope * p_sample + b.intercept)
        best_u = min(uppers, key=lambda b: b.slope * p_sample + b.intercept)
        if best_l.slope * p_sample + best_l.intercept > best_u.slope * p_sample + best_u.intercept:
            continue
        # On [u0, u1), best_u(P) >= best_l(P) everywhere by convexity/crossing-freeness!
        # Row count at u = u0 + i is floor(U(P)) - ceil(L(P)) + 1 = floor(U(P)) + floor(-L(P)) + 1.
        mu, au, bu = best_u.at_odd(0, u0)
        ml, al, bl = AffineBound(-best_l.slope, -best_l.intercept).at_odd(0, u0)
        if work is not None:
            work["floor_sums"] = work.get("floor_sums", 0) + 2
        total += exact_floor_sum(length, mu, au, bu) + exact_floor_sum(length, ml, al, bl) + length
    return total


def unrank_collar_point(
    piece: CollarPiece, rank: int, work: dict[str, int] | None = None
) -> tuple[int, int]:
    """Locate the `rank`-th point (0-indexed) in `piece` using O(log N) count queries."""
    # 1. Bisect P
    lo = piece.p_lo if piece.p_lo % 2 == 1 else piece.p_lo + 1
    hi = piece.p_hi if piece.p_hi % 2 == 1 else piece.p_hi - 1
    while lo < hi:
        mid_u = ((lo // 2) + (hi // 2)) // 2
        mid_p = 2 * mid_u + 1
        left_piece = CollarPiece(
            N=piece.N, a=piece.a, b=piece.b,
            p_lo=lo, p_hi=mid_p, q_lo=piece.q_lo, q_hi=piece.q_hi,
            extra_lowers=piece.extra_lowers, extra_uppers=piece.extra_uppers,
        )
        left_cnt = count_collar_piece(left_piece, work)
        if rank < left_cnt:
            hi = mid_p
        else:
            rank -= left_cnt
            lo = mid_p + 2
    P = lo

    # 2. Bisect Q at fixed P
    q_lo, q_hi = piece.q_lo, piece.q_hi
    while q_lo < q_hi:
        q_mid = (q_lo + q_hi) // 2
        low_q_piece = CollarPiece(
            N=piece.N, a=piece.a, b=piece.b,
            p_lo=P, p_hi=P, q_lo=q_lo, q_hi=q_mid,
            extra_lowers=piece.extra_lowers, extra_uppers=piece.extra_uppers,
        )
        cnt = count_collar_piece(low_q_piece, work)
        if rank < cnt:
            q_hi = q_mid
        else:
            rank -= cnt
            q_lo = q_mid + 1
    return P, q_lo


def resolve_collinear_leaf(
    piece: CollarPiece, total_count: int, work: dict[str, int] | None = None
) -> tuple[bool, int | None]:
    """Test whether all `total_count >= 2` points in `piece` are collinear, and if so,
    resolve the entire line for any factor pair PQ = N via one quadratic equation.

    Returns (is_collinear, proper_factor_or_None).
    """
    p1, q1 = unrank_collar_point(piece, 0, work)
    if p1 * q1 == piece.N and 1 < p1 < piece.N:
        return True, p1
    p2, q2 = unrank_collar_point(piece, 1, work)
    if p2 * q2 == piece.N and 1 < p2 < piece.N:
        return True, p2

    # Line through (p1, q1) and (p2, q2): A0 * P + B0 * Q = C0
    A0 = q2 - q1
    B0 = p1 - p2
    C0 = A0 * p1 + B0 * q1

    if B0 == 0:
        # Vertical line P = p1
        line_piece = CollarPiece(
            N=piece.N, a=piece.a, b=piece.b,
            p_lo=p1, p_hi=p1, q_lo=piece.q_lo, q_hi=piece.q_hi,
            extra_lowers=piece.extra_lowers, extra_uppers=piece.extra_uppers,
        )
    else:
        # Express Q = (C0 - A0 * P) / B0 as both lower and upper affine bound
        line_bound = AffineBound(slope=Fraction(-A0, B0), intercept=Fraction(C0, B0))
        line_piece = CollarPiece(
            N=piece.N, a=piece.a, b=piece.b,
            p_lo=piece.p_lo, p_hi=piece.p_hi, q_lo=piece.q_lo, q_hi=piece.q_hi,
            extra_lowers=piece.extra_lowers + (line_bound,),
            extra_uppers=piece.extra_uppers + (line_bound,),
        )

    line_count = count_collar_piece(line_piece, work)
    if line_count < total_count:
        return False, None

    # All points in `piece` lie on A0 * P + B0 * Q = C0!
    # Solve A0 * P^2 - C0 * P + B0 * N = 0 (CollarLineReadout.lean).
    N = piece.N
    if B0 == 0:
        return True, (p1 if 1 < p1 < N and N % p1 == 0 else None)
    if A0 == 0:
        # Horizontal line Q = q1
        return True, (N // q1 if 1 < q1 < N and N % q1 == 0 else None)

    disc = C0 * C0 - 4 * A0 * B0 * N
    if disc < 0:
        return True, None
    root = isqrt(disc)
    if root * root != disc:
        return True, None
    for num in (C0 - root, C0 + root):
        if num % (2 * A0) == 0:
            P = num // (2 * A0)
            if 1 < P < N and N % P == 0:
                return True, P
    return True, None


def factor_adaptive_collars(N: int) -> dict:
    """Deterministic public O(N^(1/3) poly(log N)) semiprime factoring via adaptive collars.

    Uses only N. Splits dyadic bands [A, 2A) intersecting [3, isqrt(N)], discards empty
    pieces by exact floor-sum counting, resolves collinear pieces in O(1) via the
    line-hyperbola quadratic, and refines only genuinely noncollinear pieces.
    """
    if N < 4:
        raise ValueError("Requires composite N >= 4")
    if N % 2 == 0:
        return {"factor": 2, "cofactor": N // 2, "method": "even", "work": {}}
    s = isqrt(N)
    if s * s == N:
        return {"factor": s, "cofactor": s, "method": "square", "work": {}}

    T = 1 << N.bit_length()
    work: dict[str, int] = {"nodes_visited": 0, "splits": 0, "collinear_leaves": 0}

    # Generate dyadic bands [A, 2A) covering [3, s]
    A = 2
    stack: list[CollarPiece] = []
    while A <= s:
        p_lo = max(3, A)
        p_hi = min(s, 2 * A - 1)
        if p_lo <= p_hi:
            stack.append(CollarPiece(
                N=N, a=Fraction(A), b=Fraction(2 * A),
                p_lo=p_lo, p_hi=p_hi, q_lo=1, q_hi=T - 1,
            ))
        A *= 2
    stack.reverse()

    while stack:
        node = stack.pop()
        work["nodes_visited"] += 1
        cnt = count_collar_piece(node, work)
        if cnt == 0:
            continue
        if cnt == 1:
            P, Q = unrank_collar_point(node, 0, work)
            if P * Q == N and 1 < P < N:
                return {"factor": P, "cofactor": Q, "method": "singleton_collar", "work": work}
            continue

        is_collinear, factor = resolve_collinear_leaf(node, cnt, work)
        if is_collinear:
            work["collinear_leaves"] += 1
            if factor is not None:
                return {
                    "factor": min(factor, N // factor),
                    "cofactor": max(factor, N // factor),
                    "method": "collinear_quadratic",
                    "work": work,
                }
            continue

        # Noncollinear candidate set (triangle area >= 1/2): bisect [a, b) at midpoint c
        work["splits"] += 1
        c = (node.a + node.b) / 2
        c_ceil = _ceil_fraction(c)
        left_hi = min(node.p_hi, c_ceil - 1)
        right_lo = max(node.p_lo, c_ceil)
        if right_lo <= node.p_hi:
            stack.append(CollarPiece(
                N=N, a=c, b=node.b,
                p_lo=right_lo, p_hi=node.p_hi, q_lo=node.q_lo, q_hi=node.q_hi,
            ))
        if node.p_lo <= left_hi:
            stack.append(CollarPiece(
                N=N, a=node.a, b=c,
                p_lo=node.p_lo, p_hi=left_hi, q_lo=node.q_lo, q_hi=node.q_hi,
            ))

    return {"factor": None, "method": "prime_or_exhausted", "work": work}


def run_checks() -> dict:
    """Self-checks for floor sums, collar point counts, unranking, and adaptive factoring."""
    # 1. Exhaustive comparison of exact_floor_sum against naive loop (including negative slopes)
    floor_cases = 0
    for m in range(1, 9):
        for a in range(-9, 10, 3):
            for b in range(-7, 8, 3):
                for length in (0, 1, 2, 7, 16):
                    got = exact_floor_sum(length, m, a, b)
                    want = sum((a * i + b) // m for i in range(length))
                    assert got == want, f"Mismatch for {(length, m, a, b)}: {got} != {want}"
                    floor_cases += 1

    # 2. Verify count_collar_piece and unrank_collar_point against literal point enumeration
    collar_cases = 0
    for N in (77, 143, 221, 323):
        piece = CollarPiece(N=N, a=Fraction(4), b=Fraction(16), p_lo=5, p_hi=15, q_lo=1, q_hi=N)
        literal = [
            (P, Q)
            for P in range(5, 16, 2)
            for Q in range(1, N + 1)
            if max(b.slope * P + b.intercept for b in piece.lower_bounds) <= Q
            <= min(b.slope * P + b.intercept for b in piece.upper_bounds)
        ]
        cnt = count_collar_piece(piece)
        assert cnt == len(literal), f"Count mismatch on N={N}: {cnt} != {len(literal)}"
        unranked = [unrank_collar_point(piece, r) for r in range(cnt)]
        assert unranked == literal, f"Unrank mismatch on N={N}"
        collar_cases += 1

    # 3. Verify fine collar isolation at K = 2^ceil(n/2) (Manuscript Section 2.2)
    fine_cases = 0
    for p, q in ((7, 13), (17, 29), (43, 67)):
        N = p * q
        n = N.bit_length()
        K = 1 << ((n + 1) // 2)
        s = isqrt(N)
        total_retained = 0
        A = 2
        while A <= s:
            for j in range(K):
                a = Fraction(A) * Fraction(K + j, K)
                b = Fraction(A) * Fraction(K + j + 1, K)
                c = (a + b) / 2
                p_lo = max(3, _ceil_fraction(a))
                p_hi = min(s, _ceil_fraction(b) - 1)
                if p_lo <= p_hi:
                    # Midpoint-tangent piece: N*(2c-P)/c^2 <= Q <= N*(a+b-P)/(ab)
                    lc = AffineBound(-Fraction(N, 1) / (c * c), Fraction(2 * N, 1) / c)
                    uab = AffineBound(-Fraction(N, 1) / (a * b), Fraction(N, 1) * (a + b) / (a * b))
                    for P in range(p_lo if p_lo % 2 == 1 else p_lo + 1, p_hi + 1, 2):
                        ql = max(1, _ceil_fraction(lc.slope * P + lc.intercept))
                        qh = _floor_fraction(uab.slope * P + uab.intercept)
                        for Q in range(ql, qh + 1):
                            assert P * Q == N, "Fine collar must isolate exact divisor pairs!"
                            total_retained += 1
            A *= 2
        assert total_retained == 1
        fine_cases += 1

    # 4. End-to-end public adaptive collar factoring across semiprimes up to ~22 bits
    semiprimes = [
        (3, 5), (7, 11), (11, 13), (17, 19), (41, 59),
        (101, 103), (251, 509), (1009, 1013), (1223, 1987),
    ]
    factored = 0
    for p, q in semiprimes:
        N = p * q
        res = factor_adaptive_collars(N)
        assert (res["factor"], res["cofactor"]) == (p, q), f"Failed on {N}: {res}"
        factored += 1

    return {
        "floor_sum_cases": floor_cases,
        "collar_count_unrank_cases": collar_cases,
        "fine_collar_isolation_cases": fine_cases,
        "adaptive_collar_factored": factored,
    }


if __name__ == "__main__":
    print(run_checks())
