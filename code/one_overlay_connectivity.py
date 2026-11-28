"""Bounded coefficient certificates for one modular overlay.

No arithmetic experiment runs at import. This module returns either a
conditional no-local-gain certificate or a retained inconclusive prefix.
Its logical storage and classical bit-work charges are conservative
accounting quantities, not CPU/RSS measurements.
"""
import bisect
import hashlib
import math


SCHEMA = "one-overlay-connectivity-v1"
DEFAULT_CAPS = {
    "max_input_bits": 8192,
    "max_integer_bits": 32768,
    "max_base_cells": 9,
    "max_atoms": 18,
    "max_scale_proposals": 1,
    "max_edge_proposals": 289,
    "max_seed_bits": 3_000_000,
    "max_floor_sum_calls": 128,
    "max_floor_steps": 1_100_000,
    "max_inverse_steps": 64,
    "max_finalizations": 1,
    "max_operations": 10_000_000,
    "max_bit_work": 10**14,
    "max_payload_bits": 200_000_000,
    "max_certificate_bits": 100_000_000,
}


class Resource(Exception):
    pass


class Meter:
    def __init__(self, caps):
        self.caps = dict(DEFAULT_CAPS)
        if caps is not None:
            if type(caps) is not dict or len(caps) > len(DEFAULT_CAPS):
                raise ValueError("bounded cap dictionary required")
            for key, value in caps.items():
                if type(key) is not str or key not in DEFAULT_CAPS:
                    raise ValueError("unknown cap")
                if type(value) is not int or not 0 <= value < 2**64:
                    raise ValueError("nonnegative 64-bit cap required")
                self.caps[key] = value
        self.work = dict(operations=0, bit_work=0, certificate_bits=0,
                         payload_reserved_bits=0, max_integer_bits=0,
                         diagnostic_bit_work=1_000_000,
                         diagnostic_payload_bits=262144)
        self.progress = {}
        self.pending = None
        self.rejected = None
        self.stage = "input"

    def guard(self, key, value):
        if value > self.caps[key]:
            self.rejected = dict(cap=key, requested=value, limit=self.caps[key])
            raise Resource(key)

    def begin(self, kind, state, *, bits, operations=64, retained=0):
        self.progress[kind + "_entered"] = self.progress.get(kind + "_entered", 0) + 1
        self.pending = dict(kind=kind, state=state, requested_bit_work=bits,
                            requested_operations=operations, requested_retained_bits=retained)
        self.guard("max_operations", self.work["operations"] + operations)
        self.guard("max_bit_work", self.work["bit_work"] + bits)
        self.guard("max_certificate_bits", self.work["certificate_bits"] + retained)
        self.guard("max_payload_bits", self.work["payload_reserved_bits"] + retained)
        self.work["operations"] += operations
        self.work["bit_work"] += bits
        self.work["certificate_bits"] += retained
        self.work["payload_reserved_bits"] += retained

    def complete(self, kind):
        self.progress[kind + "_completed"] = self.progress.get(kind + "_completed", 0) + 1
        self.pending = None

    def words(self, *values):
        width = max((max(1, x.bit_length()) for x in values), default=1)
        self.guard("max_integer_bits", width)
        self.work["max_integer_bits"] = max(self.work["max_integer_bits"], width)
        return width


def _inverse(a, n, meter, records, label):
    """Newton inversion at doubled precision; every entered step is retained."""
    value, width = 1, 1
    row = dict(label=label, a=a, target_bits=n, steps=[], result=None)
    records.append(row)
    while width < n:
        next_width = min(2 * width, n)
        meter.stage = "inverse"
        meter.begin("inverse_step", dict(label=label, value=value, bits=width,
                    next_bits=next_width), bits=64 * (next_width + 1)**2,
                    retained=8 * (next_width + 256))
        meter.guard("max_inverse_steps", meter.progress["inverse_step_entered"])
        mask = (1 << next_width) - 1
        reduced = a & mask
        product = reduced * value
        value = (value * (2 - product)) & mask
        meter.words(mask, reduced, product, value)
        width = next_width
        row["steps"].append(dict(bits=width, value=value))
        meter.complete("inverse_step")
    row["result"] = value
    return value


