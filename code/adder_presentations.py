#!/usr/bin/env python3
"""Compare exact full-adder presentations under unchanged closure caps.

The published Boolean closure module is imported read-only. Randomness changes
the actual within-column compression tree, not Gaussian pivot order.
All recorded stalls and resource limits remain inconclusive.
"""

import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import random


HERE = Path(__file__).resolve().parent
CLOSURE_PATH = HERE / "boolean_linear_closure.py"
SPEC = importlib.util.spec_from_file_location("published_boolean_closure", CLOSURE_PATH)
CLOSURE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CLOSURE)

MODELS = [(2491, 6, 6, True), (10403, 7, 7, True),
          (21593, 8, 8, False), (60491, 8, 8, True)]
SEEDS = [None, 0, 1, 2, 3]
DEGREES = [2, 3]
PIN_MODELS = [(2491, 6, 6, {1: 1}), (2491, 6, 6, {1: 1, 3: 1}),
              (10403, 7, 7, {1: 1, 3: 1}), (60491, 8, 8, {1: 1, 2: 1})]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def shape(alpha, beta):
    counts = [max(0, min(alpha-1, k)-max(0, k-beta+1)+1)
              for k in range(alpha+beta+1)]
    full = half = outputs = 0
    for k in range(len(counts)):
        if not counts[k]:
            continue
        outputs += 1
        f, h = divmod(counts[k]-1, 2)
        full += f
        half += h
        if f+h:
            assert k+1 < len(counts)
            counts[k+1] += f+h
    inputs = alpha+beta
    partials = alpha*beta
    return dict(inputs=inputs, partials=partials, full_adders=full,
                half_adders=half, output_pins=outputs,
                direct_variables=inputs+partials+2*full+2*half,
                expanded_variables=inputs+partials+5*full+2*half,
                shape_arithmetic_bound=12*(alpha+beta+1))


def compression_plan(alpha, beta, seed=None, *, max_sampling_words=4096,
                     max_plan_steps=100000, max_total_bits=17):
    """Plan depends only on public lengths and fixed random choices.

    A non-None seed chooses an ordered sample of two or three current tokens
    without replacement. None is the published last-in-first-out grouping.
    """
    CLOSURE.integer(alpha, "alpha", 2)
    CLOSURE.integer(beta, "beta", 2)
    CLOSURE.integer(max_sampling_words, "max_sampling_words")
    CLOSURE.integer(max_plan_steps, "max_plan_steps")
    CLOSURE.integer(max_total_bits, "max_total_bits")
    if seed is not None:
        CLOSURE.integer(seed, "seed")
    out = dict(alpha=alpha, beta=beta, seed=seed,
               limits=dict(max_sampling_words=max_sampling_words,
                           max_plan_steps=max_plan_steps, max_total_bits=max_total_bits))
    work = dict(random_words=0, random_bits=0, rejected_random_words=0,
                chosen_indices=0, token_reads=0, token_shift_bound=0,
                partial_tokens=alpha*beta, column_passes=0, compression_nodes=0)
    out["work"] = work
    if alpha+beta > max_total_bits:
        return dict(out, status="resource_limit", reason="plan_total_bits")
    if alpha*beta+alpha+beta+1 > max_plan_steps:
        return dict(out, status="resource_limit", reason="plan_steps")
    sh = shape(alpha, beta)
    planned_steps = (alpha*beta+alpha+beta+1+
                     (4+3*alpha*beta)*(sh["full_adders"]+sh["half_adders"]))
    out.update(shape=sh, planned_step_bound=planned_steps)
    if planned_steps > max_plan_steps:
        return dict(out, status="resource_limit", reason="plan_steps")
    rng = random.Random(seed) if seed is not None else None
    draws = []

    def randbelow(bound):
        bits = (bound-1).bit_length()
        if not bits:
            return 0
        while True:
            if work["random_words"] >= max_sampling_words:
                raise CLOSURE.ResourceLimit("sampling_words")
            word = rng.getrandbits(bits)
            work["random_words"] += 1
            work["random_bits"] += bits
            accepted = word < bound
            draws.append(dict(bound=bound, bits=bits, word=word, accepted=accepted))
            if accepted:
                return word
            work["rejected_random_words"] += 1

    columns = [[] for _ in range(alpha+beta+1)]
    for i in range(alpha):
        for j in range(beta):
            columns[i+j].append(f"p{i}_{j}")
    events = []
    try:
        for column, row in enumerate(columns):
            work["column_passes"] += 1
            while len(row) > 1:
                arity = 3 if len(row) >= 3 else 2
                selected = []
                for _ in range(arity):
                    index = len(row)-1 if rng is None else randbelow(len(row))
                    work["chosen_indices"] += 1
                    work["token_shift_bound"] += len(row)-index-1
                    selected.append(row.pop(index))
                work["token_reads"] += arity
                number = work["compression_nodes"]
                sum_token, carry_token = f"s{number}", f"c{number}"
                events.append(dict(kind="full" if arity == 3 else "half",
                                   column=column, inputs=selected,
                                   sum=sum_token, carry=carry_token))
                work["compression_nodes"] += 1
                row.append(sum_token)
                assert column+1 < len(columns)
                columns[column+1].append(carry_token)
            events.append(dict(kind="output", column=column,
                               wire=row[0] if row else None))
    except CLOSURE.ResourceLimit as exc:
        return dict(out, status="resource_limit", reason=exc.reason,
                    random_draws=draws, events=events)
    assert work["compression_nodes"] == sh["full_adders"]+sh["half_adders"]
    return dict(out, status="complete", events=events, random_draws=draws,
                plan_digest=digest(events))


