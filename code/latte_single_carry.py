"""Bounded external LattE acquisition for one actual single-carry polytope.

Source-only until separately declared controls authorize calls. Importing this
module does not inspect native artifacts, construct an instance, or run LattE.
The returned GF has external-algorithm assurance, not a replayed cone proof.
"""

import hashlib
import json
import math
import os
from pathlib import Path
import resource
import signal
import stat
import subprocess
import sys
import threading
import time

import latte_unimodular_parser as rat_parser


SCHEMA = 'latte-single-carry-v1'
PREFIX = Path('/Users/sasha/rumor/round13_sources/latte-checked-writer-local')
SOURCE = Path('/Users/sasha/rumor/round13_sources/latte-checked-writer-source')
GRAMMAR_SOURCE = Path('/Users/sasha/rumor/round13_sources/latte-source')
COUNT = PREFIX / 'bin/count'
OPTIONS = ('--dual', '--maxdet=1', '--multivariate-generating-function')
PARSER_SHA256 = 'd917850fe8d7c0503000565bf77cdd4e9db21d00cafb1aa86a11c574520df828'
NATIVE_FILES = {
    'count': COUNT,
    'liblatte': PREFIX / 'lib/liblatte.0.dylib',
    'scdd_gmp': Path('/opt/homebrew/bin/scdd_gmp'),
    'libntl': Path('/opt/homebrew/opt/ntl/lib/libntl.45.dylib'),
    'libcddgmp': Path('/opt/homebrew/opt/cddlib/lib/libcddgmp.0.dylib'),
    'libgmpxx': Path('/opt/homebrew/opt/gmp/lib/libgmpxx.4.dylib'),
    'libgmp': Path('/opt/homebrew/opt/gmp/lib/libgmp.10.dylib'),
    'build_config': SOURCE / 'code/config.h',
    'writer': GRAMMAR_SOURCE / rat_parser.WRITER_PATH,
    'actual_writer': SOURCE / rat_parser.WRITER_PATH,
    'writer_patch': Path(__file__).resolve().parent / 'native/latte-checked-writer.patch',
    'runner': Path(__file__).resolve(),
    'parser': Path(rat_parser.__file__).resolve(),
}
PINNED_HASHES = {
    'count': 'f52aaf161db51630777bb90abec8ad2f42f621740f21d0ecd8c742588d286c23',
    'liblatte': '93632ef9a94d36edb78591764dfdcca09622ae63c13a92d0c6eaf89f3059443a',
    'build_config': '0c218914742580d644b42a75abd21c8f99f93ea2880eba0c2719b56691d75126',
    'writer': rat_parser.WRITER_SHA256,
    'actual_writer': 'b8e63d7f83d15fa3382b08c70375f28ced8f35dcc6ab08a7e70b62c86fbeda54',
    'writer_patch': '25ded4007cd52caf00804eb3b3b9bfd7f077cb85f6d604a87c1f57efcae7481a',
    'parser': PARSER_SHA256,
}
FIELDS = ('h', 'p', 'c', 'alpha', 'beta', 'A', 'B', 'L', 'U')
DEFAULT_CAPS = dict(
    max_input_bits=16384, max_h=8192, max_intermediate_bits=65536,
    max_hrep_bytes=1024*1024, max_binding_file_bytes=64*1024*1024,
    max_binding_total_bytes=256*1024*1024,
    wall_milliseconds=60000, cpu_seconds=60, poll_milliseconds=50,
    max_open_files=128, max_native_file_bytes=16*1024*1024,
    max_log_bytes=2*1024*1024, max_rat_bytes=16*1024*1024,
    max_case_files=64, max_case_bytes=64*1024*1024,
    max_manifest_bytes=64*1024*1024, max_metadata_bytes=32*1024*1024,
    max_wrapper_bit_work=10**12)
_CHUNK = 65536
_FAILURE_BYTES = 65536
_FAILURE_BIT_CHARGE = 10**8


