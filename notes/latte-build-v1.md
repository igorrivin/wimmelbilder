# Isolated LattE build for the carry acquisition interface

The official [LattE integrale source](https://github.com/latte-int/latte)
was built at commit `25ca330b6e7b827210f1eeeeac466a1467925fb3`.
No tracked source file was modified. Generated configure/build files
are external to this repository. This records a software build, not a
lattice-count experiment or a numerical validation of the algorithm.

The source directory is
`/Users/sasha/rumor/round13_sources/latte-source`; the isolated installation
prefix is `/Users/sasha/rumor/round13_sources/latte-local`.
The existing Homebrew libraries were GMP 6.3.0, NTL 11.6.0 and cddlib
0.94n. No system installation or dependency upgrade was performed.

The commands, each with exit status zero, were:

```sh
./autogen.sh
./configure \
  --prefix=/Users/sasha/rumor/round13_sources/latte-local \
  --with-gmp=/opt/homebrew/opt/gmp \
  --with-ntl=/opt/homebrew/opt/ntl \
  --with-cddlib=/opt/homebrew/opt/cddlib \
  --with-lidia=no --with-4ti2=no --with-topcom=no \
  CXXFLAGS='-O2 -std=c++14'
make -j4
make install
```

The installed `bin/count` has 37,704 bytes and SHA-256
`06958e391172416f74bca1fa7527adc4639c1ac35d34646667c986be1dac7410`.
Its installed `lib/liblatte.0.dylib` has 1,005,488 bytes and SHA-256
`ea5a7544051ccf535205e338525fa1bab6e869b3212db889ae7939a9e195c92c`.
These artifacts are dynamically linked to the named arithmetic libraries;
their hashes alone do not bind those libraries. A subsequent experiment
must bind the actual dependencies along with its executable, source,
input, options, parser and output records.

The inspected driver accepts
`--dual --maxdet=1 --multivariate-generating-function` and writes a
bare signed sum to `<input>.rat`. The inspected writer is
`code/latte/genFunction/maple.cpp`, specifically
`GeneratingFunctionWritingConeConsumer` and
`writeTermOfGeneratingFunctionToFile`. The upcoming parser should accept
its limited monomial grammar as data, retain integer signs and exponents,
and require unimodular three-ray leaves. An empty output is not by itself
an independently checked emptiness proof.

No native lattice invocation is part of this build record. A bounded
acquisition experiment needs its own fixed recipes, resource limits and
failure records. The distinction between a bound external algorithm and
a replayed split/apex certificate is specified in the
[acquisition note](single-carry-cone-acquisition.md).