def validate_plan(alpha, beta, plan):
    """Check single-use column transport; no seed or arithmetic assertion trusted."""
    expected_shape = shape(alpha, beta)
    events = plan.get("events")
    expected_events = expected_shape["full_adders"]+expected_shape["half_adders"]+alpha+beta+1
    if not isinstance(events, list) or len(events) != expected_events:
        raise ValueError("wrong plan event count")
    if plan.get("shape") != expected_shape or plan.get("plan_digest") != digest(events):
        raise ValueError("plan shape or digest mismatch")
    columns = [{f"p{i}_{j}" for i in range(alpha) for j in range(beta) if i+j == k}
               for k in range(alpha+beta+1)]
    used = set().union(*columns)
    column = token_checks = 0
    for event in events:
        if event.get("column") != column or column >= len(columns):
            raise ValueError("plan column order mismatch")
        row = columns[column]
        if event.get("kind") == "output":
            if len(row) > 1 or event.get("wire") != (next(iter(row)) if row else None):
                raise ValueError("unreduced output column")
            row.clear()
            column += 1
            continue
        arity = 3 if len(row) >= 3 else 2
        inputs = event.get("inputs")
        if (event.get("kind") != ("full" if arity == 3 else "half")
                or not isinstance(inputs, list) or len(inputs) != arity
                or any(type(t) is not str for t in inputs)
                or len(set(inputs)) != arity or not set(inputs) <= row):
            raise ValueError("invalid column compression inputs")
        token_checks += arity
        out, carry = event.get("sum"), event.get("carry")
        if (type(out) is not str or type(carry) is not str or out == carry
                or out in used or carry in used or column+1 >= len(columns)):
            raise ValueError("invalid compression output tokens")
        row.difference_update(inputs)
        row.add(out)
        columns[column+1].add(carry)
        used.update((out, carry))
    if column != len(columns):
        raise ValueError("missing final output column")
    return dict(validated_events=len(events), token_membership_checks=token_checks,
                validation_shape_arithmetic_bound=expected_shape["shape_arithmetic_bound"])


