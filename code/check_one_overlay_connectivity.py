"""Independent bounded controls for the one-overlay rejection certificate.

Import defines reference functions only. The command-line driver stays disabled
until the producer schema, exact controls, bindings and budgets are reviewed.
No producer arithmetic is used by the reference construction.
"""

from collections import Counter
from hashlib import sha256, shake_256
from math import isqrt
from pathlib import Path


READY = False
ROOT = Path(__file__).resolve().parents[1]
SMALL_INPUTS = ((899, 4, 29, 31), (1591, 5, 37, 43),
                (2021, 5, 43, 47), (2491, 5, 47, 53),
                (3953, 5, 59, 67), (4087, 5, 61, 67))
REFERENCE_CAPS = dict(max_operations=100_000_000, max_bit_work=10**19,
                      max_payload_bits=128_000_000, max_integer_bits=32768,
                      max_word_bits=8192, max_seed_bits=3_000_000,
                      max_literal_bits=12, max_cells=9, max_atoms=18)
PRODUCER_DEFAULT_CAPS = dict(max_input_bits=8192, max_integer_bits=32768,
    max_base_cells=9, max_atoms=18, max_scale_proposals=1, max_edge_proposals=289,
    max_seed_bits=3_000_000, max_floor_sum_calls=128, max_floor_steps=1_100_000,
    max_inverse_steps=64, max_finalizations=1, max_operations=10_000_000,
    max_bit_work=10**14, max_payload_bits=200_000_000, max_certificate_bits=100_000_000)
PRECHARGE_CAPS = frozenset(("max_operations", "max_bit_work",
                          "max_certificate_bits", "max_payload_bits"))


class AuditLimit(RuntimeError):
    """A retained reference-work limit, distinct from a producer outcome."""


class Audit(Counter):
    def __init__(self, caps=None):
        super().__init__()
        self.caps = dict(REFERENCE_CAPS, **(caps or {}))
        self.active = None

    def charge(self, key, amount=1, unit=1):
        if type(amount) is not int or type(unit) is not int or min(amount, unit) < 0:
            raise ValueError("invalid reference charge")
        self[key] += amount
        self["operations"] += amount
        self["bit_work"] += amount * unit
        if self["operations"] > self.caps["max_operations"]:
            raise AuditLimit("reference_operations")
        if self["bit_work"] > self.caps["max_bit_work"]:
            raise AuditLimit("reference_bit_work")

    def reserve(self, bits):
        if type(bits) is not int or bits < 0:
            raise ValueError("invalid reference reservation")
        self.charge("reference_reservation", unit=bits + 128)
        if self["live_bits"] + bits > self.caps["max_payload_bits"]:
            raise AuditLimit("reference_payload_bits")
        self["live_bits"] += bits
        self["peak_bits"] = max(self["peak_bits"], self["live_bits"])

    def release(self, bits):
        if not 0 <= bits <= self["live_bits"]:
            raise ValueError("invalid reference release")
        self["live_bits"] -= bits

    def integer(self, value):
        if type(value) is not int:
            raise AssertionError("expected exact integer")
        width = max(1, abs(value).bit_length())
        self.charge("reference_integer", unit=width)
        if width > self.caps["max_integer_bits"]:
            raise AuditLimit("reference_integer_bits")
        self["maximum_integer_bits"] = max(self["maximum_integer_bits"], width)
        return width


