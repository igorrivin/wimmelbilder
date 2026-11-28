"""Bounded parser for pinned LattE's three-dimensional signed .rat output.

This parses data, never executes Maple or Python expressions. A complete
result validates syntax and individual unimodular terms, not their global
generating-function identity. No file I/O, subprocess, or tests run on import.
"""

import hashlib


SCHEMA = 'latte-unimodular-parser-v1'
LATTE_COMMIT = '25ca330b6e7b827210f1eeeeac466a1467925fb3'
WRITER_PATH = 'code/latte/genFunction/maple.cpp'
WRITER_SHA256 = 'e5e24400c996b07ac8c368bbf97067f8a266e0bdde535cac96b9924be8eea5f7'
DEFAULT_CAPS = {
    'max_input_bytes': 16 * 1024 * 1024,
    'max_terms': 4096,
    'max_integer_bits': 16384,
    'max_intermediate_bits': 49156,
    'max_payload_bits': 256 * 1024 * 1024,
    'max_bit_work': 10**12,
}
_SPACE = (9, 10, 11, 12, 13, 32)


class _Stop(Exception):
    def __init__(self, status, reason, cap=None, attempted=None):
        super().__init__(reason)
        self.status, self.reason = status, reason
        self.cap, self.attempted = cap, attempted


def _caps(raw):
    if raw is None:
        return dict(DEFAULT_CAPS)
    if not isinstance(raw, dict) or len(raw) > len(DEFAULT_CAPS):
        raise ValueError('caps must be a bounded dictionary')
    result = dict(DEFAULT_CAPS)
    for key, value in raw.items():
        if key not in DEFAULT_CAPS:
            raise ValueError('unknown parser cap')
        if type(value) is not int or value < 0 or value.bit_length() > 64:
            raise ValueError('parser caps must be nonnegative integers of at most 64 bits')
        result[key] = value
    return result


