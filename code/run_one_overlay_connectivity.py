"""Disabled, bounded metadata and control driver for one-overlay certificates.

Only the four explicitly gated CLI stages may invoke work. Preparation and
declaration never call the producer or arithmetic reference. All paths are
fresh and immutable; producer objects are persisted before verification.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import tempfile
import time

import one_overlay_connectivity as subject
import check_one_overlay_connectivity as reference


READY = True
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "code/results"
STEM = "one-overlay-connectivity"
PREPARATION = RESULTS / (STEM + "-preparation.json")
DECLARATION = RESULTS / (STEM + "-declaration.json")
SOURCES = ("code/one_overlay_connectivity.py",
           "code/check_one_overlay_connectivity.py",
           "code/run_one_overlay_connectivity.py")
PLAN = "notes/one-overlay-connectivity-controls-plan.md"
FIXTURES = {
    "code/fixtures/orders-inputs.json":
        "8272fd5ec84c4cfc96b850a6b55d43dad72ee83e095aa6c2ed571fc9abf52af2",
    "code/results/prefix-parity-reduction-checks.json":
        "8fdefd9d360619b40f16f18a0e34d45dafc7cc16e914a7c07dd237daf0d737fc",
}
IO_CAPS = dict(metadata_bytes=8 << 20, case_bytes=128 << 20,
               phase_output_bytes=2 << 30, failure_bytes=8 << 20,
               max_bit_work=10**17, max_operations=10**9,
               max_live_bits=1 << 37, max_json_nodes=2_000_000,
               max_json_depth=64, max_integer_bits=12288,
               max_integer_digits=4096)
PROTOCOL = dict(schema="one-overlay-controls-v1", small_calls=34, large_calls=4,
                max_producer_bit_work=4 * 10**15,
                parent_entry_bits=1_048_576, recipe_bits=10**10,
                persistent_summary_bits=16_000_000,
                emergency_bit_work=10**17, emergency_bytes=128 << 20,
                final_capsule_bit_work=10**15, no_retries=True)
SMALL = ((899, 4, 29, 31), (1591, 5, 37, 43), (2021, 5, 43, 47),
         (2491, 5, 47, 53), (3953, 5, 59, 67), (4087, 5, 61, 67))


class Limit(RuntimeError):
    pass


class IO(Counter):
    """Separate conservative selected IO/conversion work and live storage."""
    def __init__(self, *, work=None, output=None):
        super().__init__()
        self.work_limit = IO_CAPS["max_bit_work"] if work is None else work
        self.output_limit = IO_CAPS["phase_output_bytes"] if output is None else output
        self.active = None

    def charge(self, key, amount=1, unit=1):
        assert type(amount) is int and type(unit) is int and min(amount, unit) >= 0
        self[key] += amount
        self["operations"] += amount
        self["bit_work"] += amount * unit
        if self["operations"] > IO_CAPS["max_operations"]:
            raise Limit("io_operations")
        if self["bit_work"] > self.work_limit:
            raise Limit("io_bit_work")

    def reserve(self, bits):
        self.charge("storage_reservation", unit=bits + 128)
        if self["live_bits"] + bits > IO_CAPS["max_live_bits"]:
            raise Limit("io_live_bits")
        self["live_bits"] += bits
        self["peak_bits"] = max(self["peak_bits"], self["live_bits"])

    def release_to(self, mark):
        assert 0 <= mark <= self["live_bits"]
        self["live_bits"] = mark

    def release(self, bits):
        assert 0 <= bits <= self["live_bits"]
        self["live_bits"] -= bits


def relative(path):
    return str(path.relative_to(ROOT))


def fresh(path):
    if path.exists():
        raise Limit("destination_exists:" + str(path.name))


def bound_json(value, io, limit):
    """Bound before encoding; fixed-depth iterator frames avoid a wide stack."""
    total, nodes = 0, 0
    stack = [iter((value,))]
    while stack:
        try:
            item = next(stack[-1])
        except StopIteration:
            stack.pop()
            continue
        nodes += 1
        if nodes > IO_CAPS["max_json_nodes"]:
            raise Limit("json_nodes")
        kind = type(item)
        if item is None or kind is bool:
            size = 5
        elif kind is int:
            width = max(1, item.bit_length())
            if width > IO_CAPS["max_integer_bits"]:
                raise Limit("json_integer_bits")
            io.charge("integer_encoding_bound", unit=64 * (width + 1)**2)
            size = width + 3
        elif kind is float:
            if not math.isfinite(item):
                raise Limit("json_nonfinite")
            size = 32
        elif kind is str:
            size = 12 * len(item) + 2
        elif kind is list:
            size = 2 + len(item)
            if len(item) > IO_CAPS["max_json_nodes"]:
                raise Limit("json_list_length")
            stack.append(iter(item))
        elif kind is dict:
            size = 2 + 2 * len(item)
            if len(item) > IO_CAPS["max_json_nodes"]:
                raise Limit("json_dictionary_length")
            for key in item:
                if type(key) is not str:
                    raise Limit("json_dictionary_key")
                size += 12 * len(key) + 2
            stack.append(iter(item.values()))
        else:
            raise Limit("json_shape")
        io.charge("json_nodes", unit=64 * (size + 1))
        total += size
        if total > limit:
            raise Limit("json_record_bound")
        if len(stack) > IO_CAPS["max_json_depth"]:
            raise Limit("json_depth")
    return total


def encode(value, io, limit):
    upper = bound_json(value, io, limit)
    io.reserve(32 * (upper + 1024))
    io.charge("json_encoding_bound", upper, 128)
    data = (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")
    if len(data) > upper + 1 or len(data) > limit:
        raise Limit("encoded_record_bytes")
    return data


def decode(data, io, limit):
    if len(data) > limit:
        raise Limit("decoded_file_bytes")
    # This arena remains live until the caller releases its case/load mark.
    io.reserve(512 * (len(data) + 1024))
    io.charge("decoded_input_bytes", len(data), 256)

    def integer(token):
        if len(token) > IO_CAPS["max_integer_digits"]:
            raise Limit("decoded_integer_digits")
        io.charge("integer_conversion", unit=64 * (4 * len(token) + 1)**2)
        return int(token)

    def floating(token):
        if len(token) > 128:
            raise Limit("decoded_float_digits")
        io.charge("float_conversion", unit=16384)
        value = float(token)
        if not math.isfinite(value):
            raise Limit("decoded_nonfinite")
        return value

    value = json.loads(data, parse_int=integer, parse_float=floating,
                       parse_constant=lambda _: (_ for _ in ()).throw(Limit("json_constant")))
    bound_json(value, io, limit)
    return value


def binding(path, io, limit=None):
    limit = IO_CAPS["metadata_bytes"] if limit is None else limit
    io.active = dict(kind="binding", path=relative(path), read_bytes=0)
    size = path.stat().st_size
    if size > limit:
        raise Limit("binding_file_bytes")
    io.charge("hash_file_bytes", size + 1, 256)
    scratch = 8 * (min(size + 1, 65536) + 1024)
    io.reserve(scratch)
    digest = hashlib.sha256()
    count = 0
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(min(65536, limit - count + 1))
            if not chunk:
                break
            count += len(chunk)
            if count > limit:
                raise Limit("binding_file_growth")
            digest.update(chunk)
            io.active.update(read_bytes=count, prefix_sha256=digest.hexdigest())
    if count != size:
        raise Limit("binding_file_changed")
    chunk = None
    io.release(scratch)
    io.active = None
    return dict(path=relative(path), bytes=count, sha256=digest.hexdigest())


def load(path, io, limit=None):
    limit = IO_CAPS["metadata_bytes"] if limit is None else limit
    io.active = dict(kind="load", path=relative(path))
    size = path.stat().st_size
    if size > limit:
        raise Limit("input_file_bytes")
    raw_bits = 8 * (size + 1025)
    io.reserve(raw_bits)
    io.charge("input_file_bytes", size + 1, 128)
    with path.open("rb") as handle:
        data = handle.read(size + 1)
    if len(data) != size:
        raise Limit("input_file_changed")
    value = decode(data, io, limit)
    data = None
    io.release(raw_bits)
    io.active = None
    return value


def write(path, value, io, limit=None):
    limit = IO_CAPS["metadata_bytes"] if limit is None else limit
    fresh(path)
    io.active = dict(kind="encode", path=relative(path))
    mark = io["live_bits"]
    data = encode(value, io, limit)
    io.charge("output_attempt_bytes", len(data), 256)
    if io["emitted_bytes"] + len(data) > io.output_limit:
        raise Limit("phase_output_bytes")
    io.active = dict(kind="write", path=relative(path), requested_bytes=len(data))
    with path.open("xb") as handle:
        if handle.write(data) != len(data):
            raise OSError("short JSON write")
    io["emitted_bytes"] += len(data)
    io.charge("hash_output_bytes", len(data), 256)
    result = dict(path=relative(path), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    data = None
    io.release_to(mark)
    io.active = None
    return result


def sources(io):
    return {name: binding(ROOT / name, io) for name in SOURCES + (PLAN,)}


def request(N=899, h=4, seed=0, **changes):
    value = dict(N=N, h=h, seed=seed, proposals_per_cell=16, c=8, caps=None)
    value.update(changes)
    return value


def case(label, req, allowed, reason=None, literal=True):
    return dict(label=label, request=req, allowed_statuses=list(allowed),
                expected_reason=reason, literal=literal)


def recipes(models):
    small = []
    for N, h, _, _ in SMALL:
        for seed in (0, 1):
            small.append(case(f"main-{N}-seed-{seed}", request(N, h, seed),
                              ("inconclusive",) if N == 1591 else
                              ("certified_no_local_gain", "inconclusive"),
                              "no_eligible_pair" if N == 1591 else None))
    small.append(case("insufficient-source-mass", request(15, 1),
                      ("inconclusive",), "insufficient_source_mass"))
    invalid = (
        ("N-bool", dict(N=True)), ("N-even", dict(N=900)),
        ("class-zero", dict(h=0)), ("class-above-root", dict(h=5)),
        ("seed-negative", dict(seed=-1)), ("too-many-proposals", dict(proposals_per_cell=17)),
        ("zero-small-threshold", dict(c=0)), ("caps-list", dict(caps=[])),
        ("unknown-cap", dict(caps={"unknown": 1})),
        ("overwide-cap", dict(caps={"max_operations": 1 << 64})))
    for label, changes in invalid:
        small.append(case(label, request(**changes), ("invalid",)))
    for key, value in (("max_input_bits", 9), ("max_integer_bits", 43),
                       ("max_base_cells", 0), ("max_atoms", 0),
                       ("max_payload_bits", 0), ("max_certificate_bits", 0),
                       ("max_bit_work", 0), ("max_inverse_steps", 1),
                       ("max_floor_steps", 1), ("max_edge_proposals", 2),
                       ("max_finalizations", 0)):
        small.append(case("cap-" + key, request(caps={key: value}),
                          ("resource_limit",), key))
    large = [case(f"wide-{model['bits']}-seed-{seed}",
                  request(model["N"], model["bits"] // 2 - 1, seed),
                  ("certified_no_local_gain", "inconclusive", "resource_limit"),
                  literal=False) for model in models for seed in (0, 1)]
    assert len(small) == 34 and len(large) == 4
    return dict(small=small, large=large)


def design(io):
    io.reserve(PROTOCOL["persistent_summary_bits"])
    io.charge("recipe_prepaid", unit=PROTOCOL["recipe_bits"])
    fixed = {name: binding(ROOT / name, io) for name in FIXTURES}
    assert all(fixed[name]["sha256"] == digest for name, digest in FIXTURES.items())
    mark = io["live_bits"]
    inputs = load(ROOT / "code/fixtures/orders-inputs.json", io)
    saved = load(ROOT / "code/results/prefix-parity-reduction-checks.json", io)
    assert inputs["schema"] == "orders-inputs-v1" and saved["all_passed"]
    assert saved["fixture"]["sha256"] == FIXTURES["code/fixtures/orders-inputs.json"]
    certificates = saved["fixture"]["supplied_prime_certificates"]
    assert certificates["certificates"] == 8 and certificates["modular_power_checks"] == 12
    assert all(row["certificate_checked"] for row in certificates["records"])
    assert [model["bits"] for model in inputs["models"]] == [2048, 4096]
    saved_N = {row["bits"]: row["N"] for row in saved["large_oracle_simulations"]}
    for model in inputs["models"]:
        assert model["N"] == saved_N[model["bits"]]
        assert model["N"].bit_length() == model["bits"]
        assert [p.bit_length() for p in model["diagnostic_factors"]] == [model["bits"] // 2] * 2
    calls = recipes(inputs["models"])
    inputs = saved = certificates = saved_N = model = None
    io.release_to(mark)
    assert subject.DEFAULT_CAPS == reference.PRODUCER_DEFAULT_CAPS
    return dict(schema="one-overlay-declaration-v1", sources=sources(io), fixtures=fixed,
                calls=calls, producer_caps=dict(subject.DEFAULT_CAPS),
                reference_caps=dict(reference.REFERENCE_CAPS), io_caps=IO_CAPS,
                protocol=PROTOCOL, small_factors=[list(row) for row in SMALL],
                saved_prime_certificates=dict(certificates=8, modular_checks=12, replayed_now=False))


def destinations():
    paths = [PREPARATION, DECLARATION]
    for name in ("prepare", "declare", "small", "large"):
        paths.append(RESULTS / (STEM + "-" + name + "-failure.json"))
    for phase in ("small", "large"):
        paths.extend((RESULTS / (STEM + "-" + phase + ".json"),
                      RESULTS / (STEM + "-" + phase + "-artifacts"),
                      RESULTS / (STEM + "-" + phase + "-emergency-producer.json")))
    return paths


def emit_failure(mode, state, error, io, audit=None):
    """Independent emergency archive and final-capsule ledgers; no retry."""
    emergency = IO(work=PROTOCOL["emergency_bit_work"], output=PROTOCOL["emergency_bytes"])
    emergency_result = None
    emergency_error = None
    if state.get("current_result") is not None and state.get("producer_binding") is None:
        try:
            emergency_result = write(RESULTS / (STEM + "-" + mode + "-emergency-producer.json"),
                                     state["current_result"], emergency, PROTOCOL["emergency_bytes"])
        except BaseException as extra:
            emergency_error = type(extra).__name__
    retained = {key: value for key, value in state.items() if key != "current_result"}
    reason = str(error)[:4096] if isinstance(error, (Limit, OSError)) else type(error).__name__
    capsule = dict(schema="one-overlay-failure-v1", mode=mode, exception_type=type(error).__name__,
                   reason=reason, state=retained, io_work=dict(io), io_active=io.active,
                   audit_work=None if audit is None else dict(audit),
                   audit_active=None if audit is None else audit.active,
                   emergency=emergency_result, emergency_error=emergency_error,
                   emergency_work=dict(emergency), no_retry=True)
    final = IO(work=PROTOCOL["final_capsule_bit_work"], output=IO_CAPS["failure_bytes"])
    try:
        saved = write(RESULTS / (STEM + "-" + mode + "-failure.json"), capsule,
                      final, IO_CAPS["failure_bytes"])
        print(json.dumps(dict(failure=saved, closing_failure_io=dict(final),
                              closing_emergency_io=dict(emergency)), sort_keys=True), flush=True)
    except BaseException as extra:
        print(json.dumps(dict(failure_capsule_error=type(extra).__name__,
                              closing_failure_io=dict(final), closing_emergency_io=dict(emergency),
                              retained_producer=state.get("producer_binding"),
                              emergency=emergency_result), sort_keys=True), flush=True)


def prepare():
    require_ready()
    io = IO()
    state = dict(stage="fresh_paths", producer_calls=0, reference_calls=0)
    try:
        for path in destinations():
            fresh(path)
        RESULTS.mkdir(parents=True, exist_ok=True)
        state["stage"] = "metadata_checks"
        io.reserve(4_000_000)
        io.charge("preparation_setup_prepaid", unit=10**7)
        checks = []
        sample = dict(rows=[dict(index=i, payload="x" * 31) for i in range(64)],
                      factors=[list(row) for row in SMALL], boundary=1 << 4096)
        mark = io["live_bits"]
        data = encode(sample, io, IO_CAPS["metadata_bytes"])
        assert decode(data, io, IO_CAPS["metadata_bytes"]) == sample
        data = None
        io.release_to(mark)
        checks.append("bounded_json_roundtrip")
        mark = io["live_bits"]
        with tempfile.TemporaryDirectory(prefix="one-overlay-metadata-") as temp:
            # Local temporary names are not recorded as repository artifacts.
            path = Path(temp) / "probe.json"
            encoded = encode(sample, io, IO_CAPS["metadata_bytes"])
            io.charge("temporary_output_bytes", len(encoded), 256)
            with path.open("xb") as handle:
                handle.write(encoded)
            try:
                fresh(path)
            except Limit:
                checks.append("fresh_path_rejection")
            else:
                raise AssertionError("fresh-path guard did not reject")
        encoded = None
        io.release_to(mark)
        for label, value, limit in (("record_bound_rejection", "x" * 32, 16),
                                    ("tuple_shape_rejection", (1, 2), 1024),
                                    ("nonfinite_rejection", float("inf"), 1024)):
            try:
                encode(value, io, limit)
            except Limit:
                checks.append(label)
            else:
                raise AssertionError("metadata rejection did not occur")
        spec = design(io)
        assert len(spec["calls"]["small"]) == 34 and len(spec["calls"]["large"]) == 4
        mark = io["live_bits"]
        assert decode(encode(spec, io, IO_CAPS["metadata_bytes"]), io,
                      IO_CAPS["metadata_bytes"]) == spec
        io.release_to(mark)
        checks.append("actual_design_roundtrip")
        value = dict(schema="one-overlay-preparation-v1", passed=True, checks=checks,
                     sources=spec["sources"], fixtures=spec["fixtures"],
                     counts=dict(small=34, large=4), producer_calls=0, reference_calls=0,
                     io_work=dict(io))
        state["stage"] = "final_write"
        bound = write(PREPARATION, value, io)
        print(json.dumps(dict(binding=bound, closing_io=dict(io)), sort_keys=True), flush=True)
    except BaseException as error:
        emit_failure("prepare", state, error, io)
        raise


def declare():
    require_ready()
    io = IO()
    state = dict(stage="preparation_gate", producer_calls=0, reference_calls=0)
    try:
        fresh(DECLARATION)
        for mode in ("prepare", "declare"):
            fresh(RESULTS / (STEM + "-" + mode + "-failure.json"))
        prep = load(PREPARATION, io)
        assert prep["passed"] and prep["producer_calls"] == prep["reference_calls"] == 0
        spec = design(io)
        assert prep["sources"] == spec["sources"] and prep["fixtures"] == spec["fixtures"]
        spec["preparation"] = binding(PREPARATION, io)
        state["stage"] = "declaration_roundtrip"
        mark = io["live_bits"]
        assert decode(encode(spec, io, IO_CAPS["metadata_bytes"]), io,
                      IO_CAPS["metadata_bytes"]) == spec
        io.release_to(mark)
        state["stage"] = "final_write"
        bound = write(DECLARATION, spec, io)
        print(json.dumps(dict(binding=bound, closing_io=dict(io)), sort_keys=True), flush=True)
    except BaseException as error:
        emit_failure("declare", state, error, io)
        raise


def run(phase):
    require_ready()
    io = IO()
    audit = reference.Audit()
    state = dict(stage="declaration_gate", calls=0, completed=0, active_index=None,
                 pending_including_active=[], outcomes=[], current_result=None,
                 current_checked=None, producer_binding=None, audit_binding=None,
                 producer_work={})
    summary_path = RESULTS / (STEM + "-" + phase + ".json")
    artifacts = RESULTS / (STEM + "-" + phase + "-artifacts")
    started = time.perf_counter()
    try:
        for path in (summary_path, artifacts, RESULTS / (STEM + "-" + phase + "-failure.json"),
                     RESULTS / (STEM + "-" + phase + "-emergency-producer.json")):
            fresh(path)
        for mode in ("prepare", "declare"):
            fresh(RESULTS / (STEM + "-" + mode + "-failure.json"))
        declaration = load(DECLARATION, io)
        actual = design(io)
        actual["preparation"] = binding(PREPARATION, io)
        assert declaration == actual
        declared = binding(DECLARATION, io)
        accepted_small = None
        if phase == "large":
            fresh(RESULTS / (STEM + "-small-failure.json"))
            small = load(RESULTS / (STEM + "-small.json"), io)
            assert small["all_passed"] and small["calls"] == small["completed"] == 34
            assert small["declaration"] == declared
            assert len(small["outcomes"]) == len(declaration["calls"]["small"])
            for index, (outcome, expected) in enumerate(zip(small["outcomes"], declaration["calls"]["small"])):
                assert outcome["index"] == index and outcome["label"] == expected["label"]
                assert outcome["status"] in expected["allowed_statuses"]
                if expected["expected_reason"] is not None:
                    assert outcome["reason"] == expected["expected_reason"]
                for key in ("producer", "audit"):
                    old = outcome[key]
                    assert binding(ROOT / old["path"], io, IO_CAPS["case_bytes"]) == old
                mark = io["live_bits"]
                old_producer = load(ROOT / outcome["producer"]["path"], io, IO_CAPS["case_bytes"])
                old_audit = load(ROOT / outcome["audit"]["path"], io, IO_CAPS["case_bytes"])
                assert old_producer["index"] == index and old_producer["case"] == expected
                assert old_producer["result"]["status"] == outcome["status"]
                assert old_audit["index"] == index and old_audit["case_label"] == expected["label"]
                assert old_audit["producer"] == outcome["producer"] and old_audit["checked"] == outcome["checked"]
                old_producer = old_audit = None
                io.release_to(mark)
            accepted_small = binding(RESULTS / (STEM + "-small.json"), io)
        artifacts.mkdir()
        io.reserve(PROTOCOL["persistent_summary_bits"])
        io_floor = io["live_bits"]
        audit.reserve(PROTOCOL["persistent_summary_bits"])
        audit_floor = audit["live_bits"]
        producer_work = Counter()
        statuses = Counter()
        cases = declaration["calls"][phase]
        for index, item in enumerate(cases):
            state.update(stage="producer_entry", active_index=index, active_case=item,
                         pending_including_active=[x["label"] for x in cases[index:]],
                         current_result=None, current_checked=None, producer_binding=None,
                         audit_binding=None, producer_seconds=None)
            io.charge("producer_entry_prepaid", unit=PROTOCOL["parent_entry_bits"])
            state["calls"] += 1
            tick = time.perf_counter()
            result = subject.one_overlay_certificate(**item["request"])
            elapsed = time.perf_counter() - tick
            state["current_result"] = result
            state["producer_seconds"] = elapsed
            for key, value in result["work"].items():
                if key in ("certificate_bits", "payload_reserved_bits", "max_integer_bits",
                           "diagnostic_payload_bits"):
                    producer_work[key] = max(producer_work[key], value)
                else:
                    producer_work[key] += value
            state["producer_work"] = dict(producer_work)
            state["stage"] = "producer_archive"
            packet = dict(schema="one-overlay-producer-record-v1", index=index, case=item,
                          producer_seconds=elapsed, result=result)
            saved = write(artifacts / f"case-{index:04d}-producer.json", packet, io,
                          IO_CAPS["case_bytes"])
            state["producer_binding"] = saved
            if producer_work["bit_work"] + producer_work["diagnostic_bit_work"] > PROTOCOL["max_producer_bit_work"]:
                raise Limit("whole_phase_producer_work")
            assert result["status"] in item["allowed_statuses"], "unexpected producer status"
            if item["expected_reason"] is not None:
                assert result["reason"] == item["expected_reason"]
            decoded = load(ROOT / saved["path"], io, IO_CAPS["case_bytes"])
            assert decoded == packet
            result = decoded["result"]
            state["stage"] = "independent_audit"
            audit.active = dict(index=index, label=item["label"], stage=state["stage"])
            before = dict(audit)
            checked = reference.verify_result(result, item["request"], audit, literal=item["literal"])
            state["current_checked"] = checked
            report = dict(schema="one-overlay-audit-record-v1", index=index,
                          case_label=item["label"], producer=saved, checked=checked,
                          audit_before=before, audit_after=dict(audit))
            state["stage"] = "audit_archive"
            verified = write(artifacts / f"case-{index:04d}-audit.json", report, io,
                             IO_CAPS["case_bytes"])
            state["audit_binding"] = verified
            outcome = dict(index=index, label=item["label"], status=result["status"],
                           reason=result["reason"], producer_seconds=elapsed,
                           producer=saved, audit=verified, checked=checked)
            state["outcomes"].append(outcome)
            statuses[result["status"]] += 1
            state["completed"] += 1
            state.update(current_result=None, current_checked=None, stage="case_complete")
            packet = decoded = result = report = None
            audit.release(audit["live_bits"] - audit_floor)
            io.release_to(io_floor)
        state.update(stage="final_bindings", pending_including_active=[])
        assert sources(io) == declaration["sources"]
        audit.active = None
        summary = dict(schema=PROTOCOL["schema"], phase=phase, all_passed=True,
                       declaration=declared, accepted_small=accepted_small,
                       calls=state["calls"], completed=state["completed"], statuses=dict(statuses),
                       outcomes=state["outcomes"], producer_work=dict(producer_work),
                       audit_work=dict(audit), io_work=dict(io),
                       seconds=time.perf_counter() - started)
        state["stage"] = "summary_write"
        bound = write(summary_path, summary, io)
        print(json.dumps(dict(binding=bound, closing_io=dict(io), closing_audit=dict(audit)),
                         sort_keys=True), flush=True)
    except BaseException as error:
        emit_failure(phase, state, error, io, audit)
        raise


def require_ready():
    if not READY:
        raise RuntimeError("source-only driver: final source/protocol review required")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("prepare", "declare", "small", "large"))
    args = parser.parse_args()
    require_ready()
    if args.stage == "prepare":
        prepare()
    elif args.stage == "declare":
        declare()
    else:
        run(args.stage)


if __name__ == "__main__":
    main()
