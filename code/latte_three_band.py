"""Unexecuted v2: exact affine-box vertex cones for three canonical bands.

The isolated native build is hash-sealed. No instance calls are authorized
until an independent checker, complete source binding and declaration. The
immutable v1 helper supplies only bounded I/O/process-support functions; its
native acquisition entry point is never called and no globals are modified.
"""

from fractions import Fraction
import hashlib
import itertools
import math
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import threading
import time

import latte_single_carry as base
import latte_unimodular_parser as rat_parser


SCHEMA = 'latte-three-band-v2'
PREFIX = Path('/Users/sasha/rumor/round13_sources/latte-certified-box-local')
SOURCE = Path('/Users/sasha/rumor/round13_sources/latte-certified-box-source')
COUNT = PREFIX/'bin/count'
OPTIONS = ('--dual', '--maxdet=1', '--multivariate-generating-function',
           '--input-certified-box-cones=carry.in')
INPUT_MARKER = b'Certified affine-box vertex input complete: 8 cones, dimension 3.'
BASE_SHA256 = '6d04e8b263ed1d84aa0c5f46018ff409f996e2e92c25919d775f49cf9347f89e'
PATCH = Path(__file__).resolve().parent/'native/latte-certified-box-input.patch'
# Build/install only, inspected without a native instance or parser call.
BUILD_SEAL = dict(
    count='6c0a32ce6b4487133fff26e780fe7d423f9b74ef6e91f2130844887da8b13105',
    liblatte='aba8d4737ac6eb0cf7a81d27296aa70f09946e55cb64ae048cf5fcdccb91b73e',
    build_config='d7b3ea93bc398d794d15edd456b8c316b9cf50fe23cbc5fc97509ba616d51dce',
    guard_reader='860e2ec69661a66dfaebc895ceee2d4258d58f20a8dfcca7e0fafaf2c587326e',
    guard_header='d8c0cf9d8acd3a889780a9ad79af06c203ff9310fefea427b3620312f6bf16dd')
BUILD_KEYS = ('count', 'liblatte', 'build_config', 'guard_reader', 'guard_header')
NATIVE_FILES = dict(base.NATIVE_FILES, count=COUNT,
    liblatte=PREFIX/'lib/liblatte.0.dylib', build_config=SOURCE/'code/config.h',
    actual_writer=SOURCE/rat_parser.WRITER_PATH, runner=Path(__file__).resolve(),
    bounded_helper=Path(base.__file__).resolve(), input_guard_patch=PATCH,
    guard_reader=SOURCE/'code/latte/ReadPolyhedron.cpp',
    guard_header=SOURCE/'code/latte/ReadPolyhedron.h')
PINNED_HASHES = {key: value for key, value in base.PINNED_HASHES.items()
                 if key not in ('count', 'liblatte', 'build_config')}
PINNED_HASHES['bounded_helper'] = BASE_SHA256
PATCH_SHA256 = '5b6066f102cd5c001199676de0f0a88dab64fdc0e69b66cb75a2f479a937d326'
INTEGER_FIELDS = ('d', 'p', 'c', 'alpha', 'beta', 'gamma',
                  'A', 'B', 'L', 'U', 'lo', 'hi', 'prefactor_exponent')
FIELDS = (*INTEGER_FIELDS, 'linear_form')
DEFAULT_CAPS = dict(base.DEFAULT_CAPS,
    max_period_bits=8193, max_intermediate_bits=262144,
    max_cone_bytes=1024*1024, max_geometry_payload_bits=1024*1024*1024,
    max_wrapper_bit_work=10**15)
del DEFAULT_CAPS['max_h']
_FAILURE_BYTES = base._FAILURE_BYTES
_FAILURE_BIT_CHARGE = base._FAILURE_BIT_CHARGE
_Stop = base._Stop
_platform = base._platform
_hash_file = base._hash_file
_write_json = base._write_json
_inventory = base._inventory
_kill_group = base._kill_group
_wait = base._wait
_manifest = base._manifest


