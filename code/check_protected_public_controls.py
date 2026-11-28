#!/usr/bin/env python3
"""Four explicit public-driver branch controls, separate from the fixed experiment."""
import argparse
from collections import Counter
import json
from pathlib import Path

import check_protected_carry_compiler as reference
import carry_state_source as builder
import protected_carry_compiler as compiler
import affine_boundary_moments as moments
import public_protected_carry_factor as subject


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'results/protected-public-controls-audit.json')
    args = parser.parse_args()
    declaration_path = HERE / 'results/protected-carry-factor-declaration.json'
    declared = json.loads(declaration_path.read_text())
    assert subject.CLASS_CAPS == declared['class_caps']
    assert subject.BUILD_CAPS == declared['source_caps']
    assert subject.MAX_CLASSES == declared['max_classes']
    assert subject.MAX_TRIAL_STEPS == declared['max_trial_steps']
    paths = [Path(module.__file__) for module in (reference, builder, compiler, moments, subject)]
    before = {p.name: reference.binding(p) for p in paths}
    cases = [(51, 'unequal_lengths_after_empty_classes'), (15, 'unequal_lengths_after_empty_class'),
             (49, 'public_square'), ((1 << 33) + 1, 'input_bits_preflight')]
    trials, replays, counters, truth_cache = [], [], Counter(), {}
    for N, purpose in cases:
        trial = json.loads(json.dumps(subject.factor(N, source='disjoint', order='ascending')))
        trials.append(dict(purpose=purpose, result=trial))
        replays.append(reference.replay_trial(builder, compiler, moments, trial, declared, truth_cache, counters))
        if N in (51, 15):
            assert trial['status'] == 'factor' and trial['method'] == 'shared_first_moment'
            assert trial['divisor'] == 3 and trial['partner'] == N // 3
            assert trial['decisions'][-1]['mode'] == 'shared_first_moment'
            assert all(d['mode'] == 'zero_moments_empty_under_promise' for d in trial['decisions'][:-1])
            assert len(trial['decisions']) == (4 if N == 51 else 2)
            assert trial['classes'][-1]['readout']['total_parity'] == 1
        elif N == 49:
            assert trial['status'] == 'factor' and trial['divisor'] == trial['partner'] == 7
            assert trial['method'] == 'public_square_check' and not trial['classes']
        else:
            assert trial['status'] == 'resource_limit' and trial['reason'] == 'input_bits'
            assert not trial['classes'] and trial['work']['total_steps'] == 0
    public_work = Counter()
    build_work = Counter()
    for row in trials:
        public_work.update(row['result']['work'])
        for acquired in row['result']['classes']:
            build_work.update(acquired.get('build_work', {}))
    assert counters['contract_calls'] == counters['public_moment_calls'] == 6
    assert public_work['class_calls'] == 6
    assert before == {p.name: reference.binding(p) for p in paths}
    result = dict(schema='protected-public-controls-audit-v1', all_passed=True,
        auditor_binding=reference.binding(Path(__file__)), source_bindings=before,
        declaration_binding=reference.binding(declaration_path),
        prior_full_audit_binding=reference.binding(HERE / 'results/protected-carry-compiler-audit.json'),
        controls=trials, independent_replays=replays, independent_replay_work=dict(counters),
        additional_public_factor_calls=4, additional_public_work=dict(public_work),
        additional_public_source_work=dict(build_work),
        independent_integer_references=[dict(N=key[0], alpha=key[1], beta=key[2], **truth)
                                       for key, (truth, _) in sorted(truth_cache.items())],
        scope='Four auditor-requested branch controls, additional to the fixed 40-trial producer experiment; '
              'six acquired class boundaries/readouts are independently replayed once.')
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(all_passed=True, public_factor_calls=4, public_work=dict(public_work),
                         independent_replay_work=dict(counters)), sort_keys=True))


if __name__ == '__main__':
    main()
