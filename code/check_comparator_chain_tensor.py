#!/usr/bin/env python3
"""Independent matrix-power, convolution and large descriptor controls."""
import argparse
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from time import perf_counter
from comparator_chain_tensor import Kernel, chain

HERE = Path(__file__).resolve().parent


def matrix_multiply(A, B):
    # Ordinary finite F2 matrix multiplication, encoded by row bitsets.
    out = []
    for row in A:
        value = 0
        for j in range(len(B)):
            if row >> j & 1:
                value ^= B[j]
        out.append(value)
    return tuple(out)


def literal_matrix(kernel):
    return tuple(sum(kernel.evaluate(u, w) << w for w in range(1 << kernel.width))
                 for u in range(1 << kernel.width))


def small():
    counts = dict(widths=0, matrix_powers=0, matrix_joins=0, tensor_entries=0,
                  binomial_parities=0)
    for k in range(5):
        Q = 1 << k
        identity = tuple(1 << i for i in range(Q))
        G = tuple(sum(1 << j for j in range(i, Q)) for i in range(Q))
        kernels = [Kernel(k, a) for a in range(Q)]
        matrices = [literal_matrix(h) for h in kernels]
        counts["tensor_entries"] += Q**3
        power = identity
        for length in range(1, 2*Q+2):
            power = matrix_multiply(power, G)
            assert power == matrices[(length-1) % Q]
            for u in range(Q):
                for w in range(Q):
                    expected = (comb(w-u+length-1, length-1) & 1) if w >= u else 0
                    assert (power[u] >> w) & 1 == expected
                    counts["binomial_parities"] += 1
            counts["matrix_powers"] += 1
        assert matrices[Q-1] == identity
        for a in range(Q):
            for b in range(Q):
                joined = kernels[a].join(kernels[b])
                assert matrix_multiply(matrices[a], matrices[b]) == matrices[joined.mask]
                counts["matrix_joins"] += 1
        counts["widths"] += 1
    return counts


def large():
    # Deterministic, pre-stated families; no factorization input or hidden factors.
    # Both addition carry and borrow chains are exercised. The bit width is the
    # actual retained word width, not the size of an integer factored by this test.
    records = []
    for k in (2048, 4096):
        Q = 1 << k
        alternation = sum(1 << i for i in range(0, k, 2))
        masks = (0, Q-1, alternation, (Q-1)^alternation)
        words = (0, 1, Q//2-1, Q//2, alternation, Q-2, Q-1)
        started = perf_counter()
        joins, evaluations, accepted = 0, 0, 0
        transcript = sha256()
        for a in masks:
            A = Kernel(k, a)
            assert len(A.tables()) == k
            for u in words:
                for w in words:
                    result = A.evaluate(u, w)
                    expected = int(u <= w and ((w-u) & a) == 0)
                    assert result == expected
                    evaluations += 1
                    accepted += result
                    transcript.update(bytes((result,)))
            for b in masks:
                # Independent scalar loop checks binary addition with initial
                # carry one, retaining k bits. Full convolution is proved, not
                # enumerated on the exponentially large domain here.
                carry = 1
                expected = 0
                for bit in range(k):
                    digit = ((a >> bit)&1)+((b >> bit)&1)+carry
                    expected |= (digit&1) << bit
                    carry = digit >> 1
                result = A.join(Kernel(k, b))
                assert result.mask == expected
                transcript.update(result.mask.to_bytes((k+7)//8, "little"))
                joins += 1
        # Extremely long supplied chains are represented by their length modulo Q.
        length = (1 << (2*k)) + Q + 17
        assert chain(k, length).mask == 16
        assert chain(k, Q).mask == Q-1
        records.append(dict(word_bits=k, retained_word_count=2, local_tensor_states=2,
            local_tensor_entries=16*k, mask_bits=k, joins=joins,
            scalar_evaluations=evaluations, accepted_evaluations=accepted,
            elapsed_seconds=perf_counter()-started, transcript_sha256=transcript.hexdigest(),
            scope="Descriptor and boundary evaluation controls, not full large-domain convolution or factorization."))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    names = ("comparator_chain_tensor.py", "check_comparator_chain_tensor.py")
    result = dict(schema="comparator-chain-tensor-controls-v1", all_passed=True,
        small=small(), large=large(),
        sources={n:sha256((HERE/n).read_bytes()).hexdigest() for n in names},
        scope="Exact compact comparator-chain closure. Generic carry incidences are not discarded or recognized.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