def build_presentation(N, alpha, beta, presentation, plan, *, x_pins=None, caps=None):
    limits = dict(CLOSURE.DEFAULT_CAPS)
    if caps:
        if any(k not in limits for k in caps):
            raise ValueError("unknown closure cap")
        limits.update(caps)
    for key, value in limits.items():
        CLOSURE.integer(value, key)
    CLOSURE.integer(N, "N", 3)
    CLOSURE.integer(alpha, "alpha", 2)
    CLOSURE.integer(beta, "beta", 2)
    if N % 2 == 0 or alpha+beta not in (N.bit_length(), N.bit_length()+1):
        raise ValueError("odd N and proper public length class required")
    if presentation not in ("expanded", "direct"):
        raise ValueError("unknown presentation")
    if x_pins is None:
        x_pins = {}
    if type(x_pins) is not dict or len(x_pins) > 2:
        raise ValueError("at most two explicit first-factor pins are supported")
    for bit, value in x_pins.items():
        CLOSURE.integer(bit, "pin index")
        if bit >= N.bit_length() or type(value) is not int or value not in (0, 1):
            raise ValueError("invalid first-factor pin")
    metadata = dict(N=N, alpha=alpha, beta=beta, presentation=presentation,
                    x_pins=[[i, x_pins[i]] for i in sorted(x_pins)], caps=limits,
                    seed=plan["seed"], common_plan_work=plan["work"])
    if N.bit_length() > limits["max_input_bits"]:
        return dict(metadata, status="resource_limit", reason="input_bits")
    if plan["status"] != "complete":
        return dict(metadata, status="resource_limit", reason=plan["reason"])
    if (plan["alpha"], plan["beta"]) != (alpha, beta):
        raise ValueError("plan lengths mismatch")
    sh = shape(alpha, beta)
    variable_bound = sh[presentation+"_variables"]
    equation_bound = variable_bound-sh["inputs"]+4+sh["output_pins"]+len(x_pins)
    metadata.update(plan_digest=plan["plan_digest"],
                    build_plan=dict(variables=variable_bound, equations=equation_bound,
                                    direct_full_adder_equations=2*sh["full_adders"]
                                    if presentation == "direct" else 0))
    if variable_bound > limits["max_variables"]:
        return dict(metadata, status="resource_limit", reason="build_variable_preflight")
    if equation_bound > limits["max_equations"]:
        return dict(metadata, status="resource_limit", reason="build_equation_preflight")
    if any(bit >= alpha and value for bit, value in x_pins.items()):
        return dict(metadata, status="excluded", reason="leading_zero_pin", count=0)
    validation_work = validate_plan(alpha, beta, plan)
    b = CLOSURE.CircuitBuilder(limits)
    xs = [b.variable(f"x{i}") for i in range(alpha)]
    ys = [b.variable(f"y{i}") for i in range(beta)]
    b.pin(xs[0], 1, "odd_x")
    b.pin(ys[0], 1, "odd_y")
    b.pin(xs[-1], 1, "length_x")
    b.pin(ys[-1], 1, "length_y")
    for bit, value in x_pins.items():
        if bit < alpha:
            b.pin(xs[bit], value, "first_factor_pin")
    wires = {}
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            wires[f"p{i}_{j}"] = b.gate("and", x, y, f"partial_{i}_{j}")
    outputs = []
    for event in plan["events"]:
        if event["kind"] == "output":
            column = event["column"]
            if event["wire"] is None:
                if N >> column & 1:
                    b.equation((0,))
            else:
                out = wires[event["wire"]]
                b.pin(out, (N >> column) & 1, "product_bit")
                outputs.append([column, out])
            continue
        inputs = [wires[t] for t in event["inputs"]]
        a, c = inputs[:2]
        if event["kind"] == "half":
            out, carry = b.gate("xor", a, c), b.gate("and", a, c)
        elif presentation == "expanded":
            d = inputs[2]
            pair = b.gate("xor", a, c)
            out = b.gate("xor", pair, d)
            left, right = b.gate("and", a, c), b.gate("and", pair, d)
            carry = b.gate("xor", left, right)
        else:
            d = inputs[2]
            out, carry = b.variable(f"sum_{event['sum']}"), b.variable(f"carry_{event['carry']}")
            b.equation(CLOSURE.parity_poly(1 << out, 1 << a, 1 << c, 1 << d))
            b.equation(CLOSURE.parity_poly(1 << carry,
                       (1 << a) | (1 << c), (1 << a) | (1 << d), (1 << c) | (1 << d)))
            b.gates.append(dict(kind="xor3", inputs=inputs, output=out))
            b.gates.append(dict(kind="majority", inputs=inputs, output=carry))
        wires[event["sum"]], wires[event["carry"]] = out, carry
    assert len(b.names) == variable_bound and len(b.equations) <= equation_bound
    return dict(metadata, status="built", variables=len(b.names), names=b.names,
                equations=b.equations, gates=b.gates, pins=b.pins, outputs=outputs,
                x_variables=xs, y_variables=ys,
                build_work=dict(allocated_variables=len(b.names),
                                emitted_equations=len(b.equations),
                                equation_monomials=sum(map(len, b.equations)),
                                gate_instructions=len(b.gates),
                                consumed_plan_events=len(plan["events"]),
                                **validation_work),
                circuit_digest=digest([b.names, b.equations]))