class _Meter(base._Meter):
    def __init__(self, caps):
        super().__init__(caps)
        self.work.update(geometry_selected_bit_work=0, geometry_vertices=0,
                         geometry_rays=0, geometry_integer_tokens=0,
                         geometry_payload_reservation_bits=0)

    def geometry_charge(self, amount):
        # This is an identified subset of wrapper_selected_bit_work, not an
        # additional additive ledger to count a second time.
        self.charge(amount)
        self.work['geometry_selected_bit_work'] += amount


def _caps(raw):
    if raw is None:
        return dict(DEFAULT_CAPS)
    if type(raw) is not dict or len(raw) > len(DEFAULT_CAPS):
        raise ValueError('invalid three-band cap dictionary')
    out = dict(DEFAULT_CAPS)
    for key, value in raw.items():
        if key not in out or type(value) is not int or value < 0 or value.bit_length() > 64:
            raise ValueError('invalid three-band cap')
        out[key] = value
    if not 1 <= out['poll_milliseconds'] <= 1000:
        raise ValueError('poll interval must be between one and one thousand milliseconds')
    return out


def _validated_request(raw, meter):
    if type(raw) is not dict or len(raw) != len(FIELDS) or set(raw) != set(FIELDS):
        raise _Stop('invalid', 'request fields do not match the three-band interface')
    form = raw['linear_form']
    if type(form) not in (list, tuple) or len(form) != 3:
        raise _Stop('invalid', 'linear_form must contain exactly three integers')
    width = 1
    for name, value in itertools.chain(((name, raw[name]) for name in INTEGER_FIELDS),
                                       (('linear_form', x) for x in form)):
        if type(value) is not int:
            raise _Stop('invalid', 'request values must be integers', name)
        size = max(1, value.bit_length())
        meter.guard('max_input_bits', size)
        width = max(width, size)
    meter.guard('max_period_bits', max(1, raw['d'].bit_length()))
    meter.guard('max_intermediate_bits', 8*width+64)
    # Reserve all fixed-size request/geometry, rational temporaries, generated
    # input buffers and certificate objects before width-sized arithmetic.
    reservation = 32768*(width+1)
    meter.guard('max_geometry_payload_bits', reservation)
    meter.work['geometry_payload_reservation_bits'] = reservation
    meter.geometry_charge(2048*(width+1)**2)
    d, p = raw['d'], raw['p']
    if d <= 0 or d & (d-1):
        raise _Stop('invalid', 'd must be a positive power of two')
    if p <= 0 or p > d or d % p:
        raise _Stop('invalid', 'p must be a positive divisor of d')
    if raw['c'] % 2 != 1:
        raise _Stop('invalid', 'c must be odd; signed and noncanonical values are allowed')
    if not 0 <= raw['A'] <= raw['B'] <= d:
        raise _Stop('invalid', 'source band must lie in [0,d)')
    if not 0 <= raw['L'] <= raw['U'] <= p:
        raise _Stop('invalid', 'raw band must lie in [0,p)')
    if not 0 <= raw['lo'] <= raw['hi'] <= d:
        raise _Stop('invalid', 'middle band must lie in [0,d)')
    return dict(raw, linear_form=list(form)), width


def _pair(value):
    return [value.numerator, value.denominator]