class _Stop(Exception):
    def __init__(self, status, reason, detail=None):
        super().__init__(reason)
        self.status, self.reason, self.detail = status, reason, detail


def _caps(raw):
    if raw is None:
        return dict(DEFAULT_CAPS)
    if not isinstance(raw, dict) or len(raw) > len(DEFAULT_CAPS):
        raise ValueError('invalid runner cap dictionary')
    out = dict(DEFAULT_CAPS)
    for key, value in raw.items():
        if key not in out or type(value) is not int or value < 0 or value.bit_length() > 64:
            raise ValueError('invalid runner cap')
        out[key] = value
    if out['poll_milliseconds'] < 1 or out['poll_milliseconds'] > 1000:
        raise ValueError('poll interval must be between one and one thousand milliseconds')
    return out


class _Meter:
    def __init__(self, caps):
        self.caps = caps
        self.active_binding = None
        self.work = dict(wrapper_selected_bit_work=0, binding_bytes_hashed=0,
                         artifact_bytes_hashed=0, metadata_bytes_measured=0,
                         metadata_bytes_written=0, directory_entries_checked=0,
                         monitor_polls=0, native_spawn_attempts=0,
                         native_started=0, parser_calls=0)

    def guard(self, name, amount):
        if amount > self.caps[name]:
            raise _Stop('resource_limit', name, dict(cap=self.caps[name], attempted=amount))

    def charge(self, amount):
        total = self.work['wrapper_selected_bit_work'] + amount
        self.guard('max_wrapper_bit_work', total)
        self.work['wrapper_selected_bit_work'] = total


def _platform():
    system = os.uname()
    return dict(sys_platform=sys.platform,
                uname=dict(sysname=system.sysname, release=system.release,
                           version=system.version, machine=system.machine),
                python=sys.version, system_dependencies=['/bin/sh', '/bin/rm',
                    '/usr/lib/libSystem.B.dylib', '/usr/lib/libc++.1.dylib'])


def _hash_file(path, maximum, meter, counter):
    before = path.stat()
    if not stat.S_ISREG(before.st_mode) or before.st_size > maximum:
        raise _Stop('resource_limit', 'file hash bound', dict(path=str(path), bytes=before.st_size))
    digest = hashlib.sha256()
    read = 0
    with path.open('rb') as stream:
        while True:
            # At most one fixed-size chunk beyond the expected end is read;
            # a changing file is rejected, never adopted as a stable binding.
            meter.charge(64 * (_CHUNK + 1))
            block = stream.read(_CHUNK)
            meter.work[counter] += len(block)
            read += len(block)
            if read > maximum:
                raise _Stop('resource_limit', 'file grew beyond hash bound')
            if not block:
                break
            digest.update(block)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns, before.st_ino) != (
            after.st_size, after.st_mtime_ns, after.st_ino) or read != before.st_size:
        raise _Stop('binding_error', 'file changed during hash', str(path))
    return dict(bytes=read, sha256=digest.hexdigest())


def _bindings(meter, progress=None):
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
        if name in PINNED_HASHES and record['sha256'] != PINNED_HASHES[name]:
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


def _validated_request(raw, meter):
    if not isinstance(raw, dict) or len(raw) != len(FIELDS) or set(raw) != set(FIELDS):
        raise _Stop('invalid', 'request fields do not match the single-carry interface')
    for name in FIELDS:
        value = raw[name]
        if type(value) is not int:
            raise _Stop('invalid', 'request values must be integers', name)
        meter.guard('max_input_bits', max(1, value.bit_length()))
    h = raw['h']
    if h < 2:
        raise _Stop('invalid', 'h must be at least two')
    meter.guard('max_h', h)
    meter.guard('max_intermediate_bits', h+3)
    width = max(h+1, *(max(1, raw[name].bit_length()) for name in FIELDS))
    meter.guard('max_intermediate_bits', 2*width+4)
    meter.charge(1024 * (width+1)**2)
    K = 1 << h
    p, c = raw['p'], raw['c']
    if p <= 0 or p > K//2 or (K//2) % p:
        raise _Stop('invalid', 'p must be a positive divisor of K/2')
    if c <= 0 or c >= K or c % 2 != 1:
        raise _Stop('invalid', 'c must be a canonical odd unit modulo K')
    if not 0 <= raw['A'] <= raw['B'] <= K//2:
        raise _Stop('invalid', 'source interval must lie in [0,K/2)')
    if not 0 <= raw['L'] <= raw['U'] <= p:
        raise _Stop('invalid', 'raw target interval must lie in [0,p)')
    return dict(raw), K