def solve_presentation(circuit, degree):
    if circuit["status"] != "built":
        return dict(status="complete" if circuit["status"] == "excluded" else "resource_limit",
                    reason=circuit["reason"], **({"count": 0, "factor_pairs": []}
                    if circuit["status"] == "excluded" else {}))
    result = CLOSURE.linear_closure(circuit["variables"], circuit["equations"],
                                   degree, caps=circuit["caps"])
    # Projection removes the misleading comparison of different auxiliary
    # spaces. This is a diagnostic on the affine candidate space, not a
    # statement that every projected input satisfies the nonlinear gates.
    expressions = result.get("expressions")
    if expressions is not None:
        projection_work = dict(row_xors=0, xor_bit_work=0)

        def projected_rank(variables):
            basis = {}
            for v in variables:
                row = expressions[v] >> 1
                while row:
                    pivot = row.bit_length()-1
                    if pivot not in basis:
                        basis[pivot] = row
                        break
                    projection_work["row_xors"] += 1
                    projection_work["xor_bit_work"] += max(row.bit_length(), basis[pivot].bit_length())
                    row ^= basis[pivot]
            return len(basis)

        result["first_factor_projection_dimension"] = projected_rank(circuit["x_variables"])
        result["input_projection_dimension"] = projected_rank(circuit["x_variables"]+circuit["y_variables"])
        result["projection_diagnostic_work"] = projection_work
    if result["status"] == "complete":
        pairs = []
        for assignment in result["solutions"]:
            x = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit["x_variables"]))
            y = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit["y_variables"]))
            assert x*y == circuit["N"]
            pairs.append([x, y])
        result["factor_pairs"] = pairs
    return result


def simulate(circuit, x, y):
    assignment = 0
    for i, v in enumerate(circuit["x_variables"]):
        assignment |= ((x >> i) & 1) << v
    for i, v in enumerate(circuit["y_variables"]):
        assignment |= ((y >> i) & 1) << v
    for gate in circuit["gates"]:
        if gate["kind"] in ("xor3", "majority"):
            total = sum((assignment >> v) & 1 for v in gate["inputs"])
            value = total % 2 if gate["kind"] == "xor3" else total // 2
        else:
            a = (assignment >> gate["a"]) & 1
            b = (assignment >> gate["b"]) & 1
            value = a & b if gate["kind"] == "and" else a ^ b
        assignment |= value << gate["output"]
    return assignment