def _floor_sum(n, modulus, slope, offset, meter, records):
    """Euclidean floor sum, with an exact partial state on resource exit."""
    meter.stage = "atom_counts"
    meter.begin("floor_sum", dict(n=n, modulus=modulus, slope=slope, offset=offset),
                bits=64 * (max(1, n.bit_length(), offset.bit_length()) + 1)**2,
                retained=16 * (max(1, offset.bit_length()) + 256))
    meter.guard("max_floor_sum_calls", meter.progress["floor_sum_entered"])
    row = dict(args=[n, modulus, slope, offset], steps=0, state=None, result=None)
    records.append(row)
    total = 0
    while True:
        state = dict(n=n, modulus=modulus, slope=slope, offset=offset, total=total)
        row["state"] = state
        width = meter.words(n, modulus, slope, offset, total)
        meter.begin("floor_step", state, bits=32 * (width + 1)**2)
        meter.guard("max_floor_steps", meter.progress["floor_step_entered"])
        qa, slope = divmod(slope, modulus)
        qb, offset = divmod(offset, modulus)
        total += qa * n * (n - 1) // 2 + qb * n
        height = slope * n + offset
        meter.words(total, height)
        row["steps"] += 1
        meter.complete("floor_step")
        if height < modulus:
            row["state"] = dict(n=n, modulus=modulus, slope=slope,
                                offset=offset, total=total)
            row["result"] = total
            meter.complete("floor_sum")
            return total
        n, offset = divmod(height, modulus)
        modulus, slope = slope, modulus