def _hrep(q, K, meter):
    A, B, L, U = (q[x] for x in ('A', 'B', 'L', 'U'))
    alpha, beta, p, c = (q[x] for x in ('alpha', 'beta', 'p', 'c'))
    rows = ((1-2*A, 2, 0, 0), (2*B-1, -2, 0, 0),
            (2*beta-2*L+1, 2*alpha, -2*p, 0),
            (2*U-1-2*beta, -2*alpha, 2*p, 0),
            (c-K, 2*c, 0, -2*K), (2*K-c, -2*c, 0, 2*K))
    # The global bounded decimal policy is installed for this invocation.
    width = max(1, *(x.bit_length() for row in rows for x in row))
    meter.guard('max_intermediate_bits', width)
    meter.charge(48 * (width+1)**2)
    bound = 8 + 24 * (width+4)
    meter.guard('max_hrep_bytes', bound)
    text = '6 4\n' + ''.join(' '.join(str(x) for x in row)+'\n' for row in rows)
    data = text.encode('ascii')
    meter.guard('max_hrep_bytes', len(data))
    return rows, data


def _json_charge(value, meter, depth=0):
    if depth > 32:
        raise _Stop('resource_limit', 'metadata depth')
    if value is None or type(value) is bool:
        meter.charge(64)
    elif type(value) is int:
        width = max(1, value.bit_length())
        if width > 65536:
            raise _Stop('resource_limit', 'metadata integer width')
        meter.charge(8*(width+1)**2)
    elif type(value) is float:
        if not math.isfinite(value):
            raise _Stop('invalid', 'nonfinite metadata float')
        meter.charge(1024)
    elif type(value) is str:
        if len(value) > 65536:
            raise _Stop('resource_limit', 'metadata string width')
        meter.charge(32*(len(value)+1))
    elif type(value) in (list, tuple):
        for item in value:
            _json_charge(item, meter, depth+1)
    elif type(value) is dict:
        for key, item in value.items():
            if type(key) is not str:
                raise _Stop('invalid', 'nonstring metadata key')
            _json_charge(key, meter, depth+1)
            _json_charge(item, meter, depth+1)
    else:
        raise _Stop('invalid', 'unsupported metadata type')


def _write_json(path, value, meter):
    encoder = json.JSONEncoder(ensure_ascii=True, allow_nan=False, separators=(',', ':'))
    _json_charge(value, meter)
    total = 0
    for token in encoder.iterencode(value):
        total += len(token)
        meter.work['metadata_bytes_measured'] += len(token)
        meter.guard('max_metadata_bytes', total)
        meter.charge(8*len(token))
    _json_charge(value, meter)
    digest = hashlib.sha256()
    written = 0
    with path.open('xb') as stream:
        for token in encoder.iterencode(value):
            chunk = token.encode('ascii')
            meter.charge(64*(len(chunk)+1))
            stream.write(chunk)
            written += len(chunk)
            meter.work['metadata_bytes_written'] += len(chunk)
            digest.update(chunk)
    if written != total:
        raise _Stop('runner_error', 'metadata changed between serialization passes')
    return dict(path=str(path), bytes=written, sha256=digest.hexdigest())