def projected_divisor_readout(circuit, closure, *, max_candidates=64):
    """Enumerate the affine first-factor image, then verify the original circuit.

    This is a separate exact readout. It does not change closure's completion,
    stall or resource-limit status, and its candidate cap is charged separately.
    """
    CLOSURE.integer(max_candidates, "max_candidates")
    expressions = closure.get("expressions")
    work = dict(projection_columns=0, coordinate_bit_tests=0, basis_xors=0,
                basis_xor_bits=0, image_xors=0, candidate_divisions=0,
                original_equation_terms=0, circuit_gate_evaluations=0)
    out = dict(closure_status=closure["status"], closure_reason=closure["reason"],
               max_candidates=max_candidates, work=work)
    if expressions is None:
        return dict(out, status="inconclusive", reason="no_affine_chart")
    xs = circuit["x_variables"]
    offset = sum((expressions[v] & 1) << i for i, v in enumerate(xs))
    active = 0
    for v in xs:
        active |= expressions[v] >> 1
    basis = {}
    while active:
        bit = active & -active
        variable = bit.bit_length()-1
        active ^= bit
        row = sum(((expressions[v] >> (variable+1)) & 1) << i for i, v in enumerate(xs))
        work["projection_columns"] += 1
        work["coordinate_bit_tests"] += len(xs)
        while row:
            pivot = row.bit_length()-1
            if pivot not in basis:
                basis[pivot] = row
                break
            work["basis_xors"] += 1
            work["basis_xor_bits"] += max(row.bit_length(), basis[pivot].bit_length())
            row ^= basis[pivot]
    vectors = [basis[p] for p in sorted(basis)]
    rank = len(vectors)
    candidate_bound = 1 << rank
    out.update(offset=offset, image_basis=vectors, projection_dimension=rank,
               candidate_bound=candidate_bound)
    if candidate_bound > max_candidates:
        return dict(out, status="resource_limit", reason="projected_candidates")
    images = [offset]
    for vector in vectors:
        work["image_xors"] += len(images)
        images.extend([value ^ vector for value in images])
    assert len(set(images)) == candidate_bound
    records, pairs = [], []
    N = circuit["N"]
    for x in images:
        record = dict(first_factor=x)
        if not (2 <= x < N and x.bit_length() == circuit["alpha"] and x % 2):
            record["reason"] = "first_factor_bounds"
        else:
            work["candidate_divisions"] += 1
            y, remainder = divmod(N, x)
            record.update(quotient=y, remainder=remainder)
            if remainder:
                record["reason"] = "not_divisor"
            elif not (2 <= y < N and y.bit_length() == circuit["beta"] and y % 2):
                record["reason"] = "second_factor_bounds"
            else:
                assignment = simulate(circuit, x, y)
                work["circuit_gate_evaluations"] += len(circuit["gates"])
                failures = []
                for i, g in enumerate(circuit["equations"]):
                    work["original_equation_terms"] += len(g)
                    if CLOSURE.evaluate(g, assignment):
                        failures.append(i)
                record.update(reason="verified_pair" if not failures else "original_equations",
                              failed_equations=failures)
                if not failures:
                    pairs.append([x, y])
        records.append(record)
    return dict(out, status="complete", reason="verified_projected_divisors",
                count=len(pairs), factor_pairs=pairs, candidates=records)


def literal_pairs(N, alpha, beta, pins):
    if alpha > 8 or beta > 8:
        raise ValueError("bounded literal-reference cap")
    result = []
    for x in range(1 << (alpha-1), 1 << alpha):
        if x % 2 == 0 or any(((x >> i) & 1) != value for i, value in pins.items()):
            continue
        if N % x:
            continue
        y = N // x
        if (1 << (beta-1)) <= y < (1 << beta) and y % 2:
            result.append([x, y])
    return result


def check_result(circuit, result, literal):
    checks = 0
    if result["status"] == "complete":
        assert result["count"] == len(literal)
        assert sorted(result["factor_pairs"]) == sorted(literal)
    else:
        assert "count" not in result
    for x, y in literal:
        assignment = simulate(circuit, x, y)
        assert all(not CLOSURE.evaluate(g, assignment) for g in circuit["equations"])
        augmented = 1 | (assignment << 1)
        for row in result.get("rounds", []):
            for equation in row.get("affine_rows", []):
                assert (equation & augmented).bit_count() % 2 == 0
                checks += 1
        for i, expression in enumerate(result.get("expressions", [])):
            assert ((expression & augmented).bit_count() & 1) == ((assignment >> i) & 1)
            checks += 1
    return checks


