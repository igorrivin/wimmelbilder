# Isolated certified-box cone-input build

This records **build preparation only**. No native instance, parser call,
GF evaluation or reference arithmetic ran. The published single-carry
source, installation and successful/failed controls remain unchanged.

The new detached worktree is
`/Users/sasha/rumor/round13_sources/latte-certified-box-source`, at official
commit `25ca330b6e7b827210f1eeeeac466a1467925fb3`. Its installation prefix is
`/Users/sasha/rumor/round13_sources/latte-certified-box-local`.
Only the two independently reviewed patches were applied:

| Patch | Bytes | SHA-256 |
|---|---:|---|
| `code/native/latte-checked-writer.patch` | 1,099 | `25ded4007cd52caf00804eb3b3b9bfd7f077cb85f6d604a87c1f57efcae7481a` |
| `code/native/latte-certified-box-input.patch` | 5,143 | `5b6066f102cd5c001199676de0f0a88dab64fdc0e69b66cb75a2f479a937d326` |

The tracked diff changes only `ReadPolyhedron.cpp`, `ReadPolyhedron.h`
and `genFunction/maple.cpp`: 101 insertions and one deletion. The new
reader consumes exactly eight explicit rational vertices with primitive
independent inward rays and coefficient one, then an `END` token and EOF.
Canonical integer tokens use dynamically allocated NTL integers with the
reviewed 20,000-character bound. The wrapper's affine-box certificate is
still needed to establish the global relationship among those cones.

The unchanged checked writer reports stream failures. All other native
decomposition algorithms remain unchanged. Avoiding the old external CDD
input route is a source-path fact; this build does not establish successful
wide acquisition or a global signed-decomposition certificate.

## Commands and retained logs

The authorized build session was `84065`. These four commands completed
with exit zero, sequentially:

```sh
./autogen.sh
./configure \
  --prefix=/Users/sasha/rumor/round13_sources/latte-certified-box-local \
  --with-gmp=/opt/homebrew/opt/gmp \
  --with-ntl=/opt/homebrew/opt/ntl \
  --with-cddlib=/opt/homebrew/opt/cddlib \
  --with-lidia=no --with-4ti2=no --with-topcom=no \
  CXXFLAGS='-O2 -std=c++14'
make -j4
make install
```

Configure/compiler feature checks are software preparation, not lattice
controls. Logs under `/Users/sasha/rumor/round13_sources` are:

| File | Bytes | SHA-256 |
|---|---:|---|
| `latte-certified-box-autogen.log` | 8,494 | `d3e761b665b7c2913dba9fe514150599a819afbb2d97cc1a82e1eee369946f74` |
| `latte-certified-box-configure.log` | 18,041 | `7ef9f06d88db508e94af588fd30dee56a27b298cb9e147392e010ba7342ee312` |
| `latte-certified-box-make.log` | 224,750 | `c1c9449b12611783c69fa8b0e8b36d5a933b88b0f20ca3794f8476565ddc0021` |
| `latte-certified-box-install.log` | 22,285 | `d1c549f791992e613ec2c2d23236cf67e48929e14b79055d32c5d768bed6b760` |

The sequential command/exit/elapsed ledger is
`latte-certified-box-build-progress.json`, SHA-256
`3d8127ca27e06b26b38b85108af6beb8a82285668f6157db4c5ae89d73d6b7d9`.
Elapsed seconds were respectively 8.778301, 27.491305, 44.498154 and
1.734198; these are build times only.

## Inspected artifacts and wrapper seal

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `bin/count` | 37,704 | `6c0a32ce6b4487133fff26e780fe7d423f9b74ef6e91f2130844887da8b13105` |
| `lib/liblatte.0.dylib` | 1,139,776 | `aba8d4737ac6eb0cf7a81d27296aa70f09946e55cb64ae048cf5fcdccb91b73e` |
| `code/config.h` | 30,737 | `d7b3ea93bc398d794d15edd456b8c316b9cf50fe23cbc5fc97509ba616d51dce` |
| `code/latte/ReadPolyhedron.cpp` | 33,368 | `860e2ec69661a66dfaebc895ceee2d4258d58f20a8dfcca7e0fafaf2c587326e` |
| `code/latte/ReadPolyhedron.h` | 4,290 | `d8c0cf9d8acd3a889780a9ad79af06c203ff9310fefea427b3620312f6bf16dd` |

The actual writer remains SHA-256
`b8e63d7f83d15fa3382b08c70375f28ced8f35dcc6ab08a7e70b62c86fbeda54`.
Read-only `otool -L` inspection confirms this `count` loads the new
isolated liblatte, alongside the same NTL, cddgmp, gmpxx and GMP dynamic
libraries. The declaration for any future execution must bind all those
actual dependencies, the wrapper, parser, both patches and platform.

After this inspection, `latte_three_band.py` received exactly these five
build hashes and the input-patch hash. Its geometry and process code did
not change. The older checked-writer count and liblatte were rehashed and
still match `f52aaf161db51630…` and `93632ef9a94d36ed…` respectively.
No prior source/build/result was replaced. The v2 wrapper remains
**unexecuted**; a separate checker, reviewed declaration, fixed fresh paths
and explicit execution authorization are required before instance calls.
