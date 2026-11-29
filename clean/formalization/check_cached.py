"""Recheck the distilled 55-module proof library using cached Lean/Mathlib artifacts.

Verifies Lean 4.35.0 and exact dependency Git revisions from lake-manifest.json,
then elaborates all 55 proof modules in topological order, the 5 thematic umbrella
modules, and the root Wimmelbilder umbrella module.
"""
from pathlib import Path
import argparse
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parent.parent

MODULES = (
    # 1. Collars & polynomial-cover obstructions (and shared selector prereqs)
    "Collars/EndpointTangentCollars",
    "Collars/CollarLineReadout",
    "Collars/CollarGramVolume",
    "Collars/FixedSlabGram",
    "Collars/ProductWindowCandidates",
    "Collars/IndexedCollarSlack",
    "BinomialSelector/ProgressionPrefixBlocks",
    "BinomialSelector/ProgressionCofactorChildren",
    "BinomialSelector/NormalizedProgressionSelector",
    "Collars/GridPolynomialCover",
    "FourierGaussian/FourierImportance",
    "Collars/FiniteFeatureLeverage",
    # 2. Binomial boundaries & digit selector descent
    "BinomialSelector/SemiprimeBinomialThreshold",
    "BinomialSelector/SemiprimeThinBinomialBand",
    "BinomialSelector/BinomialBlockCutoffDensity",
    "BinomialSelector/BinomialFactorialReadout",
    "BinomialSelector/HalfExponentBinomialReadout",
    "BinomialSelector/PublicEvenRootCover",
    "BinomialSelector/SemiprimeSingularStride",
    "BinomialSelector/BinaryCovarianceTail",
    "BinomialSelector/SharedTailRecurrence",
    # 3. Quadratic character sums, Gaussian masks & Fourier alias packets
    "FourierGaussian/BilinearCharacterSum",
    "FourierGaussian/CompletePeriodCharacterJoin",
    "FourierGaussian/CharacterBandKernel",
    "FourierGaussian/QuadraticTriangleCharacter",
    "FourierGaussian/FiniteMaskProductError",
    "FourierGaussian/FourierAliasRefinement",
    "FourierGaussian/ProductCollisionParameters",
    # 4. Parity isolation, square-zero moments & carry-cut rank obstructions
    "BooleanCarries/TwoPointIsolation",
    "BooleanCarries/PrefixParityIsolation",
    "BooleanCarries/SquareZeroContraction",
    "BooleanCarries/SquareZeroMarkedMoment",
    "BooleanCarries/UniqueTensorImportance",
    "BooleanCarries/CarryPrefixComparator",
    "BooleanCarries/CarryStateTelescope",
    "BooleanCarries/RetainedCarryRowAddition",
    "BooleanCarries/AnchoredCarryIntervalOrder",
    "BooleanCarries/AnchoredCarryBitCut",
    # 5. Group-order streams, close-prime sum search & expected-cost potentials
    "OrderAndCost/StreamPowers",
    "OrderAndCost/GeometricSupport",
    "OrderAndCost/SupportSaturation",
    "OrderAndCost/ResidualAnnihilator",
    "OrderAndCost/ControlProbability",
    "OrderAndCost/TransportRecurrence",
    "OrderAndCost/Discussion",
    "OrderAndCost/WeightedSumCertificate",
    "OrderAndCost/WeightedSumSearch",
    "OrderAndCost/CostTruncation",
    "OrderAndCost/RetryCostComposition",
    "OrderAndCost/SharedProbePrefixCoupling",
    "OrderAndCost/CappedMeanDrift",
    "OrderAndCost/KernelDimensionDescent",
    "OrderAndCost/ExpectedDimensionCredit",
    "OrderAndCost/ConditionalPotentialCost",
    "OrderAndCost/HarmonicMassPotential",
)

UMBRELLAS = (
    "Wimmelbilder/Collars.lean",
    "Wimmelbilder/BinomialSelector.lean",
    "Wimmelbilder/FourierGaussian.lean",
    "Wimmelbilder/BooleanCarries.lean",
    "Wimmelbilder/OrderAndCost.lean",
    "Wimmelbilder.lean",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean", help="Lean 4.35.0 executable")
    parser.add_argument(
        "--packages",
        type=Path,
        default=ROOT / ".lake/packages",
        help="existing Lake package directory with compiled dependencies",
    )
    parser.add_argument(
        "--dependency-overlay",
        type=Path,
        action="append",
        default=[],
        help="additional compiled dependency root (repeatable; read only)",
    )
    args = parser.parse_args()
    packages = args.packages.resolve()
    version = subprocess.check_output([args.lean, "--version"], text=True)
    if "version 4.35.0," not in version:
        raise SystemExit("Expected Lean 4.35.0; found " + version.strip())

    manifest = json.loads((ROOT / "lake-manifest.json").read_text())
    dependencies = []
    for package in manifest["packages"]:
        location = packages / package["name"]
        commit = subprocess.check_output(
            ["git", "-C", str(location), "rev-parse", "HEAD"], text=True
        ).strip()
        if commit != package["rev"]:
            raise SystemExit("Dependency revision mismatch: " + package["name"])
        library = location / ".lake/build/lib/lean"
        if library.is_dir():
            dependencies.append(library)

    target = ROOT / ".lake/build/lib/lean"
    for sub in ("Collars", "BinomialSelector", "FourierGaussian", "BooleanCarries", "OrderAndCost"):
        (target / "Wimmelbilder" / sub).mkdir(parents=True, exist_ok=True)

    overlays = [path.resolve() for path in args.dependency_overlay]
    if any(not path.is_dir() for path in overlays):
        raise SystemExit("Each dependency overlay must be an existing directory")

    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join(
        map(str, [target, ROOT / "formalization", *overlays, *dependencies])
    )

    sources = [Path("Wimmelbilder") / f"{name}.lean" for name in MODULES]
    sources.extend(Path(u) for u in UMBRELLAS)
    for source in sources:
        print("Checking " + str(source), flush=True)
        subprocess.run(
            [
                args.lean,
                "-o",
                str(target / source.with_suffix(".olean")),
                str(ROOT / "formalization" / source),
            ],
            cwd=ROOT,
            env=env,
            check=True,
        )
    print(f"All {len(MODULES)} core modules and {len(UMBRELLAS)} umbrella modules checked.")


if __name__ == "__main__":
    main()