class _Parser:
    def __init__(self, data, caps):
        self.data = data
        self.caps = _caps(caps)
        self.offset = 0
        self.stage = 'input'
        self.active_term = None
        self.digest = None
        self.terms = []
        self.spans = []
        self.work = dict(input_bytes=len(data), scanned_bytes=0,
                         integer_tokens=0, decimal_digits=0,
                         maximum_integer_bits=0, determinant_checks=0,
                         completed_terms=0, selected_bit_work=0,
                         retained_term_bits=0, peak_payload_bits=0)
        self.fixed_payload = 0

    def limit(self, name, value):
        if value > self.caps[name]:
            raise _Stop('resource_limit', 'parser resource cap', name, value)

    def charge(self, amount):
        proposed = self.work['selected_bit_work'] + amount
        self.limit('max_bit_work', proposed)
        self.work['selected_bit_work'] = proposed

    def invalid(self, reason):
        raise _Stop('invalid', reason)

    def skip(self):
        while self.offset < len(self.data) and self.data[self.offset] in _SPACE:
            self.charge(8)
            self.offset += 1
            self.work['scanned_bytes'] += 1

    def peek(self):
        self.skip()
        self.charge(8)
        return self.data[self.offset] if self.offset < len(self.data) else None

    def take(self, token):
        self.skip()
        self.charge(8 * (len(token) + 1))
        # Every token is a fixed, short bytes literal; no input slice is made.
        if not self.data.startswith(token, self.offset):
            self.invalid('unexpected token')
        self.offset += len(token)
        self.work['scanned_bytes'] += len(token)

    def decimal(self, negative=False):
        self.skip()
        start = self.offset
        value = 0
        digits = 0
        # This rational upper bound avoids constructing 10**bits or decoding a
        # huge integer token. The exact bit cap is checked after each digit.
        digit_cap = (self.caps['max_integer_bits'] * 30103) // 100000 + 2
        while self.offset < len(self.data):
            digit = self.data[self.offset] - 48
            if digit < 0 or digit > 9:
                break
            if digits and self.data[start] == 48:
                self.invalid('leading zero in integer token')
            if digits + 1 > digit_cap:
                raise _Stop('resource_limit', 'integer token too long',
                            'max_integer_bits', self.caps['max_integer_bits'] + 1)
            width = max(1, value.bit_length())
            self.limit('max_intermediate_bits', width + 4)
            self.charge(16 * (width + 4))
            value = value * 10 + digit
            self.offset += 1
            self.work['scanned_bytes'] += 1
            self.work['decimal_digits'] += 1
            digits += 1
            self.limit('max_integer_bits', max(1, value.bit_length()))
        if not digits:
            self.invalid('missing decimal integer')
        self.work['integer_tokens'] += 1
        self.work['maximum_integer_bits'] = max(
            self.work['maximum_integer_bits'], max(1, value.bit_length()))
        if negative:
            if value == 0:
                self.invalid('negative zero is not writer syntax')
            self.charge(max(1, value.bit_length()))
            return -value
        return value

    def monomial(self):
        # Fixed length containers are covered by the pre-reserved scratch.
        vector = [0, 0, 0]
        if self.peek() == 49:
            self.take(b'1')
            return vector
        previous = -1
        while True:
            self.take(b'x[')
            index = self.peek()
            if index not in (48, 49, 50):
                self.invalid('variable index must be zero, one, or two')
            index -= 48
            self.take(bytes((48 + index,)))
            self.take(b']')
            if index <= previous:
                self.invalid('variables must appear once in increasing order')
            previous = index
            exponent = 1
            if self.peek() == 94:
                self.take(b'^')
                if self.peek() == 40:
                    self.take(b'(')
                    self.take(b'-')
                    exponent = self.decimal(negative=True)
                    self.take(b')')
                else:
                    exponent = self.decimal()
                    if exponent < 2:
                        self.invalid('noncanonical positive exponent')
            self.limit('max_integer_bits', max(1, exponent.bit_length()))
            vector[index] = exponent
            if self.peek() != 42:
                return vector
            self.take(b'*')
            # A monomial product may contain only the next variable. Products
            # of denominator factors are outside their own closing parenthesis.
            if self.peek() != 120:
                self.invalid('monomial product requires a variable')

    def term(self):
        sign = 1
        if self.peek() == 40:
            self.take(b'(')
            if self.peek() == 45:
                self.take(b'-')
                sign = -1
            coefficient = self.decimal()
            self.take(b')')
            self.take(b'*')
            if coefficient != 1:
                self.invalid('term coefficient must be plus or minus one')
        numerator = self.monomial()
        self.take(b'/')
        self.take(b'(')
        rays = []
        for index in range(3):
            if index:
                self.take(b'*')
            self.take(b'(1-')
            rays.append(self.monomial())
            self.take(b')')
        self.take(b')')
        width = max(1, *(v.bit_length() for row in rays for v in row))
        self.limit('max_intermediate_bits', 3 * width + 3)
        # Includes all products/sums, signs, comparisons and fixed containers;
        # this is a conservative logical bit-work charge, not measured time.
        self.charge(128 * (width + 1)**2)
        a, b, c = rays
        determinant = (a[0] * (b[1]*c[2] - b[2]*c[1])
                       - a[1] * (b[0]*c[2] - b[2]*c[0])
                       + a[2] * (b[0]*c[1] - b[1]*c[0]))
        self.work['determinant_checks'] += 1
        if determinant not in (-1, 1):
            self.invalid('denominator rays must have determinant plus or minus one')
        # Unimodularity implies each ray is primitive and nonzero; no separate
        # Euclidean gcd or normalization is performed or needed.
        term = dict(sign=sign, numerator=numerator, rays=rays)
        return term, determinant

    def commit(self, term, determinant, start, stop):
        widths = sum(max(1, v.bit_length()) for v in term['numerator'])
        widths += sum(max(1, v.bit_length()) for row in term['rays'] for v in row)
        # Twelve integer slots, nested list/dict metadata, a sign and a compact
        # byte-span/determinant certificate. Input bytes are separately live.
        size = widths + 8192 + 4 * max(1, len(self.data).bit_length())
        retained = self.work['retained_term_bits'] + size
        payload = self.fixed_payload + retained
        self.limit('max_payload_bits', payload)
        self.charge(size)
        self.terms.append(term)
        self.spans.append(dict(start=start, stop=stop, determinant=determinant))
        self.work['retained_term_bits'] = retained
        self.work['peak_payload_bits'] = max(self.work['peak_payload_bits'], payload)
        self.work['completed_terms'] += 1

    def run(self):
        status, reason, cap, attempted = 'complete', None, None, None
        try:
            self.limit('max_input_bytes', len(self.data))
            # One input buffer, fixed result metadata, and bounded scratch for
            # twelve exponents and the determinant. This also pays for hashing
            # state; hashlib consumes the original bytes without copying them.
            self.fixed_payload = (8 * len(self.data) + 32768
                                  + 64 * (3*self.caps['max_integer_bits'] + 16))
            self.limit('max_payload_bits', self.fixed_payload)
            self.work['peak_payload_bits'] = self.fixed_payload
            self.charge(64 * (len(self.data) + 1))
            self.digest = hashlib.sha256(self.data).hexdigest()
            self.stage = 'terms'
            self.skip()
            while self.offset < len(self.data):
                self.active_term = len(self.terms)
                self.limit('max_terms', self.active_term + 1)
                start = self.offset
                term, determinant = self.term()
                stop = self.offset
                self.commit(term, determinant, start, stop)
                self.active_term = None
                self.skip()
                if self.offset == len(self.data):
                    break
                self.take(b'+')
                self.skip()
                if self.offset == len(self.data):
                    self.invalid('trailing sum separator')
            self.stage = 'complete'
        except _Stop as stop:
            status, reason, cap, attempted = (stop.status, stop.reason,
                                            stop.cap, stop.attempted)
        result = dict(schema=SCHEMA, status=status, reason=reason,
                      cap=cap, attempted=attempted, caps=dict(self.caps),
                      source=dict(commit=LATTE_COMMIT, writer=WRITER_PATH,
                                  writer_sha256=WRITER_SHA256),
                      input_sha256=self.digest, input_bytes=len(self.data),
                      consumed_bytes=self.offset, stage=self.stage,
                      active_term=self.active_term, work=dict(self.work),
                      term_spans=self.spans)
        # A stopped parser never returns a complete-expression key. Its retained
        # prefix is useful for an audit but must not be sent as the whole GF.
        result['terms' if status == 'complete' else 'validated_prefix'] = self.terms
        return result


def parse_latte_rat(data, caps=None):
    """Parse one bounded bytes object from the pinned bare-sum .rat writer.

    Complete results have ``terms`` in the jet evaluator's input schema.
    Invalid/resource results have only ``validated_prefix`` plus diagnostics.
    Empty/ASCII-whitespace input is the syntactic zero sum, not a proof that a
    native run successfully found an empty lattice set. The caller must bind
    subprocess success and the exact native input/output independently.

    Invalid Python argument types/cap dictionaries raise TypeError/ValueError
    before parsing. Malformed .rat bytes and declared cap hits are returned.
    """
    if type(data) is not bytes:
        raise TypeError('data must be immutable bytes')
    return _Parser(data, caps).run()
