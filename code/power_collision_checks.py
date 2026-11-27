"""Exact chosen controls for the power-spectrum certificate compiler.

These arithmetic examples are not a relation-acquisition algorithm and
provide no estimate of a general success probability. Standard library only.
"""
from math import gcd, prod
import json


def diagonal_charpoly(entries, modulus):
    """Ascending coefficients of the product of (X-entry), reduced modulo N."""
    coefficients = [1]
    for entry in entries:
        updated = [0] * (len(coefficients) + 1)
        for i, coefficient in enumerate(coefficients):
            updated[i] = (updated[i] - entry * coefficient) % modulus
            updated[i + 1] = (updated[i + 1] + coefficient) % modulus
        coefficients = updated
    return coefficients


def evaluate(coefficients, value, modulus):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * value + coefficient) % modulus
    return result


def control(modulus, source, entries, a=2, b=1):
    assert modulus >= 2 and entries and a > b >= 1
    assert gcd(source, modulus) == 1
    characteristic = diagonal_charpoly(entries, modulus)
    first = diagonal_charpoly([pow(x, a, modulus) for x in entries], modulus)
    second = diagonal_charpoly([pow(x, b, modulus) for x in entries], modulus)
    exponent = prod(a**j - b**j for j in range(1, len(entries) + 1))
    return {
        "N": modulus, "u": source, "diagonal": entries, "a": a, "b": b,
        "characteristic_ascending": characteristic,
        "root_remainder": evaluate(characteristic, source, modulus),
        "characteristics_equal": first == second,
        "P": exponent, "positive": exponent > 0,
        "quadratic_size_bound": exponent <= a ** (len(entries) ** 2),
        "u_power_P": pow(source, exponent, modulus),
        "u_power_NP": pow(source, modulus * exponent, modulus),
    }


def main():
    cases = [control(91, 9, [9, 81]),
             control(77, 4, [4, 16, 25, 9]),
             control(25, 6, [1, 1])]
    for case in cases:
        assert case["root_remainder"] == 0 and case["characteristics_equal"]
        assert case["positive"] and case["quadratic_size_bound"]
        assert case["u_power_NP"] == 1
    assert cases[0]["characteristic_ascending"] == [1, 1, 1]
    assert cases[0]["P"] == 3 and cases[0]["u_power_P"] == 1
    assert cases[1]["characteristic_ascending"] == [1, 23, 45, 23, 1]
    assert cases[1]["P"] == 315 and cases[1]["u_power_P"] == 1
    assert cases[2]["u_power_P"] == 16  # The repeated-prime lift is needed.
    unlinked = control(77, 2, [1])
    assert unlinked["characteristics_equal"] and unlinked["root_remainder"] != 0
    assert unlinked["u_power_P"] != 1
    stream = [pow(2, 3, 91)]
    stream.append(pow(stream[-1], 2, 91))
    stream.append(pow(stream[-1], 2, 91))
    assert stream == [8, 64, 1] and gcd(stream[-2] - 1, 91) == 7
    assert pow(2, 3 * 2**7, 91) == 1
    print(json.dumps({"all_passed": True, "chosen_certificates": cases,
                      "missing_linkage_control": unlinked,
                      "N91_completion": {"F": 384, "readout_base": 2,
                                         "squares": stream, "factor": 7},
                      "scope": "Exact controls, not acquisition-rate evidence"},
                     indent=2))


if __name__ == "__main__":
    main()
