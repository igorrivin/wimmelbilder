# Isolated LattE build with checked generating-function output

The original [unmodified build](latte-build-v1.md), source tree, writer
and binary remain unchanged. A separate detached worktree at official
commit `25ca330b6e7b827210f1eeeeac466a1467925fb3` was created at
`/Users/sasha/rumor/round13_sources/latte-checked-writer-source`, with
installation prefix
`/Users/sasha/rumor/round13_sources/latte-checked-writer-local`.
This is a software-build record, not a lattice experiment.

## Minimal output check

The only tracked source change is the 1,099-byte
[writer patch](../code/native/latte-checked-writer.patch), SHA-256
`25ded4007cd52caf00804eb3b3b9bfd7f077cb85f6d604a87c1f57efcae7481a`.
It adds `<cstdlib>`, checks that the generating-function stream opened,
and checks its state after each existing `endl` flush. On failure it
writes a diagnostic and calls `std::exit(EXIT_FAILURE)`.

The original writer could otherwise print the normal completion marker
after an unreported stream failure. A file truncated at a complete term
boundary can still parse, so local parsing alone does not close that
gap. The checks preserve the exact successful `.rat` grammar, signs,
numerator/ray data and cone algorithm. There is no altered count or
fallback algorithm. This addresses stream errors reported to C++; it
does not provide filesystem durability or a global GF proof certificate.

The original grammar-reference writer remains SHA-256
`e5e24400c996b07ac8c368bbf97067f8a266e0bdde535cac96b9924be8eea5f7`.
The instrumented writer is 4,402 bytes, SHA-256
`b8e63d7f83d15fa3382b08c70375f28ced8f35dcc6ab08a7e70b62c86fbeda54`.
The frozen parser continues binding the original grammar reference;
the new native runner additionally binds the actual writer and patch.

## Build and installed artifacts

The commands were the same dependency/configuration choices as the
original build, with a separate installation prefix:

```sh
./autogen.sh
./configure \
  --prefix=/Users/sasha/rumor/round13_sources/latte-checked-writer-local \
  --with-gmp=/opt/homebrew/opt/gmp \
  --with-ntl=/opt/homebrew/opt/ntl \
  --with-cddlib=/opt/homebrew/opt/cddlib \
  --with-lidia=no --with-4ti2=no --with-topcom=no \
  CXXFLAGS='-O2 -std=c++14'
make -j4
make install
```

All four commands completed with exit zero. Their retained logs are
`latte-checked-writer-autogen.log`, `latte-checked-writer-configure.log`,
`latte-checked-writer-make.log` and `latte-checked-writer-install.log`
under `/Users/sasha/rumor/round13_sources`. Configure feature checks and
compilation are build preparation; no lattice instance, parser control,
GF evaluator or numerical-reference suite was invoked.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `bin/count` | 37,704 | `f52aaf161db51630777bb90abec8ad2f42f621740f21d0ecd8c742588d286c23` |
| `lib/liblatte.0.dylib` | 1,121,872 | `93632ef9a94d36edb78591764dfdcca09622ae63c13a92d0c6eaf89f3059443a` |
| worktree `code/config.h` | 30,739 | `0c218914742580d644b42a75abd21c8f99f93ea2880eba0c2719b56691d75126` |

Read-only `otool -L` inspection confirms the new count binary loads the
new isolated liblatte and the same installed NTL, cddgmp, gmpxx and GMP
libraries. The configured external emptiness-check program remains
`/opt/homebrew/bin/scdd_gmp`; it and its cddlib/GMP dependencies must be
bound in the execution declaration. The generated config, all actual
native dependencies, patch, writer, runner, parser and platform are
part of the [runner contract](latte-single-carry-runner-plan.md).

Read-only final hashes also confirm the original count, liblatte and
grammar writer still equal their earlier bindings. No original source,
installation, parser-control fixture or artifact was replaced. Neither
this build nor the narrow instrumentation constitutes a passed native
acquisition experiment. Such calls remain subject to their separate
fixed source/control/resource declaration.