def _inventory(directory, meter, guarded):
    rows = []
    total = 0
    with os.scandir(directory) as entries:
        for entry in entries:
            meter.charge(2048)
            meter.work['directory_entries_checked'] += 1
            if len(rows) >= meter.caps['max_case_files']:
                raise _Stop('resource_limit', 'max_case_files')
            try:
                info = entry.stat(follow_symlinks=False)
            except FileNotFoundError:
                # Native scratch files can disappear between enumeration and
                # stat. The guard measures retained files, not cumulative I/O.
                continue
            if not stat.S_ISREG(info.st_mode):
                raise _Stop('native_error', 'nonregular native case entry', entry.name)
            rows.append(dict(name=entry.name, bytes=info.st_size))
            total += info.st_size
            if guarded:
                meter.guard('max_native_file_bytes', info.st_size)
                meter.guard('max_case_bytes', total)
                if entry.name in ('stdout.log', 'stderr.log'):
                    meter.guard('max_log_bytes', info.st_size)
                if entry.name == 'carry.in.rat':
                    meter.guard('max_rat_bytes', info.st_size)
    rows.sort(key=lambda row: row['name'])
    return rows


def _kill_group(pid):
    try:
        os.killpg(pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _wait(proc, nonblocking):
    pid, status, usage = os.wait4(proc.pid, os.WNOHANG if nonblocking else 0)
    if not pid:
        return None
    proc.returncode = os.waitstatus_to_exitcode(status)
    return dict(exit_code=proc.returncode, user_seconds=usage.ru_utime,
                system_seconds=usage.ru_stime, maxrss_native_units=usage.ru_maxrss,
                maxrss_unit=('bytes' if sys.platform == 'darwin' else 'kilobytes'),
                input_blocks=usage.ru_inblock, output_blocks=usage.ru_oublock)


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

    command = [str(COUNT), *OPTIONS, 'carry.in']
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


def _manifest(directory, meter, output):
    total = 0
    for item in _inventory(directory, meter, False):
        remaining = meter.caps['max_manifest_bytes'] - total
        if item['bytes'] > remaining:
            output.append(dict(item, hash_status='not_hashed_budget'))
            raise _Stop('resource_limit', 'max_manifest_bytes')
        binding = _hash_file(directory/item['name'], remaining, meter, 'artifact_bytes_hashed')
        output.append(dict(item, **binding, hash_status='complete'))
        total += binding['bytes']


def _acquire_single_carry(request, case_directory, expected_bindings, caps=None, parser_caps=None):
    """Acquire one raw-mask carry GF in a fresh caller-selected directory.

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
                  assurance='pinned_external_algorithm_and_local_unimodular_terms',
                  stage='validation', native={}, artifacts=[], parser=None)
    try:
        # Validate without copying a huge or malformed request into diagnostics.
        query, K = _validated_request(request, meter)
        result['request'] = query
        result['parser_caps'] = rat_parser._caps(parser_caps)
        if result['parser_caps']['max_integer_bits'] > 65536:
            raise _Stop('invalid', 'parser integer cap exceeds outcome serializer width')
        result['gf_substitution'] = dict(linear_form=[query['c'], 0, -K],
                                        prefactor_exponent=(query['c']-1-K)//2)
        result['stage'] = 'bindings_before'
        actual = _bindings(meter)
        if actual != expected_bindings:
            raise _Stop('binding_error', 'declaration bindings differ before native call')
        result['bindings_before'] = actual
        result['stage'] = 'input'
        _write_json(directory/'request.json', dict(request=query, caps=result['caps'],
                    parser_caps=result['parser_caps'], bindings=actual), meter)
        if query['A'] == query['B'] or query['L'] == query['U']:
            result.update(status='complete', stage='direct_empty', terms=[])
        else:
            rows, data = _hrep(query, K, meter)
            result['hrep_rows'] = rows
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
                bound = _hash_file(directory/name, meter.caps['max_hrep_bytes'],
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
            if marker not in log.read_bytes():
                raise _Stop('native_error', 'missing successful GF writer marker')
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


def acquire_single_carry(request, case_directory, expected_bindings, caps=None, parser_caps=None):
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
        return _acquire_single_carry(request, case_directory, expected_bindings, caps, parser_caps)
    finally:
        if old_digits is not None:
            sys.set_int_max_str_digits(old_digits)