def _ap(lo, hi, residue):
    first = lo + (residue - lo) % 16
    return first, max(0, (hi - first) // 16 + 1)


def one_overlay_certificate(N, h, seed, proposals_per_cell=16, c=8, caps=None):
    result = dict(schema=SCHEMA, input=None, status=None, reason=None, stage="input",
                  caps=None, work=None, progress=None, pending=None, rejected=None, geometry=None,
                  pair_scan=[], seed_stream=None, draws=[], scale=None,
                  inverse_records=[], counts=[], atoms=[], proposals=[], forest=[],
                  connectivity=None, certificate=None,
                  scope="Coefficient no-local-gain certificate for the named baseline and "
                        "complete beta/inverse-beta menus; no factor or target value is returned.")
    try:
        meter = Meter(caps)
    except ValueError as error:
        result.update(status="invalid", reason=str(error),
                      work=dict(diagnostic_bit_work=1_000_000, diagnostic_payload_bits=262144))
        return result
    result["caps"] = meter.caps
    n = max(1, N.bit_length()) if type(N) is int else 0
    try:
        meter.begin("input", dict(N_bits=n), bits=4096, retained=16384)
        if type(N) is not int or N < 15:
            raise ValueError("odd integer N at least fifteen required")
        meter.guard("max_input_bits", n)
        meter.begin("input_words", dict(N_bits=n), bits=64 * (n + 256),
                    retained=8 * (n + 256))
        meter.guard("max_integer_bits", 4 * (n + 1))
        if N % 2 == 0:
            raise ValueError("odd integer N at least fifteen required")
        for name, value in (("h", h), ("seed", seed), ("proposals_per_cell", proposals_per_cell), ("c", c)):
            if type(value) is not int or not 0 <= value < 2**64:
                raise ValueError(name + " must be an unsigned 64-bit integer")
        if not 1 <= h < n:
            raise ValueError("class exponent outside input width")
        if proposals_per_cell > 16 or c < 1:
            raise ValueError("proposal count at most sixteen and positive c required")
        meter.words(N, h, seed, proposals_per_cell, c)
        result["input"] = dict(N=N, h=h, seed=seed,
                               proposals_per_cell=proposals_per_cell, c=c, n=n)
        meter.complete("input_words")
        meter.complete("input")

        meter.stage = "geometry"
        meter.begin("geometry", dict(n=n, h=h), bits=256 * (n + 1)**2,
                    retained=1024 * (n + 256))
        K, P, L = 1 << n, 1 << (n - 1), 1 << h
        S = math.isqrt(N)
        if L > S:
            raise ValueError("class starts above square root")
        R = min(2 * L - 1, S)
        first = L | 1
        M = max(0, (R - first) // 2 + 1)
        g = dict(n=n, K=K, P=P, source_domain=[L, R], mass=M)
        result["geometry"] = g
        if M < 2:
            meter.complete("geometry")
            result.update(status="inconclusive", reason="insufficient_source_mass")
            return result
        j = (M + 1) // 2
        cut = first + 2 * j - 1
        source = [[L, cut - 1], [cut, R]]
        windows = [[(N + hi - 1) // hi, N // lo] for lo, hi in source]
        wlo, whi = windows[1][0] // 2, (windows[1][1] + 1) // 2
        cuts = {0, 1, P}
        for lo, hi in source + windows:
            cuts.update((lo // 2, (hi + 1) // 2))
        cuts = sorted(cuts)
        cells = [dict(id=i, lo=a, hi=b, w=(wlo <= a and b <= whi))
                 for i, (a, b) in enumerate(zip(cuts, cuts[1:])) if a < b]
        g.update(cut=cut, source=source, windows=windows, w_index=[wlo, whi],
                 cuts=cuts, cells=cells, D0=2 * cells[-1]["lo"] - 1)
        meter.guard("max_base_cells", len(cells))
        meter.words(K, P, L, R, cut)
        meter.complete("geometry")

        meter.stage = "pair_selection"
        t = {1: 9, 3: 3, 5: 5, 7: 7}[N % 8]
        selected = None
        for r in range(1, 16, 2):
            meter.begin("pair_scan", dict(r=r), bits=256 * (n + 1),
                        retained=16 * (n + 256))
            af, am = _ap(*source[1], r)
            bf, bm = _ap(*windows[1], (t * r) % 16)
            result["pair_scan"].append(dict(r=r, A_first=af, A_mass=am,
                                            W_first=bf, W_mass=bm))
            meter.complete("pair_scan")
            if am and bm:
                selected = r, af, am, bf, bm
                break
        if selected is None:
            result.update(status="inconclusive", reason="no_eligible_pair")
            return result
        r, af, am, bf, bm = selected
        schedule = [("S", -1, -1, am.bit_length() - 1),
                    ("T", -1, -1, bm.bit_length() - 1)]
        for side in ("L", "R"):
            for cell in cells:
                for slot in range(proposals_per_cell):
                    schedule.append((side, cell["id"], slot,
                                     (cell["hi"] - cell["lo"]).bit_length() - 1))
        total_bits = sum(item[3] for item in schedule)
        meter.stage = "seed"
        meter.begin("seed", dict(total_bits=total_bits, draws=len(schedule)),
                    bits=1024 * (total_bits + n + 1024),
                    retained=8 * (total_bits + (n + 256) * len(schedule) + 4096))
        meter.guard("max_seed_bits", total_bits)
        raw_N = N.to_bytes((n + 7) // 8, "big")
        message = (SCHEMA.encode("ascii") + b"\x00" +
                   len(raw_N).to_bytes(8, "big") + raw_N +
                   b"".join(value.to_bytes(8, "big") for value in
                            (h, seed, proposals_per_cell, c)))
        stream = hashlib.shake_256(message).digest((total_bits + 7) // 8)
        result["seed_stream"] = dict(total_bits=total_bits, bytes=len(stream),
                                    message_sha256=hashlib.sha256(message).hexdigest(),
                                    stream_sha256=hashlib.sha256(stream).hexdigest())
        # Byte slices keep each rank extraction linear in its own byte length.
        cursor = 0
        for purpose, base, slot, width in schedule:
            left, right = cursor // 8, (cursor + width + 7) // 8
            chunk = int.from_bytes(stream[left:right], "big")
            rank = ((chunk >> (8 * right - cursor - width)) & ((1 << width) - 1)
                    if width else 0)
            result["draws"].append(dict(purpose=purpose, base=base, slot=slot,
                                       offset=cursor, bits=width, rank=rank))
            cursor += width
        meter.complete("seed")

        meter.stage = "scale"
        meter.begin("scale", dict(t=t, r=r), bits=128 * (n + 1)**2,
                    retained=32 * (n + 256))
        meter.guard("max_scale_proposals", meter.progress["scale_entered"])
        u = af + 16 * result["draws"][0]["rank"]
        v = bf + 16 * result["draws"][1]["rank"]
        ui = _inverse(u, n, meter, result["inverse_records"], "u")
        beta = v * ui % K
        bi = _inverse(beta, n, meter, result["inverse_records"], "beta")
        if beta * u % K != v or beta % 16 != t or beta * bi % K != 1:
            raise ArithmeticError("scale identity failed")
        result["scale"] = dict(t=t, r=r, u=u, v=v, beta=beta,
                               beta_inverse=bi, u_inverse=ui,
                               order_exponent=n - (2 if t in (3, 5) else 3))
        meter.complete("scale")

        offset0 = (beta - 1) // 2
        for cell in cells:
            meter.stage = "atom_counts"
            meter.begin("count", dict(base=cell["id"]), bits=128 * (n + 1)**2,
                        retained=64 * (n + 256))
            row = dict(base=cell["id"], floor_records=[], inF=None, outF=None)
            result["counts"].append(row)
            length = cell["hi"] - cell["lo"]
            offset = beta * cell["lo"] + offset0
            a = _floor_sum(length, P, beta, offset + P - wlo,
                           meter, row["floor_records"])
            b = _floor_sum(length, P, beta, offset + P - whi,
                           meter, row["floor_records"])
            inside = a - b
            if not 0 <= inside <= length:
                raise ArithmeticError("atom count outside base mass")
            row.update(inF=inside, outF=length - inside)
            for bit, mass in ((0, length - inside), (1, inside)):
                if mass:
                    meter.begin("atom", dict(base=cell["id"], bit=bit, mass=mass,
                                next_id=len(result["atoms"])), bits=64 * (n + 256),
                                operations=32)
                    meter.guard("max_atoms", len(result["atoms"]) + 1)
                    result["atoms"].append(dict(id=len(result["atoms"]), base=cell["id"],
                        bit=bit, mass=mass, small=mass <= c, w=cell["w"]))
                    meter.complete("atom")
            meter.complete("count")
        atoms = result["atoms"]
        E = len(atoms)
        atom_index = {(a["base"], a["bit"]): a["id"] for a in atoms}
        if sum(a["mass"] for a in atoms) != P or sum(
                a["mass"] for a in atoms if a["bit"]) != whi - wlo:
            raise ArithmeticError("full atom mass identity failed")

        def label(x):
            idx = x // 2
            base = bisect.bisect_right(cuts, idx) - 1
            bit = int(wlo <= (beta * x % K) // 2 < whi)
            return atom_index[(base, bit)]

        parent = list(range(2 * E))

        def root(x):
            while parent[x] != x:
                x = parent[x]
            return x

        pending_points = [("F", -1, -1, u)]
        for draw in result["draws"][2:]:
            cell = cells[draw["base"]]
            pending_points.append((draw["purpose"], draw["base"], draw["slot"],
                                   2 * (cell["lo"] + draw["rank"]) + 1))
        for kind, base, slot, point in pending_points:
            meter.stage = "edges"
            meter.begin("edge", dict(kind=kind, base=base, slot=slot, point=point),
                        bits=512 * (n + E + 1)**2, retained=32 * (n + E + 256))
            meter.guard("max_edge_proposals", meter.progress["edge_entered"])
            if kind == "R":
                y, x = point, bi * point % K
            else:
                x, y = point, beta * point % K
            left, right = label(x), label(y)
            block = atoms[left]["bit"]
            if block != int(atoms[right]["w"]):
                raise ArithmeticError("forced block mismatch")
            lroot, rroot = root(left), root(E + right)
            fresh = lroot != rroot
            if fresh:
                parent[max(lroot, rroot)] = min(lroot, rroot)
                result["forest"].append([left, right])
            result["proposals"].append(dict(kind=kind, base=base, slot=slot, x=x, y=y,
                                            left=left, right=right, block=block,
                                            forest_edge=fresh))
            meter.complete("edge")

        meter.stage = "finalization"
        meter.begin("finalization", dict(atoms=E, edges=len(result["proposals"])),
                    bits=256 * (n + E + 1)**2, retained=256 * (n + E + 256))
        meter.guard("max_finalizations", meter.progress["finalization_entered"])
        blocks = []
        for bit in (0, 1):
            vertices = [a["id"] for a in atoms if a["bit"] == bit] + [
                E + a["id"] for a in atoms if int(a["w"]) == bit]
            nonsmall = [i for i in vertices if not atoms[i % E]["small"]]
            blocks.append(dict(bit=bit, vertices=vertices, nonsmall=nonsmall,
                               all_connected=len({root(i) for i in vertices}) <= 1,
                               nonsmall_connected=len({root(i) for i in nonsmall}) <= 1))
        result["connectivity"] = dict(blocks=blocks,
            all_connected=all(b["all_connected"] for b in blocks),
            nonsmall_connected=all(b["nonsmall_connected"] for b in blocks))
        reason = None
        certificate = None
        D0 = g["D0"]
        low_hypotheses = (K >= 32 and 1 <= D0 < K // 4 and D0 % 2 == 1 and
                          cuts[:2] == [0, 1] and
                          all(hi - int(hi % 2 == 0) <= D0 for _, hi in source + windows))
        if not low_hypotheses:
            reason = "unsupported_low_geometry"
        elif not result["connectivity"]["nonsmall_connected"]:
            reason = "nonsmall_connectivity_not_certified"
        else:
            watoms = [a["id"] for a in atoms if a["w"]]
            nonsmallw = [i for i in watoms if not atoms[i]["small"]]
            if not nonsmallw:
                certificate = dict(kind="known_star", w_atoms=watoms)
            else:
                outside = {a["bit"]: a for a in atoms if a["base"] == len(cells) - 1}
                if (len(outside) != 2 or any(a["small"] for a in outside.values())):
                    reason = "outside_sizes_not_certified"
                else:
                    certificate = dict(kind="outside_triangle",
                        vertices=[outside[1]["id"], nonsmallw[0], outside[0]["id"]])
        result["certificate"] = certificate
        result.update(status="certified_no_local_gain" if certificate else "inconclusive",
                      reason=reason)
        meter.complete("finalization")
    except Resource as error:
        result.update(status="resource_limit", reason=str(error), certificate=None)
    except ValueError as error:
        result.update(status="invalid", reason=str(error), certificate=None)
    except Exception as error:
        result.update(status="internal_error", reason="unexpected_exception",
                      exception_type=type(error).__name__[:64], certificate=None)
    finally:
        result.update(stage=meter.stage, work=meter.work, progress=meter.progress,
                      pending=meter.pending, rejected=meter.rejected)
    return result