def outcome_key(result):
    return [result["status"], result["reason"], result.get("residual_dimension"),
            result.get("count")]


def checks():
    records, comparisons, pin_records = [], [], []
    consequence_checks = semantic_checks = baseline_matches = 0
    for N, a, b, promised in MODELS:
        literal = literal_pairs(N, a, b, {})
        for seed in SEEDS:
            plan = compression_plan(a, b, seed)
            assert plan["status"] == "complete"
            circuits = {kind: build_presentation(N, a, b, kind, plan)
                        for kind in ("expanded", "direct")}
            assert all(c["status"] == "built" for c in circuits.values())
            if seed is None:
                old = CLOSURE.build_multiplier(N, a, b)
                assert old["names"] == circuits["expanded"]["names"]
                assert old["equations"] == circuits["expanded"]["equations"]
                baseline_matches += 1
            results = []
            for degree in DEGREES:
                result_by_kind = {}
                for kind, circuit in circuits.items():
                    result = solve_presentation(circuit, degree)
                    consequence_checks += check_result(circuit, result, literal)
                    projected = projected_divisor_readout(circuit, result)
                    if projected["status"] == "complete":
                        assert projected["count"] == len(literal)
                        assert sorted(projected["factor_pairs"]) == sorted(literal)
                    results.append(dict(presentation=kind, degree=degree, result=result,
                                        projected_readout=projected))
                    result_by_kind[kind] = outcome_key(result)
                comparisons.append(dict(N=N, seed=seed, degree=degree,
                                        outcomes=result_by_kind,
                                        same_outcome=result_by_kind["expanded"] == result_by_kind["direct"]))
            records.append(dict(N=N, alpha=a, beta=b, distinct_semiprime_control=promised,
                                plan=plan, circuits=circuits, literal_pairs=literal, results=results))
    for N, a, b, pins in PIN_MODELS:
        plan = compression_plan(a, b)
        literal = literal_pairs(N, a, b, pins)
        circuits = {kind: build_presentation(N, a, b, kind, plan, x_pins=pins)
                    for kind in ("expanded", "direct")}
        results = []
        for degree in DEGREES:
            for kind, circuit in circuits.items():
                result = solve_presentation(circuit, degree)
                consequence_checks += check_result(circuit, result, literal)
                projected = projected_divisor_readout(circuit, result)
                if projected["status"] == "complete":
                    assert projected["count"] == len(literal)
                    assert sorted(projected["factor_pairs"]) == sorted(literal)
                results.append(dict(presentation=kind, degree=degree, result=result,
                                    projected_readout=projected))
        pin_records.append(dict(N=N, alpha=a, beta=b, pins=sorted(pins.items()),
                                plan=plan, circuits=circuits, literal_pairs=literal, results=results))
    # Small complete semantic control, separate from the larger closure grid.
    semantic_records = []
    for seed in SEEDS:
        plan = compression_plan(3, 3, seed)
        for kind in ("expanded", "direct"):
            circuit = build_presentation(35, 3, 3, kind, plan)
            accepted = []
            for x in range(8):
                for y in range(8):
                    assignment = simulate(circuit, x, y)
                    ok = all(not CLOSURE.evaluate(g, assignment) for g in circuit["equations"])
                    assert ok == ([x, y] in [[5, 7], [7, 5]])
                    if ok:
                        accepted.append([x, y])
                    semantic_checks += 1
            semantic_records.append(dict(seed=seed, presentation=kind,
                                         circuit_digest=circuit["circuit_digest"],
                                         accepted=accepted, input_pairs=64))
    caps = []
    for limits in (dict(max_sampling_words=0), dict(max_plan_steps=0)):
        result = compression_plan(6, 6, 0, **limits)
        assert result["status"] == "resource_limit"
        caps.append(dict(interface="compression_plan", limits=limits, result=result))
    plan = compression_plan(6, 6)
    for limits in (dict(max_input_bits=0), dict(max_variables=0), dict(max_equations=0)):
        result = build_presentation(2491, 6, 6, "direct", plan, caps=limits)
        assert result["status"] == "resource_limit"
        caps.append(dict(interface="build_presentation", limits=limits, result=result))
    first = records[0]
    blocked_projection = projected_divisor_readout(
        first["circuits"]["expanded"], first["results"][0]["result"], max_candidates=0)
    assert blocked_projection["status"] == "resource_limit"
    caps.append(dict(interface="projected_divisor_readout", limits=dict(max_candidates=0),
                     result=blocked_projection))
    # Declared types/pins fail validation; no presentation is silently changed.
    malformed = []
    for changes in (dict(presentation="unknown"), dict(x_pins={0: 1, 1: 1, 2: 1}),
                    dict(x_pins={12: 1})):
        args = dict(N=2491, alpha=6, beta=6, presentation="direct", plan=plan)
        args.update(changes)
        try:
            build_presentation(**args)
            raise AssertionError("expected validation error")
        except ValueError as exc:
            malformed.append(dict(changes=changes, error=str(exc)))
    all_results = [r["result"] for row in records+pin_records for r in row["results"]]
    all_projected = [r["projected_readout"] for row in records+pin_records for r in row["results"]]
    status_counts = {s: sum(r["status"] == s for r in all_results)
                     for s in ("complete", "inconclusive", "resource_limit")}
    tree_variation = []
    for N, a, b, promised in MODELS:
        for kind in ("expanded", "direct"):
            for degree in DEGREES:
                entries = []
                for row in records:
                    if row["N"] != N:
                        continue
                    item = next(x for x in row["results"]
                                if x["presentation"] == kind and x["degree"] == degree)
                    entries.append(dict(seed=row["plan"]["seed"], outcome=outcome_key(item["result"])))
                tree_variation.append(dict(N=N, presentation=kind, degree=degree,
                                           outcomes=entries,
                                           distinct_outcomes=len({tuple(e["outcome"]) for e in entries})))
    return dict(
        schema="adder-presentations-v1", all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        closure_source_sha256=sha256(CLOSURE_PATH.read_bytes()).hexdigest(),
        selection_scope="Four fixed public models, baseline and seeds0..3, degrees2/3; all outcomes retained.",
        nonpromise_control="21593=11*13*151; its 8-bit ordered class is a semantic control, not a semiprime promise.",
        declared_models=[list(row) for row in MODELS], seeds=SEEDS, degrees=DEGREES,
        fixed_closure_caps=CLOSURE.DEFAULT_CAPS,
        models=records, same_tree_comparisons=comparisons,
        tree_variation=tree_variation, pin_controls=pin_records,
        literal_semantic_controls=semantic_records, resource_records=caps,
        malformed_inputs=malformed,
        counts=dict(models=len(MODELS), tree_plans=len(records), closure_runs=len(all_results),
                    status_counts=status_counts, same_tree_comparisons=len(comparisons),
                    different_same_tree_outcomes=sum(not r["same_outcome"] for r in comparisons),
                    literal_circuit_assignments=semantic_checks,
                    solution_consequence_checks=consequence_checks,
                    completed_projected_readouts=sum(r["status"] == "complete" for r in all_projected),
                    projected_after_incomplete_closure=sum(
                        r["status"] == "complete" and r["closure_status"] != "complete"
                        for r in all_projected),
                    projected_candidate_divisions=sum(r["work"]["candidate_divisions"] for r in all_projected),
                    maximum_projected_candidates=max(r.get("candidate_bound", 0) for r in all_projected),
                    exact_published_baseline_matches=baseline_matches,
                    cap_controls=len(caps), malformed_controls=len(malformed)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="code/results/adder-presentation-checks.json")
    args = parser.parse_args()
    result = checks()
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], sort_keys=True))


if __name__ == "__main__":
    main()