def ceil_div(a, b):
    assert b > 0
    return -((-a) // b)


def odd_interval(lo, hi):
    """Physical inclusive interval to half-open odd-index interval."""
    left = lo // 2
    return [left, max(left, (hi + 1) // 2)]


def reference_geometry(N, h, audit):
    """The original two safe obligations; no auxiliary predicate enters cuts."""
    assert type(N) is int and N >= 15 and N % 2 == 1
    assert type(h) is int and h >= 1
    n = audit.integer(N)
    assert h < n and n <= audit.caps["max_word_bits"]
    audit.reserve(4096 * (n + 64))
    audit.charge("geometry_setup", unit=256 * (n + 1)**3)
    K = 1 << n
    P = K // 2
    L = 1 << h
    S = isqrt(N)
    assert L <= S
    R = min(2 * L - 1, S)
    full = odd_interval(L, R)
    M = full[1] - full[0]
    initial = dict(N=N, n=n, K=K, P=P, h=h, L=L, R=R, S=S, M=M,
                   source_domain=[L, R], full_index=full)
    if M < 2:
        return initial
    lower_mass = (M + 1) // 2
    cut = 2 * (full[0] + lower_mass)
    source = [[L, cut - 1], [cut, R]]
    windows = []
    for lo, hi in source:
        audit.charge("geometry_window", unit=64 * (n + 1)**2)
        windows.append([ceil_div(N, hi), N // lo] if lo <= hi else [1, 0])
    source_index = [odd_interval(*x) for x in source]
    window_index = [odd_interval(*x) for x in windows]
    cuts = {0, 1, P}
    for interval in source_index + window_index:
        audit.charge("geometry_cut", 2, unit=16 * (n + 1))
        cuts.update(interval)
    cuts = sorted(cuts)
    assert cuts[0] == 0 and cuts[-1] == P
    assert all(0 <= x <= P for x in cuts)
    cells = [[a, b] for a, b in zip(cuts, cuts[1:]) if a < b]
    assert len(cells) <= audit.caps["max_cells"]
    return dict(initial, lower_mass=lower_mass, cut=cut, source=source,
                windows=windows, source_index=source_index,
                window_index=window_index, W_index=window_index[1],
                cuts=cuts, cells=cells)


def residue_progression(interval, residue, modulus=16):
    """Physical odd progression contained in a supplied odd-index interval."""
    lo, hi = interval
    first = 2 * lo + 1
    first += (residue - first) % modulus
    last = 2 * hi - 1
    mass = max(0, (last - first) // modulus + 1)
    size = (1 << (mass.bit_length() - 1)) if mass else 0
    return dict(first=first, step=modulus, mass=mass, subpool_size=size,
                bits=size.bit_length() - 1 if size else 0)


def proposal_progressions(g, audit):
    table = {1: 9, 3: 3, 5: 5, 7: 7}
    t = table[g["N"] % 8]
    candidates = []
    for r in range(1, 16, 2):
        audit.charge("residue_scan", unit=64 * (g["n"] + 1)**2)
        A = residue_progression(g["source_index"][1], r)
        B = residue_progression(g["W_index"], (t * r) % 16)
        candidates.append(dict(residue=r, source=A, window=B))
        if A["mass"] and B["mass"]:
            return dict(t=t, residue=r, source=A, window=B, scan=candidates)
    return dict(t=t, residue=None, source=None, window=None, scan=candidates)


def reference_draws(g, seed, per_cell, c, progression, audit):
    """Reconstruct the specified fixed SHAKE stream; no statistical claim."""
    assert type(seed) is int and 0 <= seed < 1 << 64
    assert type(per_cell) is int and 0 <= per_cell <= 16
    assert type(c) is int and 1 <= c < 1 << 64
    assert progression["residue"] is not None
    audit.reserve(16 * (g["n"] + 256) * (3 + 2 * len(g["cells"]) * per_cell))
    schedule = [("S", -1, -1, progression["source"]["bits"]),
                ("T", -1, -1, progression["window"]["bits"])]
    for side in ("L", "R"):
        for i, (lo, hi) in enumerate(g["cells"]):
            width = (hi - lo).bit_length() - 1
            schedule.extend((side, i, slot, width) for slot in range(per_cell))
    total_bits = sum(item[3] for item in schedule)
    assert total_bits <= audit.caps["max_seed_bits"]
    nbytes = (g["n"] + 7) // 8
    audit.charge("seed_encoding", unit=64 * (nbytes + 64))
    Nbytes = g["N"].to_bytes(nbytes, "big")
    message = (b"one-overlay-connectivity-v1\0" + nbytes.to_bytes(8, "big")
               + Nbytes + b"".join(x.to_bytes(8, "big")
                                   for x in (g["h"], seed, per_cell, c)))
    audit.reserve(16 * ((total_bits + 7) // 8))
    audit.charge("seed_expansion", unit=128 * (len(message) + (total_bits + 7) // 8 + 1))
    stream = shake_256(message).digest((total_bits + 7) // 8)
    records = []
    offset = 0
    for purpose, cell, slot, width in schedule:
        audit.charge("seed_rank", width + 1, unit=16 * (g["n"] + 1))
        rank = 0
        # A byte-local reference avoids a single huge integer conversion.
        for bit in range(offset, offset + width):
            rank = 2 * rank + ((stream[bit // 8] >> (7 - bit % 8)) & 1)
        records.append(dict(purpose=purpose, base=cell, slot=slot,
                            offset=offset, bits=width, rank=rank))
        offset += width
    assert offset == total_bits
    u = progression["source"]["first"] + 16 * records[0]["rank"]
    v = progression["window"]["first"] + 16 * records[1]["rank"]
    audit.charge("reference_modular_inverse", 2, unit=256 * (g["n"] + 1)**3)
    u_inverse = pow(u, -1, g["K"])
    beta = (v * u_inverse) % g["K"]
    inverse = pow(beta, -1, g["K"])
    assert beta % 16 == progression["t"]
    assert beta * u % g["K"] == v
    audit.charge("reference_seed_hashes", unit=128 * (len(message) + len(stream) + 1))
    return dict(total_bits=total_bits, records=records, u=u, v=v,
                beta=beta, inverse=inverse, u_inverse=u_inverse,
                stream=dict(total_bits=total_bits, bytes=len(stream),
                            message_sha256=sha256(message).hexdigest(),
                            stream_sha256=sha256(stream).hexdigest()))


def floor_lattice(n, modulus, slope, offset, audit):
    """Independent lattice reciprocity using the last ordinate, not a*n+b.

    After Euclidean reductions, Y=floor((a*(n-1)+b)/m). Counting horizontal
    slices gives F(n,m,a,b)=n*Y-F(Y,a,m,m-b+a-1). Alternating signs unwind
    this exact recurrence without a recursion-depth dependency.
    """
    assert n >= 0 and modulus > 0
    answer, sign = 0, 1
    while n:
        width = max(audit.integer(x) for x in (n, modulus, slope, offset))
        audit.charge("floor_lattice_step", unit=256 * (width + 1)**2)
        qa, a = divmod(slope, modulus)
        qb, b = divmod(offset, modulus)
        base = qa * n * (n - 1) // 2 + qb * n
        if a == 0:
            return answer + sign * base
        Y = (a * (n - 1) + b) // modulus
        answer += sign * (base + n * Y)
        if Y == 0:
            return answer
        n, modulus, slope, offset = Y, a, modulus, modulus - b + a - 1
        sign = -sign
    return answer


def count_image_band(interval, band, beta, P, audit):
    lo, hi = interval
    L, U = band
    assert 0 <= lo <= hi <= P and 0 <= L <= U <= P
    width = max(1, P.bit_length())
    audit.charge("image_band_setup", unit=64 * (width + 1)**2)
    offset = beta * lo + (beta - 1) // 2
    answer = (floor_lattice(hi - lo, P, beta, offset + P - L, audit)
              - floor_lattice(hi - lo, P, beta, offset + P - U, audit))
    assert 0 <= answer <= min(hi - lo, U - L)
    return answer


def reference_inventory(g, beta, audit):
    audit.reserve(64 * (g["n"] + 256) * (len(g["cells"]) + 1))
    counts, atoms = [], []
    for base, interval in enumerate(g["cells"]):
        inside = count_image_band(interval, g["W_index"], beta, g["P"], audit)
        by_bit = [interval[1] - interval[0] - inside, inside]
        counts.append(by_bit)
        for bit, count in enumerate(by_bit):
            if count:
                atoms.append(dict(id=len(atoms), base=base, bit=bit, count=count))
    assert len(atoms) <= audit.caps["max_atoms"]
    assert sum(a["count"] for a in atoms) == g["P"]
    assert sum(a["count"] for a in atoms if a["bit"]) == (
        g["W_index"][1] - g["W_index"][0])
    return dict(counts=counts, atoms=atoms)


def atom_label(x, g, beta, inventory, audit):
    assert 0 < x < g["K"] and x % 2 == 1
    audit.charge("atom_membership", len(g["cells"]) + len(inventory["atoms"]) + 1,
                 unit=32 * (g["n"] + 1)**2)
    index = x // 2
    base = next(i for i, (lo, hi) in enumerate(g["cells"]) if lo <= index < hi)
    yindex = (beta * x % g["K"]) // 2
    bit = int(g["W_index"][0] <= yindex < g["W_index"][1])
    return next(a["id"] for a in inventory["atoms"] if (a["base"], a["bit"]) == (base, bit))


def mask_in_interval(interval, g, inventory):
    lo, hi = interval
    return sum(1 << a["id"] for a in inventory["atoms"]
               if lo <= g["cells"][a["base"]][0]
               and g["cells"][a["base"]][1] <= hi)


def rectangle(left, right, E):
    return sum(1 << (i * E + j) for i in range(E) if left >> i & 1
               for j in range(E) if right >> j & 1)


def dot(a, b):
    return (a & b).bit_count() % 2


class BinaryRows:
    def __init__(self, dimension, audit):
        self.dimension = dimension
        self.audit = audit
        self.pivots = {}

    def reduce(self, row):
        assert 0 <= row < 1 << self.dimension
        for pivot in sorted(self.pivots, reverse=True):
            self.audit.charge("row_reduce", unit=self.dimension + 128)
            if row >> pivot & 1:
                row ^= self.pivots[pivot]
        return row

    def add(self, row):
        row = self.reduce(row)
        if row:
            self.pivots[row.bit_length() - 1] = row
        return bool(row)


def no_product_lift(first, second, g, audit):
    audit.charge("parent_range_test", unit=128 * (g["n"] + 1)**2)
    lo = (2 * first[0] + 1) * (2 * second[0] + 1)
    hi = (2 * first[1] - 1) * (2 * second[1] - 1)
    return ceil_div(lo - g["N"], g["K"]) > (hi - g["N"]) // g["K"]


def coefficient_baseline(g, inventory, c, audit):
    """Full truthful baseline coefficients, including inherited subrectangles."""
    E = len(inventory["atoms"])
    audit.reserve((4 * E * E + 4 * E + 16) * (E * E + 256))
    full = (1 << E) - 1
    rows = []
    for i, atom in enumerate(inventory["atoms"]):
        rows.extend((rectangle(1 << i, full, E), rectangle(full, 1 << i, E),
                     1 << (i * E + i)))
        for j, other in enumerate(inventory["atoms"]):
            audit.charge("baseline_coordinate", unit=E * E + 128)
            edge = 1 << (i * E + j)
            if i < j:
                rows.append(edge ^ (1 << (j * E + i)))
            if atom["count"] <= c or other["count"] <= c:
                rows.append(edge)
            elif no_product_lift(g["cells"][atom["base"]],
                                 g["cells"][other["base"]], g, audit):
                rows.append(edge)
    targets = [rectangle(mask_in_interval(A, g, inventory),
                         mask_in_interval(B, g, inventory), E)
               for A, B in zip(g["source_index"], g["window_index"])]
    rows.append(targets[0] ^ targets[1])
    return rows, targets


def relation_set(rows, targets, E, audit):
    basis = BinaryRows(E * E, audit)
    for row in rows:
        basis.add(row)
    result = []
    for mask in range(1 << len(targets)):
        row = 0
        for i, target in enumerate(targets):
            if mask >> i & 1:
                row ^= target
        if basis.reduce(row) == 0:
            result.append(mask)
    return result, len(basis.pivots)


def literal_oracle(g, beta, inventory, c, audit):
    """Literal physical graph and complete two-scale coefficient menu."""
    assert g["n"] <= audit.caps["max_literal_bits"]
    E = len(inventory["atoms"])
    audit.reserve(512 * (g["P"] + 2 * E * E + 1))
    labels, counts = {}, [0] * E
    for x in range(1, g["K"], 2):
        label = atom_label(x, g, beta, inventory, audit)
        labels[x] = label
        counts[label] += 1
    assert counts == [a["count"] for a in inventory["atoms"]]
    adjacency = [set() for _ in range(2 * E)]
    kernel = 0
    for x, left in labels.items():
        audit.charge("literal_graph_kernel", unit=256 * (g["n"] + 1)**3)
        right = labels[beta * x % g["K"]]
        adjacency[left].add(E + right)
        adjacency[E + right].add(left)
        partner = labels[g["N"] * pow(x, -1, g["K"]) % g["K"]]
        kernel ^= 1 << (left * E + partner)
    unseen, components = set(range(2 * E)), []
    while unseen:
        first = min(unseen)
        unseen.remove(first)
        todo, members = [first], []
        while todo:
            v = todo.pop()
            members.append(v)
            audit.charge("literal_bfs", len(adjacency[v]) + 1, unit=128)
            for w in sorted(adjacency[v]):
                if w in unseen:
                    unseen.remove(w)
                    todo.append(w)
        components.append(sorted(members))
    legs = [(sum(1 << v for v in component if v < E),
             sum(1 << (v - E) for v in component if v >= E))
            for component in components]
    audit.reserve((4 * E * E + 32) * (E * E + 256))
    alignment = []
    for i, (A, B) in enumerate(legs):
        audit.charge("literal_diagonal_roots", g["P"], unit=128 * (g["n"] + 1)**2)
        root_value = sum(1 for x, label in labels.items()
                         if A >> label & 1 and beta * x * x % g["K"] == g["N"]) % 2
        assert dot(rectangle(A, B, E), kernel) == root_value
        alignment.extend((rectangle(A, B, E), rectangle(B, A, E)))
        for C, D in legs[:i]:
            polar = rectangle(A, D, E) ^ rectangle(C, B, E)
            inverse_polar = rectangle(D, A, E) ^ rectangle(B, C, E)
            assert dot(polar, kernel) == dot(inverse_polar, kernel) == 0
            alignment.extend((polar, inverse_polar))
    baseline, targets = coefficient_baseline(g, inventory, c, audit)
    before, rank_before = relation_set(baseline, targets, E, audit)
    after, rank_after = relation_set(baseline + alignment, targets, E, audit)
    return dict(labels=labels, adjacency=[sorted(x) for x in adjacency],
                components=components, kernel=kernel, baseline=baseline,
                targets=targets, alignment=alignment, before=before, after=after,
                rank_before=rank_before, rank_after=rank_after,
                target_values=[dot(row, kernel) for row in targets])


def expected_geometry_record(g):
    initial = dict(n=g["n"], K=g["K"], P=g["P"],
                   source_domain=g["source_domain"], mass=g["M"])
    if g["M"] < 2:
        return initial
    L, U = g["W_index"]
    cells = [dict(id=i, lo=lo, hi=hi, w=(L <= lo and hi <= U))
             for i, (lo, hi) in enumerate(g["cells"])]
    return dict(initial, cut=g["cut"], source=g["source"], windows=g["windows"],
                w_index=g["W_index"], cuts=g["cuts"], cells=cells,
                D0=2 * g["cells"][-1][0] - 1)


def expected_atoms(g, inventory, c):
    L, U = g["W_index"]
    return [dict(id=a["id"], base=a["base"], bit=a["bit"], mass=a["count"],
                 small=a["count"] <= c,
                 w=L <= g["cells"][a["base"]][0]
                   and g["cells"][a["base"]][1] <= U)
            for a in inventory["atoms"]]


def verify_inverse_records(records, g, draws, audit):
    expected = [("u", draws["u"], draws["u_inverse"]),
                ("beta", draws["beta"], draws["inverse"])]
    assert len(records) <= 2
    entered_steps = 0
    for record, (label, a, answer) in zip(records, expected):
        assert record["label"] == label and record["a"] == a
        assert record["target_bits"] == g["n"]
        width, value = 1, 1
        for step in record["steps"]:
            width = min(2 * width, g["n"])
            audit.charge("inverse_certificate_step", unit=64 * (width + 1)**2)
            value = step["value"]
            assert step["bits"] == width and 0 <= value < 1 << width
            assert a * value % (1 << width) == 1
            entered_steps += 1
        if record["result"] is not None:
            assert width == g["n"] and record["result"] == value == answer
        else:
            assert record is records[-1] and width < g["n"]
    return entered_steps


def replay_floor_record(record, args, audit):
    """Verify independent result plus the retained Euclidean state/counter."""
    assert record["args"] == args
    assert type(record["steps"]) is int and 0 <= record["steps"] <= 1_100_000
    independent = floor_lattice(*args, audit)
    n, m, a, b = args
    total = 0
    terminal = False
    completed_step_bit_work = 0
    for _ in range(record["steps"]):
        width = max(1, *(x.bit_length() for x in (n, m, a, b, total)))
        audit.charge("floor_state_replay", unit=256 * (width + 1)**2)
        completed_step_bit_work += 32 * (width + 1)**2
        assert not terminal
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        total += qa * n * (n - 1) // 2 + qb * n
        height = a * n + b
        if height < m:
            terminal = True
        else:
            n, b = divmod(height, m)
            m, a = a, m
    state = dict(n=n, modulus=m, slope=a, offset=b, total=total)
    if record["state"] is not None:
        assert record["state"] == state
    else:
        assert record["steps"] == 0 and record["result"] is None
    if record["result"] is not None:
        assert terminal and record["result"] == total == independent
    else:
        assert not terminal
    return independent, completed_step_bit_work


def replay_counts(result, g, beta, inventory, audit):
    assert len(result["counts"]) <= len(g["cells"])
    floor_steps, completed_floors = 0, 0
    completed_step_bit_work = 0
    completed_counts = result["progress"].get("count_completed", 0)
    assert completed_counts <= len(result["counts"]) <= completed_counts + 1
    for i, row in enumerate(result["counts"]):
        assert row["base"] == i and len(row["floor_records"]) <= 2
        lo, hi = g["cells"][i]
        offset = beta * lo + (beta - 1) // 2
        args = [[hi - lo, g["P"], beta, offset + g["P"] - endpoint]
                for endpoint in g["W_index"]]
        for j, record in enumerate(row["floor_records"]):
            if j:
                assert row["floor_records"][j - 1]["result"] is not None
            _, charge = replay_floor_record(record, args[j], audit)
            completed_step_bit_work += charge
            floor_steps += record["steps"]
            completed_floors += record["result"] is not None
        if row["inF"] is not None or row["outF"] is not None:
            assert len(row["floor_records"]) == 2
            assert all(x["result"] is not None for x in row["floor_records"])
            assert [row["outF"], row["inF"]] == inventory["counts"][i]
        else:
            assert i == len(result["counts"]) - 1 and i >= completed_counts
        if i < completed_counts:
            assert row["inF"] is not None and row["outF"] is not None
    assert result["progress"].get("floor_step_completed", 0) == floor_steps
    assert result["progress"].get("floor_sum_completed", 0) == completed_floors
    completed_atoms = [a for a in inventory["atoms"] if a["base"] < completed_counts]
    assert len(result["atoms"]) >= len(completed_atoms)
    for atom in result["atoms"]:
        assert atom["base"] < len(result["counts"])
        row = result["counts"][atom["base"]]
        assert row["inF"] is not None and row["outF"] is not None
    return completed_step_bit_work


def replay_proposals(result, g, draws, inventory, audit):
    E = len(inventory["atoms"])
    parent = list(range(2 * E))
    forest = []

    def representative(vertex):
        while parent[vertex] != vertex:
            audit.charge("forest_parent", unit=128)
            vertex = parent[vertex]
        return vertex

    schedule = [("F", -1, -1, draws["u"])]
    for draw in draws["records"][2:]:
        lo, _ = g["cells"][draw["base"]]
        schedule.append((draw["purpose"], draw["base"], draw["slot"],
                         2 * (lo + draw["rank"]) + 1))
    assert len(result["proposals"]) <= len(schedule)
    for supplied, (kind, base, slot, point) in zip(result["proposals"], schedule):
        audit.charge("proposal_replay", unit=128 * (g["n"] + 1)**2)
        x, y = ((draws["inverse"] * point % g["K"], point) if kind == "R"
                else (point, draws["beta"] * point % g["K"]))
        left = atom_label(x, g, draws["beta"], inventory, audit)
        right = atom_label(y, g, draws["beta"], inventory, audit)
        bit = inventory["atoms"][left]["bit"]
        right_base = inventory["atoms"][right]["base"]
        assert bit == int(g["W_index"][0] <= g["cells"][right_base][0]
                          and g["cells"][right_base][1] <= g["W_index"][1])
        lroot, rroot = representative(left), representative(E + right)
        fresh = lroot != rroot
        assert supplied == dict(kind=kind, base=base, slot=slot, x=x, y=y,
                                left=left, right=right, block=bit, forest_edge=fresh)
        if fresh:
            parent[max(lroot, rroot)] = min(lroot, rroot)
            forest.append([left, right])
    assert result["forest"] == forest and len(forest) <= max(0, 2 * E - 2)
    assert result["progress"].get("edge_completed", 0) == len(result["proposals"])
    blocks = []
    atoms = expected_atoms(g, inventory, result["input"]["c"])
    for bit in (0, 1):
        vertices = [a["id"] for a in atoms if a["bit"] == bit]
        vertices += [E + a["id"] for a in atoms if int(a["w"]) == bit]
        nonsmall = [i for i in vertices if not atoms[i % E]["small"]]
        blocks.append(dict(bit=bit, vertices=vertices, nonsmall=nonsmall,
                           all_connected=len({representative(i) for i in vertices}) <= 1,
                           nonsmall_connected=len({representative(i) for i in nonsmall}) <= 1))
    connectivity = dict(blocks=blocks,
                        all_connected=all(x["all_connected"] for x in blocks),
                        nonsmall_connected=all(x["nonsmall_connected"] for x in blocks))
    if result["connectivity"] is not None:
        assert len(result["proposals"]) == len(schedule)
        assert result["connectivity"] == connectivity
    return connectivity


def expected_certificate(g, inventory, c, connectivity, audit):
    atoms = expected_atoms(g, inventory, c)
    D0 = 2 * g["cells"][-1][0] - 1
    low = (g["K"] >= 32 and 1 <= D0 < g["K"] // 4 and D0 % 2 == 1
           and g["cuts"][:2] == [0, 1]
           and all(2 * hi - 1 <= D0
                   for _, hi in g["source_index"] + g["window_index"]))
    if not low:
        return None, "unsupported_low_geometry"
    if not connectivity["nonsmall_connected"]:
        return None, "nonsmall_connectivity_not_certified"
    watoms = [a["id"] for a in atoms if a["w"]]
    nonsmall = [i for i in watoms if not atoms[i]["small"]]
    if not nonsmall:
        return dict(kind="known_star", w_atoms=watoms), None
    outside = {a["bit"]: a for a in atoms if a["base"] == len(g["cells"]) - 1}
    if len(outside) != 2 or any(a["small"] for a in outside.values()):
        return None, "outside_sizes_not_certified"
    vertices = [outside[1]["id"], nonsmall[0], outside[0]["id"]]
    E = len(atoms)
    triangle = sum(1 << (i * E + j) for i in vertices for j in vertices if i != j)
    baseline, targets = coefficient_baseline(g, inventory, c, audit)
    for row in baseline + targets:
        audit.charge("triangle_zero", unit=E * E + 128)
        assert dot(triangle, row) == 0
    F = sum(1 << a["id"] for a in atoms if a["bit"])
    W = sum(1 << a["id"] for a in atoms if a["w"])
    assert dot(triangle, rectangle(F, W, E)) == 1
    return dict(kind="outside_triangle", vertices=vertices), None


def verify_pending(result, request, g=None, progression=None, draws=None, inventory=None):
    """Check the exact uncommitted input of a declared stopped operation."""
    pending = result["pending"]
    if pending is None:
        return
    kind = pending["kind"]
    stages = {"input": "input", "input_words": "input", "geometry": "geometry",
              "pair_scan": "pair_selection", "seed": "seed", "scale": "scale",
              "inverse_step": "inverse", "count": "atom_counts",
              "floor_sum": "atom_counts", "floor_step": "atom_counts",
              "atom": "atom_counts", "edge": "edges", "finalization": "finalization"}
    assert result["stage"] == stages[kind]
    N = request["N"]
    n = max(1, N.bit_length()) if type(N) is int else 0
    operations, retained = 64, 0
    if kind == "input":
        state, bits, retained = dict(N_bits=n), 4096, 16384
    elif kind == "input_words":
        state = dict(N_bits=n)
        bits, retained = 64 * (n + 256), 8 * (n + 256)
    elif kind == "geometry":
        state = dict(n=n, h=request["h"])
        bits, retained = 256 * (n + 1)**2, 1024 * (n + 256)
    elif kind == "pair_scan":
        state = dict(r=2 * len(result["pair_scan"]) + 1)
        assert state["r"] <= 15
        bits, retained = 256 * (n + 1), 16 * (n + 256)
    elif kind == "seed":
        if draws is None:
            return
        state = dict(total_bits=draws["total_bits"], draws=len(draws["records"]))
        bits = 1024 * (state["total_bits"] + n + 1024)
        retained = 8 * (state["total_bits"] + (n + 256) * state["draws"] + 4096)
    elif kind == "scale":
        if progression is None:
            return
        state = dict(t=progression["t"], r=progression["residue"])
        bits, retained = 128 * (n + 1)**2, 32 * (n + 256)
    elif kind == "inverse_step":
        row = result["inverse_records"][-1]
        previous = row["steps"][-1] if row["steps"] else dict(bits=1, value=1)
        next_bits = min(2 * previous["bits"], n)
        state = dict(label=row["label"], value=previous["value"],
                     bits=previous["bits"], next_bits=next_bits)
        bits, retained = 64 * (next_bits + 1)**2, 8 * (next_bits + 256)
    elif kind == "count":
        state = dict(base=len(result["counts"]))
        bits, retained = 128 * (n + 1)**2, 64 * (n + 256)
    elif kind == "floor_sum":
        if g is None or draws is None:
            return
        row = result["counts"][-1]
        j = len(row["floor_records"])
        assert j < 2
        lo, hi = g["cells"][row["base"]]
        offset = draws["beta"] * lo + (draws["beta"] - 1) // 2
        offset += g["P"] - g["W_index"][j]
        state = dict(n=hi - lo, modulus=g["P"], slope=draws["beta"], offset=offset)
        bits = 64 * (max(1, (hi - lo).bit_length(), offset.bit_length()) + 1)**2
        retained = 16 * (max(1, offset.bit_length()) + 256)
    elif kind == "floor_step":
        state = result["counts"][-1]["floor_records"][-1]["state"]
        width = max(1, *(x.bit_length() for x in state.values()))
        bits = 32 * (width + 1)**2
    elif kind == "atom":
        if inventory is None:
            return
        atom = inventory["atoms"][len(result["atoms"])]
        state = dict(base=atom["base"], bit=atom["bit"], mass=atom["count"],
                     next_id=len(result["atoms"]))
        bits, operations = 64 * (n + 256), 32
    elif kind == "edge":
        if draws is None or inventory is None:
            return
        i = len(result["proposals"])
        if i == 0:
            state = dict(kind="F", base=-1, slot=-1, point=draws["u"])
        else:
            draw = draws["records"][i + 1]
            point = 2 * (g["cells"][draw["base"]][0] + draw["rank"]) + 1
            state = dict(kind=draw["purpose"], base=draw["base"], slot=draw["slot"], point=point)
        E = len(inventory["atoms"])
        bits, retained = 512 * (n + E + 1)**2, 32 * (n + E + 256)
    elif kind == "finalization":
        if inventory is None:
            return
        E = len(inventory["atoms"])
        state = dict(atoms=E, edges=len(result["proposals"]))
        bits, retained = 256 * (n + E + 1)**2, 256 * (n + E + 256)
    else:
        raise AssertionError("unknown pending operation")
    assert pending == dict(kind=kind, state=state, requested_bit_work=bits,
                           requested_operations=operations, requested_retained_bits=retained)


def replay_valid_case(case, result, audit, literal=False, charge_ledger=None):
    """Schema adapter for valid requests, including retained resource prefixes.

    Constructor and malformed-input fixtures will receive a separate adapter;
    this function does not infer a truthful class value from an error status.
    """
    assert result["schema"] == "one-overlay-connectivity-v1"
    assert result["status"] in {"resource_limit", "inconclusive", "certified_no_local_gain"}
    N, h, seed = case["N"], case["h"], case["seed"]
    per_cell, c = case["proposals_per_cell"], case["c"]
    g = reference_geometry(N, h, audit)
    verify_pending(result, case, g=g)
    expected_input = dict(N=N, h=h, seed=seed, proposals_per_cell=per_cell, c=c, n=g["n"])
    if result["input"] is not None:
        assert result["input"] == expected_input
    if result["geometry"] is not None:
        expected = expected_geometry_record(g)
        assert all(key in expected and value == expected[key]
                   for key, value in result["geometry"].items())
        if result["progress"].get("geometry_completed", 0):
            assert result["geometry"] == expected
    if g["M"] < 2:
        if result["status"] != "resource_limit":
            assert result["status"] == "inconclusive"
            assert result["reason"] == "insufficient_source_mass"
            assert result["stage"] == "geometry"
        assert not result["pair_scan"] and result["scale"] is None
        return dict(outcome=result["status"], reason=result["reason"], mass=g["M"])
    progression = proposal_progressions(g, audit)
    expected_scan = [dict(r=item["residue"], A_first=item["source"]["first"],
                          A_mass=item["source"]["mass"], W_first=item["window"]["first"],
                          W_mass=item["window"]["mass"]) for item in progression["scan"]]
    assert result["pair_scan"] == expected_scan[:len(result["pair_scan"])]
    assert result["progress"].get("pair_scan_completed", 0) == len(result["pair_scan"])
    if progression["residue"] is None:
        if result["status"] != "resource_limit":
            assert result["status"] == "inconclusive" and result["reason"] == "no_eligible_pair"
            assert result["stage"] == "pair_selection"
            assert result["pair_scan"] == expected_scan
        assert result["seed_stream"] is None and not result["draws"]
        assert result["scale"] is None and not result["inverse_records"]
        assert not result["counts"] and not result["atoms"] and not result["proposals"]
        return dict(outcome=result["status"], reason=result["reason"], no_pair=True)
    draws = reference_draws(g, seed, per_cell, c, progression, audit)
    verify_pending(result, case, g=g, progression=progression, draws=draws)
    if result["seed_stream"] is not None:
        assert result["seed_stream"] == draws["stream"]
        assert result["draws"] == draws["records"]
        assert result["pair_scan"] == expected_scan
    else:
        assert not result["draws"]
    completed_inverse_steps = verify_inverse_records(result["inverse_records"], g, draws, audit)
    assert result["progress"].get("inverse_step_completed", 0) == completed_inverse_steps
    if result["scale"] is None:
        assert result["status"] == "resource_limit"
        assert not result["counts"] and not result["atoms"] and not result["proposals"]
        return dict(outcome=result["status"], reason=result["reason"], scale_complete=False)
    expected_scale = dict(t=progression["t"], r=progression["residue"], u=draws["u"],
                          v=draws["v"], beta=draws["beta"], beta_inverse=draws["inverse"],
                          u_inverse=draws["u_inverse"],
                          order_exponent=g["n"] - (2 if progression["t"] in (3, 5) else 3))
    assert result["scale"] == expected_scale
    assert len(result["inverse_records"]) == 2
    assert all(row["result"] is not None for row in result["inverse_records"])
    inventory = reference_inventory(g, draws["beta"], audit)
    verify_pending(result, case, g=g, progression=progression, draws=draws, inventory=inventory)
    atoms = expected_atoms(g, inventory, c)
    assert result["atoms"] == atoms[:len(result["atoms"])]
    floor_step_charge = replay_counts(result, g, draws["beta"], inventory, audit)
    if charge_ledger is not None:
        charge_ledger["completed_floor_step_bit_work"] = floor_step_charge
    checked = dict(outcome=result["status"], reason=result["reason"], scale_complete=True,
                   base_cells=len(g["cells"]), atoms=len(atoms), beta=draws["beta"])
    oracle = literal_oracle(g, draws["beta"], inventory, c, audit) if literal else None
    if oracle is not None:
        checked.update(reference_local_before=oracle["before"],
                       reference_local_after=oracle["after"],
                       reference_target_values=oracle["target_values"],
                       reference_components=len(oracle["components"]))
        E = len(atoms)
        for proposal in result["proposals"]:
            audit.charge("literal_proposal_edge", unit=128)
            assert E + proposal["right"] in oracle["adjacency"][proposal["left"]]
    if result["progress"].get("count_completed", 0) != len(g["cells"]):
        assert result["status"] == "resource_limit" and not result["proposals"]
        return checked
    assert result["atoms"] == atoms
    connectivity = replay_proposals(result, g, draws, inventory, audit)
    if result["connectivity"] is None:
        assert result["status"] == "resource_limit" and result["certificate"] is None
        return checked
    certificate, reason = expected_certificate(g, inventory, c, connectivity, audit)
    assert result["certificate"] == certificate and result["reason"] == reason
    assert result["stage"] == "finalization"
    assert result["status"] == ("certified_no_local_gain" if certificate else "inconclusive")
    if certificate and oracle is not None:
        assert oracle["before"] == oracle["after"]
    checked.update(certificate=certificate, connectivity=connectivity)
    return checked


def cap_dictionary(caps):
    """Independent constructor validation, with source-compatible error text."""
    if caps is None:
        return dict(PRODUCER_DEFAULT_CAPS), None
    if type(caps) is not dict or len(caps) > len(PRODUCER_DEFAULT_CAPS):
        return None, "bounded cap dictionary required"
    answer = dict(PRODUCER_DEFAULT_CAPS)
    for key, value in caps.items():
        if type(key) is not str or key not in answer:
            return None, "unknown cap"
        if type(value) is not int or not 0 <= value < 1 << 64:
            return None, "nonnegative 64-bit cap required"
        answer[key] = value
    return answer, None


def request_error(request, audit):
    N = request["N"]
    if type(N) is not int or N < 15 or N % 2 == 0:
        return "odd integer N at least fifteen required"
    n = audit.integer(N)
    for name in ("h", "seed", "proposals_per_cell", "c"):
        value = request[name]
        if type(value) is not int or not 0 <= value < 1 << 64:
            return name + " must be an unsigned 64-bit integer"
    if not 1 <= request["h"] < n:
        return "class exponent outside input width"
    if request["proposals_per_cell"] > 16 or request["c"] < 1:
        return "proposal count at most sixteen and positive c required"
    assert n <= audit.caps["max_word_bits"]
    audit.charge("request_square_root", unit=256 * (n + 1)**3)
    if 1 << request["h"] > isqrt(N):
        return "class starts above square root"
    return None


def verify_work_prefix(result, request, caps, audit):
    work, progress = result["work"], result["progress"]
    assert work["diagnostic_bit_work"] == 1_000_000
    assert work["diagnostic_payload_bits"] == 262144
    for key in ("operations", "bit_work", "certificate_bits", "payload_reserved_bits",
                "max_integer_bits"):
        assert type(work[key]) is int and work[key] >= 0
    for key, cap in (("operations", "max_operations"), ("bit_work", "max_bit_work"),
                     ("certificate_bits", "max_certificate_bits"),
                     ("payload_reserved_bits", "max_payload_bits"),
                     ("max_integer_bits", "max_integer_bits")):
        assert work[key] <= caps[cap]
    kinds = {"input", "input_words", "geometry", "pair_scan", "seed", "scale",
             "inverse_step", "count", "floor_sum", "floor_step", "atom", "edge",
             "finalization"}
    for key, value in progress.items():
        assert type(value) is int and value >= 0
        kind, suffix = key.rsplit("_", 1)
        assert kind in kinds and suffix in {"entered", "completed"}
    for kind in kinds:
        entered = progress.get(kind + "_entered", 0)
        completed = progress.get(kind + "_completed", 0)
        assert completed <= entered <= completed + 1
        if result["status"] in {"inconclusive", "certified_no_local_gain"}:
            assert entered == completed
    assert progress.get("atom_completed", 0) == len(result["atoms"])
    assert progress.get("edge_completed", 0) == len(result["proposals"])
    assert progress.get("pair_scan_completed", 0) == len(result["pair_scan"])
    expected_operations = sum(progress.get(kind + "_entered", 0) *
                              (32 if kind == "atom" else 64) for kind in kinds)
    if result["status"] == "resource_limit" and result["reason"] in PRECHARGE_CAPS:
        # All four begin guards precede every counter increment. A later
        # structural guard (for example max_atoms) has already paid begin.
        expected_operations -= result["pending"]["requested_operations"]
    assert work["operations"] == expected_operations
    audit.charge("producer_ledger_fields", len(progress) + len(work), unit=256)
    if result["status"] != "resource_limit":
        assert result["rejected"] is None
        if result["status"] != "invalid":
            assert result["pending"] is None
        return
    assert result["certificate"] is None
    rejected = result["rejected"]
    assert rejected["cap"] == result["reason"] and rejected["cap"] in caps
    assert rejected["limit"] == caps[rejected["cap"]]
    assert type(rejected["requested"]) is int and rejected["requested"] > rejected["limit"]
    pending = result["pending"]
    assert pending is not None and pending["kind"] in kinds
    for key in ("requested_bit_work", "requested_operations", "requested_retained_bits"):
        assert type(pending[key]) is int and pending[key] >= 0
    cap = rejected["cap"]
    precharges = (("max_operations", "operations", "requested_operations"),
                  ("max_bit_work", "bit_work", "requested_bit_work"),
                  ("max_certificate_bits", "certificate_bits", "requested_retained_bits"),
                  ("max_payload_bits", "payload_reserved_bits", "requested_retained_bits"))
    if cap in {item[0] for item in precharges}:
        for cap_name, work_name, pending_name in precharges:
            proposed = work[work_name] + pending[pending_name]
            if cap_name == cap:
                assert rejected["requested"] == proposed
                break
            assert proposed <= caps[cap_name]
    else:
        counters = {"max_scale_proposals": "scale_entered",
                    "max_edge_proposals": "edge_entered",
                    "max_floor_sum_calls": "floor_sum_entered",
                    "max_floor_steps": "floor_step_entered",
                    "max_inverse_steps": "inverse_step_entered",
                    "max_finalizations": "finalization_entered"}
        if cap in counters:
            assert rejected["requested"] == progress[counters[cap]]
        elif cap == "max_atoms":
            assert rejected["requested"] == len(result["atoms"]) + 1
            assert pending["kind"] == "atom"
            assert pending["state"]["next_id"] == len(result["atoms"])
        elif cap == "max_base_cells":
            assert rejected["requested"] == len(result["geometry"]["cells"])
        elif cap == "max_seed_bits":
            assert rejected["requested"] == pending["state"]["total_bits"]
        elif cap == "max_input_bits":
            assert type(request["N"]) is int
            assert rejected["requested"] == max(1, request["N"].bit_length())
        elif cap == "max_integer_bits":
            n = max(1, request["N"].bit_length())
            assert pending["kind"] == "input_words"
            initial = 4 * (n + 1)
            if initial > caps[cap]:
                assert rejected["requested"] == initial
            else:
                assert rejected["requested"] == max(max(1, x.bit_length()) for x in (
                    request["N"], request["h"], request["seed"],
                    request["proposals_per_cell"], request["c"]))
        else:
            raise AssertionError("unclassified producer rejection")


def verify_selected_charges(result, request, audit, completed_floor_step_bit_work=0):
    """Reconstruct the source's selected bit-work and retention precharges.

    This audits the declared accounting model exactly, not CPU time or RSS.
    Floor-step widths come from the already checked Euclidean state replay;
    no extra counting oracle is called here. Diagnostic allowances are fixed
    and checked separately, outside these four selected work counters.
    """
    work, progress, pending = result["work"], result["progress"], result["pending"]
    N = request["N"]
    n = max(1, N.bit_length()) if type(N) is int else 0
    E = len(result["atoms"])
    records = sum(len(row["floor_records"]) for row in result["counts"])
    inverse_steps = sum(len(row["steps"]) for row in result["inverse_records"])
    audit.reserve(16384)
    audit.charge("selected_charge_replay", 32 + records + inverse_steps,
                 unit=512 * (n + E + 256)**2)
    bits, retained = 0, 0
    fixed = {
        "input": (4096, 16384),
        "input_words": (64 * (n + 256), 8 * (n + 256)),
        "geometry": (256 * (n + 1)**2, 1024 * (n + 256)),
        "pair_scan": (256 * (n + 1), 16 * (n + 256)),
        "scale": (128 * (n + 1)**2, 32 * (n + 256)),
        "count": (128 * (n + 1)**2, 64 * (n + 256)),
        "atom": (64 * (n + 256), 0),
        "edge": (512 * (n + E + 1)**2, 32 * (n + E + 256)),
        "finalization": (256 * (n + E + 1)**2, 256 * (n + E + 256)),
    }
    for kind, (bit_charge, retention_charge) in fixed.items():
        entered = progress.get(kind + "_entered", 0)
        bits += entered * bit_charge
        retained += entered * retention_charge
    assert progress.get("input_entered", 0) == 1
    for kind in ("input_words", "geometry", "seed", "scale", "finalization"):
        assert progress.get(kind + "_entered", 0) <= 1

    if progress.get("seed_entered", 0):
        if result["seed_stream"] is not None:
            total_bits = result["seed_stream"]["total_bits"]
            draw_count = len(result["draws"])
        else:
            assert pending["kind"] == "seed"
            total_bits, draw_count = pending["state"]["total_bits"], pending["state"]["draws"]
        bits += 1024 * (total_bits + n + 1024)
        retained += 8 * (total_bits + (n + 256) * draw_count + 4096)

    entered_inverse_steps = 0
    for row in result["inverse_records"]:
        for step in row["steps"]:
            width = step["bits"]
            bits += 64 * (width + 1)**2
            retained += 8 * (width + 256)
            entered_inverse_steps += 1
    if pending is not None and pending["kind"] == "inverse_step":
        width = pending["state"]["next_bits"]
        bits += 64 * (width + 1)**2
        retained += 8 * (width + 256)
        entered_inverse_steps += 1
    assert entered_inverse_steps == progress.get("inverse_step_entered", 0)

    entered_floors = 0
    for row in result["counts"]:
        for record in row["floor_records"]:
            length, _, _, offset = record["args"]
            bits += 64 * (max(1, length.bit_length(), offset.bit_length()) + 1)**2
            retained += 16 * (max(1, offset.bit_length()) + 256)
            entered_floors += 1
    if pending is not None and pending["kind"] == "floor_sum":
        state = pending["state"]
        length, offset = state["n"], state["offset"]
        bits += 64 * (max(1, length.bit_length(), offset.bit_length()) + 1)**2
        retained += 16 * (max(1, offset.bit_length()) + 256)
        entered_floors += 1
    assert entered_floors == progress.get("floor_sum_entered", 0)

    bits += completed_floor_step_bit_work
    entered_floor_steps = progress.get("floor_step_completed", 0)
    if pending is not None and pending["kind"] == "floor_step":
        width = max(1, *(value.bit_length() for value in pending["state"].values()))
        bits += 32 * (width + 1)**2
        entered_floor_steps += 1
    assert entered_floor_steps == progress.get("floor_step_entered", 0)

    if result["status"] == "resource_limit" and result["reason"] in PRECHARGE_CAPS:
        bits -= pending["requested_bit_work"]
        retained -= pending["requested_retained_bits"]
    assert work["bit_work"] == bits
    assert work["certificate_bits"] == work["payload_reserved_bits"] == retained
    audit.release(16384)


def verify_result(result, request, audit, literal=False):
    """Public validator entry point for the separately owned gated driver.

    The driver archives raw results before calling this function. An internal
    error or a failed assertion is a phase failure, never an accepted control.
    Requests and decoded files must be bounded before entry; numerical phases
    remain forbidden until the complete source/protocol review and declaration.
    """
    assert type(result) is dict and type(request) is dict
    assert result["schema"] == "one-overlay-connectivity-v1"
    if result["status"] == "internal_error":
        raise AssertionError("retained producer internal error is a phase failure")
    assert result["status"] in {"invalid", "resource_limit", "inconclusive",
                                "certified_no_local_gain"}
    assert (result["certificate"] is not None) == (result["status"] == "certified_no_local_gain")
    normalized = dict(request)
    normalized.setdefault("proposals_per_cell", 16)
    normalized.setdefault("c", 8)
    caps, error = cap_dictionary(normalized.get("caps"))
    if error is not None:
        assert result["status"] == "invalid" and result["reason"] == error
        assert result["caps"] is None and result["input"] is None
        assert result["geometry"] is None and result["certificate"] is None
        assert result["work"] == dict(diagnostic_bit_work=1_000_000,
                                      diagnostic_payload_bits=262144)
        assert result["progress"] is None and result["pending"] is None
        assert result["rejected"] is None
        for key in ("pair_scan", "draws", "inverse_records", "counts", "atoms", "proposals", "forest"):
            assert result[key] == []
        return dict(outcome="invalid", reason=error, constructor=True)
    assert result["caps"] == caps
    verify_work_prefix(result, normalized, caps, audit)
    verify_pending(result, normalized)
    charge_ledger = dict(completed_floor_step_bit_work=0)

    def finish(report):
        verify_selected_charges(result, normalized, audit, **charge_ledger)
        report["selected_charges_exact"] = True
        return report

    if result["status"] == "invalid":
        error = request_error(normalized, audit)
        assert error is not None and result["reason"] == error
        assert result["certificate"] is None and not result["counts"] and not result["proposals"]
        return finish(dict(outcome="invalid", reason=error, constructor=False))
    if result["input"] is None and result["geometry"] is None:
        assert result["status"] == "resource_limit" and result["stage"] == "input"
        assert result["pending"]["kind"] in {"input", "input_words"}
        for key in ("pair_scan", "draws", "inverse_records", "counts", "atoms", "proposals", "forest"):
            assert result[key] == []
        return finish(dict(outcome="resource_limit", reason=result["reason"], input_complete=False))
    assert request_error(normalized, audit) is None
    return finish(replay_valid_case(normalized, result, audit, literal=literal,
                                    charge_ledger=charge_ledger))


def main():
    raise RuntimeError("source-only draft: schema, controls and bindings not frozen")


if __name__ == "__main__":
    main()
