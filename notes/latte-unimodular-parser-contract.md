# Proposed bounded LattE term parser

This is the source-only contract for
[latte_unimodular_parser.py](../code/latte_unimodular_parser.py).
No native counting invocation, parser arithmetic control, or field
evaluation was performed while preparing it. Syntax compilation and
static review are preparation steps, not numerical validation.

## 1. Bound writer and deliberately narrow language

The inspected source is official LattE commit
`25ca330b6e7b827210f1eeeeac466a1467925fb3`, specifically
[code/latte/genFunction/maple.cpp](https://github.com/latte-int/latte/blob/25ca330b6e7b827210f1eeeeac466a1467925fb3/code/latte/genFunction/maple.cpp).
The inspected writer bytes have SHA-256
`e5e24400c996b07ac8c368bbf97067f8a266e0bdde535cac96b9924be8eea5f7`.
`GeneratingFunctionWritingConeConsumer` writes a bare sum of terms,
separated by ` + ` and newlines. It does not write the `gF:=` assignment
or trailing semicolon used by the distinct `.maple` wrapper.

`parse_latte_rat(data, caps=None)` takes immutable `bytes`. Its restricted
term grammar is:

```text
sum        := term ("+" term)* | empty
term       := coefficient? monomial "/(" factor "*" factor "*" factor ")"
coefficient:= "(-1)*" | "(1)*"
factor     := "(1-" monomial ")"
monomial   := "1" | variable ("*" variable)*
variable   := "x[" index "]" exponent?
index      := "0" | "1" | "2"
exponent   := "^" integer_at_least_two | "^(-" positive_integer ")"
```

Only ASCII whitespace is ignored, and no leading zeros occur in integer
tokens. Variable indices must be strictly increasing within each monomial;
there are at most three. An absent exponent is one, and absent variables
have exponent zero. The writer omits coefficient one; accepting its
explicit `(1)*` spelling is a harmless documented extension. All signed
exponents are retained exactly. A denominator monomial may syntactically
be one, but then its zero ray fails the determinant check.

The parser rejects numerator sums, coefficients other than plus or minus
one, rational coefficients, powers or products of arbitrary expressions,
assignments, semicolons, comments, extra variables and trailing separators.
In particular it does not parse a larger-index fundamental-parallelepiped
numerator and silently collapse it modulo two. There is no `eval`, AST
evaluation, shell invocation or expression interpreter.

## 2. Local geometric validation and result interface

Every accepted term has one numerator vector and exactly three denominator
ray vectors in the fixed three-coordinate order. Their determinant is
checked to equal plus or minus one. This also implies that every ray is
nonzero and primitive; no ray normalization or sign change is performed.
The list order is retained. The resulting objects have the existing jet
input fields `sign`, `numerator`, and `rays`.

A `complete` result has a `terms` list and consumes the entire input.
Its SHA-256, byte count, source writer binding and per-term byte spans and
determinants are retained. Whitespace-only or empty bytes are accepted as
the syntactic empty sum. That is **not** an independent certificate that
a native process successfully proved emptiness.

An `invalid` or `resource_limit` result has `validated_prefix`, never the
complete-expression key `terms`. It retains all committed terms and their
spans, the byte offset, current term index, stage, work counters, cap and
attempted amount when applicable. A locally validated term whose commit
would exceed the payload cap is not appended; its consumed bytes and
determinant check remain in the work ledger. A later malformed separator
can therefore leave a useful prefix while correctly rejecting the whole
input. The caller must require `status == "complete"` before evaluation.

Bad Python argument types or malformed cap dictionaries raise an ordinary
`TypeError`/`ValueError` before parsing. A declared resource cap or malformed
input bytes returns the structured result. Host allocation failures,
process termination and I/O belong to the enclosing driver, which must
retain their own outcomes. This module performs no file I/O.

## 3. Caps and logical accounting

The proposed defaults, which a future declaration must bind, are:

| Cap | Default |
|---|---:|
| Input bytes | 16 MiB |
| Terms | 4,096 |
| Integer magnitude bits | 16,384 |
| Intermediate integer bits | 49,156 |
| Logical payload bits | 256 Mi bits |
| Selected bit-work charge | $10^{12}$ |

Cap overrides are nonnegative integers of at most 64 bits. Input size is
checked before hashing or scanning. The parser reserves one live input
buffer, fixed metadata and fixed-count integer scratch before work. It
does not decode or duplicate the full byte string. Decimal numbers are
accumulated one digit at a time, with a conservative digit guard, a
pre-operation intermediate bound and the exact magnitude cap after each
digit. No large decimal token is passed to Python's string-to-integer
converter. All determinant operations have a bound of $3B+3$ bits when
ray coordinates have at most $B$ bits, and are charged before arithmetic.

Committed term storage is charged using actual coordinate widths plus
fixed container and byte-span allowances. The ledger includes byte scans,
decimal digits, integer tokens, maximum completed explicit integer-token
width, determinant checks,
completed terms and conservative selected bit work. The payload measure
is a declared logical encoding allowance, not a claim to measure Python
resident memory or operating-system allocations. A bounded diagnostic
result is retained even when the requested cap cannot accommodate the
initial work envelope; it cannot contain an acquired term in that case.
External file reading, process execution, serialization, native output
production and any downstream jets are separately charged by the caller.

## 4. What remains outside the parser

Successful local parsing does not prove that the signed sum equals the
requested polytope generating function. The integration must bind the
exact padded integer H-representation, pinned binary and libraries,
options including dual determinant-one decomposition, exit status and
output bytes. It must also ensure that an empty or incomplete native file
is never treated as success after a native failure or cap. The stronger
split/apex replay described in the
[cone-acquisition note](single-carry-cone-acquisition.md) requires more
than an unmodified final `.rat` file provides.

The parser neither invokes LattE nor supplies a native execution budget.
Those are separate, still unexecuted integration steps. Any later parser
controls require a reviewed declaration; no prospective pass is inferred
from syntax compilation or the writer inspection.