def _geometry(q, width, meter, cert):
    """Derive the complete affine-box certificate, not an assumed cone list."""
    d, p, alpha, beta, c, gamma = (q[x] for x in ('d','p','alpha','beta','c','gamma'))
    meter.geometry_charge(4096*(width+1)**2)
    endpoints = [(q['A'], q['B']), (q['L'], q['U']), (q['lo'], q['hi'])]
    padded = [(Fraction(2*l-1, 2), Fraction(2*r-1, 2)) for l, r in endpoints]
    rows = ((1-2*q['A'],2,0,0), (2*q['B']-1,-2,0,0),
        (2*beta-2*q['L']+1,2*alpha,-2*p,0),
        (2*q['U']-1-2*beta,-2*alpha,2*p,0),
        (2*gamma-2*q['lo']+1,2*c,0,-2*d),
        (2*q['hi']-1-2*gamma,-2*c,0,2*d))
    base_rays = ((d, alpha*(d//p), c), (0,-1,0), (0,0,-1))
    def inverse(y):
        return (y[0], (alpha*y[0]+beta-y[1])/p, (c*y[0]+gamma-y[2])/d)
    def forms(x):
        return (x[0], alpha*x[0]+beta-p*x[1], c*x[0]+gamma-d*x[2])
    middle = tuple((l+r)/2 for l, r in padded)
    center = inverse(middle)
    assert forms(center) == middle
    assert all(l < y < r for (l,r),y in zip(padded,middle))
    cert.update(hrep_rows=rows, affine_determinant=p*d,
        center=[_pair(x) for x in center],
        padded_bands=[[_pair(l),_pair(r)] for l,r in padded], cones=[])
    for sides in itertools.product((0,1), repeat=3):
        meter.geometry_charge(65536*(width+1)**2)
        band_corner = tuple(padded[i][sides[i]] for i in range(3))
        vertex = inverse(band_corner)
        rays = [tuple((1 if sides[i] == 0 else -1)*x for x in base_rays[i])
                for i in range(3)]
        assert forms(vertex) == band_corner
        assert all(sum(a*b for a,b in zip(row,(1,*vertex))) >= 0 for row in rows)
        for i, ray in enumerate(rays):
            image = (ray[0], alpha*ray[0]-p*ray[1], c*ray[0]-d*ray[2])
            expected = tuple((1 if sides[i] == 0 else -1)*((d,p,d)[i])
                             if j == i else 0 for j in range(3))
            assert image == expected and math.gcd(*ray) == 1
        det = rays[0][0]*rays[1][1]*rays[2][2]
        assert abs(det) == d
        cert['cones'].append(dict(sides=list(sides), coefficient=1,
            vertex=[_pair(x) for x in vertex], rays=[list(x) for x in rays], determinant=det))
        meter.work['geometry_vertices'] += 1
        meter.work['geometry_rays'] += 3
    cert['complete'] = True


def _encode_inputs(cert, meter):
    # The strict native grammar has a fixed number of canonical integer tokens.
    # Bound/charge their conversion and the complete buffers before allocation.
    cone_rows = []
    for cone in cert['cones']:
        cone_rows.append([1])
        cone_rows.extend(cone['vertex'])
        cone_rows.extend(cone['rays'])
    values = [x for row in cone_rows for x in row]
    widths = [max(1,x.bit_length()) for x in values]
    if any(w > 65536 for w in widths):
        raise _Stop('resource_limit', 'cone integer exceeds bounded decimal policy')
    meter.geometry_charge(128*sum((w+1)**2 for w in widths))
    bound = 256+sum((w*30103)//100000+5 for w in widths)
    meter.guard('max_cone_bytes', bound)
    parts = ['LATTICE_AFFINE_BOX_CONES_V1 8 3\n']
    for cone in cert['cones']:
        parts.append('CONE\n1\n')
        for row in (*cone['vertex'], *cone['rays']):
            parts.append(' '.join(str(x) for x in row)+'\n')
    parts.append('END\n')
    data = ''.join(parts).encode('ascii')
    meter.guard('max_cone_bytes', len(data))
    meter.work['geometry_integer_tokens'] += len(values)
    rows = cert['hrep_rows']
    widths = [max(1,x.bit_length()) for row in rows for x in row]
    meter.geometry_charge(128*sum((w+1)**2 for w in widths))
    meter.guard('max_hrep_bytes', 16+sum((w*30103)//100000+5 for w in widths))
    hrep = ('6 4\n'+''.join(' '.join(str(x) for x in row)+'\n' for row in rows)).encode('ascii')
    meter.guard('max_hrep_bytes', len(hrep))
    return data, hrep


def _bindings(meter, progress=None):
    if (type(BUILD_SEAL) is not dict or len(BUILD_SEAL) != len(BUILD_KEYS)
            or set(BUILD_SEAL) != set(BUILD_KEYS) or type(PATCH_SHA256) is not str):
        raise _Stop('binding_error', 'separate certified-box native build is not sealed')
    if any(type(v) is not str or len(v) != 64 for v in (*BUILD_SEAL.values(), PATCH_SHA256)):
        raise _Stop('binding_error', 'invalid native build seal')
    pins = dict(PINNED_HASHES, **BUILD_SEAL, input_guard_patch=PATCH_SHA256)
    result = dict(platform=_platform(), files={}) if progress is None else progress
    total = 0
    for name, path in NATIVE_FILES.items():
        meter.active_binding = name
        resolved = path.resolve(strict=True)
        size = resolved.stat().st_size
        total += size
        meter.guard('max_binding_total_bytes', total)
        record = dict(path=str(path), resolved=str(resolved), **_hash_file(
            resolved, meter.caps['max_binding_file_bytes'], meter, 'binding_bytes_hashed'))
        result['files'][name] = record
        if name in pins and record['sha256'] != pins[name]:
            raise _Stop('binding_error', 'pinned artifact hash mismatch', name)
    # GMP's direct Cellar load command and its opt alias must be the same file.
    if Path('/opt/homebrew/Cellar/gmp/6.3.0/lib/libgmp.10.dylib').resolve(strict=True) != \
            Path(result['files']['libgmp']['resolved']):
        raise _Stop('binding_error', 'GMP load-command alias changed')
    if Path('/opt/homebrew/Cellar/cddlib/0.94n/lib/libcddgmp.0.dylib').resolve(strict=True) != \
            Path(result['files']['libcddgmp']['resolved']):
        raise _Stop('binding_error', 'cddlib load-command alias changed')
    meter.active_binding = None
    return result


def _expected_shape(value):
    if (type(value) is not dict or len(value) != 2
            or set(value) != {'platform', 'files'}):
        return False
    files = value['files']
    if type(files) is not dict or len(files) != len(NATIVE_FILES) or set(files) != set(NATIVE_FILES):
        return False
    for record in files.values():
        if type(record) is not dict or len(record) != 4 or set(record) != {'path', 'resolved', 'bytes', 'sha256'}:
            return False
        if (type(record['bytes']) is not int or record['bytes'] < 0
                or record['bytes'].bit_length() > 64):
            return False
        if any(type(record[key]) is not str or len(record[key]) > 4096
               for key in ('path', 'resolved')):
            return False
        if type(record['sha256']) is not str or len(record['sha256']) != 64:
            return False
    # Equality to the locally generated small platform object is checked next;
    # this prevents a declaration from supplying a huge recursive comparison.
    return value['platform'] == _platform()


def capture_bindings(caps=None):
    """Metadata preparation only: bounded file hashes, never a native call.

    A future declaration binds the returned manifest. Execution requires its
    exact equality before and after the native call. System shared-cache
    libraries are platform dependencies, not falsely presented as byte hashes.
    """
    meter = _Meter(_caps(caps))
    progress = dict(platform=_platform(), files={})
    try:
        return dict(bindings=_bindings(meter, progress), work=dict(meter.work))
    except _Stop as error:
        status, reason, detail = error.status, error.reason, error.detail
    except KeyboardInterrupt:
        status, reason, detail = 'interrupted', 'metadata preparation interrupted', None
    except Exception as error:
        status, reason, detail = 'preparation_error', type(error).__name__, str(error)[:512]
    return dict(status=status, reason=reason, detail=detail,
                bindings_prefix=progress, active_binding=meter.active_binding,
                work=dict(meter.work))


def _native(directory, meter, report):
    caps = meter.caps
    if caps['wall_milliseconds'] == 0 or caps['cpu_seconds'] == 0:
        raise _Stop('resource_limit', 'zero native time budget')
    if caps['max_open_files'] < 16:
        raise _Stop('resource_limit', 'native open-file budget below sixteen')
    if threading.active_count() != 1:
        raise _Stop('runner_error', 'native runner requires a single-threaded caller')

    def limits():
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_CPU, (caps['cpu_seconds'], caps['cpu_seconds']+1))
        resource.setrlimit(resource.RLIMIT_FSIZE,
                           (caps['max_native_file_bytes'], caps['max_native_file_bytes']))
        resource.setrlimit(resource.RLIMIT_NOFILE, (caps['max_open_files'], caps['max_open_files']))

    command = [str(COUNT), *OPTIONS]
    env = dict(PATH='/usr/bin:/bin', TMPDIR=str(directory),
               LANG='C', LC_ALL='C', TZ='UTC')
    report.update(command=command, environment=env, pid=None, exit=None,
                  wall_seconds=0.0, stop=None)
    started = time.monotonic()
    proc = None
    try:
        with (directory/'stdout.log').open('xb') as stdout, \
                (directory/'stderr.log').open('xb') as stderr:
            _inventory(directory, meter, True)
            meter.work['native_spawn_attempts'] += 1
            proc = subprocess.Popen(command, cwd=directory, env=env, stdin=subprocess.DEVNULL,
                                    stdout=stdout, stderr=stderr, start_new_session=True,
                                    close_fds=True, preexec_fn=limits)
            meter.work['native_started'] += 1
            report['pid'] = proc.pid
            while True:
                meter.work['monitor_polls'] += 1
                elapsed = time.monotonic()-started
                report['wall_seconds'] = elapsed
                if elapsed*1000 >= caps['wall_milliseconds']:
                    raise _Stop('resource_limit', 'wall_milliseconds')
                _inventory(directory, meter, True)
                finished = _wait(proc, True)
                if finished is not None:
                    report['exit'] = finished
                    break
                time.sleep(caps['poll_milliseconds']/1000)
        # A successful direct child may not leave an unmonitored descendant.
        try:
            os.killpg(proc.pid, 0)
        except ProcessLookupError:
            pass
        else:
            _kill_group(proc.pid)
            raise _Stop('native_error', 'descendant process survived native exit')
        _inventory(directory, meter, True)
        if report['exit']['exit_code'] != 0:
            code = report['exit']['exit_code']
            if code in (-signal.SIGXCPU, -signal.SIGXFSZ):
                raise _Stop('resource_limit', 'native hard resource signal', code)
            raise _Stop('native_error', 'native nonzero exit', code)
    except BaseException as error:
        report['stop'] = dict(type=type(error).__name__, message=str(error)[:512])
        if proc is not None:
            _kill_group(proc.pid)
            if proc.returncode is None:
                report['exit'] = _wait(proc, False)
        raise
    finally:
        report['wall_seconds'] = time.monotonic()-started


def _acquire_three_band(request, case_directory, expected_bindings, caps=None, parser_caps=None):
    """Acquire one exact three-band GF in a fresh caller-selected directory.

    The caller must first freeze exact bindings/caps/fixtures in a declaration.
    A complete result is an external-algorithm acquisition, not a global split
    certificate. Native/internal arithmetic counts are neither inferred nor
    reported. Every exit keeps the case directory; nothing retries or deletes it.
    """
    meter = _Meter(_caps(caps))
    if not _expected_shape(expected_bindings):
        raise ValueError('expected bindings must come from a frozen declaration')
    directory = Path(case_directory)
    if not directory.is_absolute() or len(str(directory)) > 1024:
        raise ValueError('case directory must be a bounded absolute path')
    parent = directory.parent.resolve(strict=True)
    directory = parent/directory.name
    directory.mkdir(mode=0o700)  # Fresh or fail; never reuse an earlier outcome.
    result = dict(schema=SCHEMA, status='started', reason=None, detail=None,
                  case_directory=str(directory), request=None, caps=dict(meter.caps),
                  parser_caps=None, source_commit=rat_parser.LATTE_COMMIT,
                  assurance='derived_affine_box_cones_and_pinned_native_splitting',
                  stage='validation', native={}, artifacts=[], parser=None, geometry={})
    try:
        # Validate without copying a huge or malformed request into diagnostics.
        query, width = _validated_request(request, meter)
        result['request'] = query
        result['parser_caps'] = rat_parser._caps(parser_caps)
        if result['parser_caps']['max_integer_bits'] > 65536:
            raise _Stop('invalid', 'parser integer cap exceeds outcome serializer width')
        result['gf_substitution'] = dict(linear_form=list(query['linear_form']),
                                        prefactor_exponent=query['prefactor_exponent'])
        result['stage'] = 'bindings_before'
        actual = _bindings(meter)
        if actual != expected_bindings:
            raise _Stop('binding_error', 'declaration bindings differ before native call')
        result['bindings_before'] = actual
        result['stage'] = 'input'
        _write_json(directory/'request.json', dict(request=query, caps=result['caps'],
                    parser_caps=result['parser_caps'], bindings=actual), meter)
        if query['A'] == query['B'] or query['L'] == query['U'] or query['lo'] == query['hi']:
            result.update(status='complete', stage='direct_empty', terms=[])
        else:
            result['stage'] = 'geometry'
            _geometry(query, width, meter, result['geometry'])
            result['stage'] = 'input_encoding'
            data, hrep = _encode_inputs(result['geometry'], meter)
            result['hrep_rows'] = result['geometry']['hrep_rows']
            meter.charge(128*(len(hrep)+1))
            result['hrep_binding'] = dict(bytes=len(hrep), sha256=hashlib.sha256(hrep).hexdigest())
            with (directory/'bands-hrep.in').open('xb') as stream:
                stream.write(hrep)
            meter.charge(128*(len(data)+1))
            result['input_binding'] = dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            with (directory/'carry.in').open('xb') as stream:
                stream.write(data)
            with (directory/'carry-original.in').open('xb') as stream:
                stream.write(data)
            result['stage'] = 'native'
            _native(directory, meter, result['native'])
            result['stage'] = 'bindings_after'
            after = _bindings(meter)
            if after != actual:
                raise _Stop('binding_error', 'native dependencies changed during call')
            result['bindings_after'] = after
            for name in ('carry.in', 'carry-original.in'):
                bound = _hash_file(directory/name, meter.caps['max_cone_bytes'],
                                   meter, 'artifact_bytes_hashed')
                if bound != result['input_binding']:
                    raise _Stop('binding_error', 'native input bytes changed', name)
            result['stage'] = 'rat_input'
            rat = directory/'carry.in.rat'
            if not rat.is_file() or rat.is_symlink():
                raise _Stop('native_error', 'successful process did not leave a regular rat file')
            size = rat.stat().st_size
            meter.guard('max_rat_bytes', size)
            if size > result['parser_caps']['max_input_bytes']:
                raise _Stop('resource_limit', 'rat file exceeds parser input byte cap')
            log = directory/'stderr.log'
            meter.guard('max_log_bytes', log.stat().st_size)
            meter.charge(64*(log.stat().st_size+size+2))
            marker = b"Multivariate generating function written to `carry.in.rat'"
            log_bytes = log.read_bytes()
            if marker not in log_bytes:
                raise _Stop('native_error', 'missing successful GF writer marker')
            if INPUT_MARKER not in log_bytes:
                raise _Stop('native_error', 'missing complete certified-box input marker')
            with rat.open('rb') as stream:
                data = stream.read(size+1)
            if len(data) != size:
                raise _Stop('native_error', 'rat file changed after native exit')
            result['stage'] = 'parser'
            meter.work['parser_calls'] += 1
            parsed = rat_parser.parse_latte_rat(data, result['parser_caps'])
            result['parser'] = parsed
            if parsed['status'] != 'complete':
                raise _Stop('resource_limit' if parsed['status'] == 'resource_limit'
                            else 'invalid_native_output', 'rat parser did not complete')
            result.update(status='complete', stage='complete')
    except _Stop as error:
        result.update(status=error.status, reason=error.reason, detail=error.detail)
    except KeyboardInterrupt:
        result.update(status='interrupted', reason='caller interrupt')
    except Exception as error:
        result.update(status='runner_error', reason=type(error).__name__, detail=str(error)[:512])
    try:
        _manifest(directory, meter, result['artifacts'])
    except Exception as error:
        if result['status'] == 'complete':
            result['status'] = 'retention_incomplete'
        result['manifest_failure'] = dict(type=type(error).__name__, message=str(error)[:512])
    result['work'] = dict(meter.work)
    try:
        outcome = _write_json(directory/'outcome.json', result, meter)
        result['outcome_binding'] = outcome
    except Exception as error:
        # Separately reserved bounded diagnostic, never a substitute GF answer.
        previous_status = result['status']
        result.update(status='retention_incomplete', serialization_failure=type(error).__name__)
        diagnostic = dict(schema=SCHEMA, status='retention_incomplete',
                          previous_status=previous_status, stage=result['stage'],
                          native=result['native'], work=dict(meter.work),
                          parser_status=(result['parser'] or {}).get('status'),
                          parser_completed_terms=((result['parser'] or {}).get('work') or {}).get('completed_terms'),
                          error=dict(type=type(error).__name__, message=str(error)[:512]),
                          diagnostic_prepaid_bit_charge=_FAILURE_BIT_CHARGE,
                          diagnostic_byte_cap=_FAILURE_BYTES)
        # The whole independent allowance is charged when this branch is
        # entered, even if the bounded fallback itself fails. Its record carries
        # that prepaid charge, so it does not need to contain its own last-write
        # counter. Measured detail is also returned to the surrounding driver.
        result['diagnostic_prepaid_bit_charge'] = _FAILURE_BIT_CHARGE
        emergency = _Meter(dict(DEFAULT_CAPS, max_metadata_bytes=_FAILURE_BYTES,
                                max_wrapper_bit_work=_FAILURE_BIT_CHARGE))
        try:
            result['diagnostic_binding'] = _write_json(
                directory/'retention-failure.json', diagnostic, emergency)
        except Exception as diagnostic_error:
            # Even a failed emergency write returns the acquired native/parser
            # prefix and both paid ledgers to the enclosing driver.
            result['diagnostic_failure'] = dict(
                type=type(diagnostic_error).__name__, message=str(diagnostic_error)[:512])
        finally:
            result['diagnostic_work'] = dict(emergency.work)
    result['closing_work'] = dict(meter.work)
    return result


def acquire_three_band(request, case_directory, expected_bindings, caps=None, parser_caps=None):
    """See the bounded acquisition contract; this function invokes native code.

    Call only under a frozen execution declaration. The decimal-policy change
    is bounded, single-threaded and restored even if setup or retention raises.
    """
    if threading.active_count() != 1:
        raise ValueError('runner requires a single-threaded caller')
    old_digits = sys.get_int_max_str_digits() if hasattr(sys, 'get_int_max_str_digits') else None
    try:
        if old_digits is not None:
            sys.set_int_max_str_digits(20000)
        return _acquire_three_band(request, case_directory, expected_bindings, caps, parser_caps)
    finally:
        if old_digits is not None:
            sys.set_int_max_str_digits(old_digits)

