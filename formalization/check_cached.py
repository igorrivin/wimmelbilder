"""Recheck the proof library using existing Lean/mathlib build artifacts.

No dependencies are fetched or modified. Paths supplied on the command line
are local configuration, not part of the repository's dependency pins.
"""
from pathlib import Path
import argparse
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parent.parent
MODULES = (
    'StreamPowers',
    'GeometricSupport',
    'SupportSaturation',
    'ResidualAnnihilator',
    'ControlProbability',
    'TransportRecurrence',
    'Discussion',
    'InitialDistribution',
    'RestartBound',
    'CollisionCertificate',
    'SmallPrimeCompletion',
    'CayleyFeedback',
    'PrimeDeficiencyProbability',
    'RelationExistence',
    'AcceptedBatch',
    'PowerPermutationCertificate',
    'VariablePowerCycle',
    'RootedRelationGraph',
    'TracePowerSelector',
    'CollisionFiber',
    'CollisionStar',
    'GraphCovers',
    'MonomialCertificate',
    'CompactSubgroups',
    'SubgroupPowerImage',
    'CharacterFilteredImage',
    'CharacterKernel',
    'EqualityPartition',
    'CollisionDerivative',
    'LocalCollisionMass',
    'QuadraticNormCoordinates',
    'WeightedSumCertificate',
    'WeightedSumSearch',
    'GapCost',
    'CostTruncation',
    'SquareZeroContraction',
    'AffineFiberParity',
    'ModularConjunction',
    'BooleanConsequences',
    'TwoPointIsolation',
    'DirectAdder',
    'MomentReadout',
    'CarryColumns',
    'ProjectionReadout',
    'CarryWindows',
    'ReverseDifferentiation',
    'AffineCaseSplit',
    'SparseAffineSplit',
    'PinTemplate',
    'QuadraticCaseSplit',
    'QuadraticWorklist',
    'WorklistGenerators',
    'SemanticFixedPoint',
    'CubicDegreeDrop',
    'EarlyQuadraticReadout',
    'FilteredProjection',
    'AffineRefresh',
    'FlatQuotientDescent',
    'BoundaryProjection',
    'NilpotentFlatness',
    'ValuationFrobenius',
    'ValuationPacket',
    'ArithmeticCubicWitness',
    'RestrictedPivotKernel',
    'SharedSeparator',
    'RestrictedMoments',
    'SharedPushforward',
    'PinRankGrowth',
    'PrefixParityIsolation',
    'QuadraticPhaseElimination',
    'QuadraticPhaseStep',
    'RankTwoAffineSplit',
    'RankTwoOrientations',
    'ParallelCosetMerge',
    'AffineBundleCount',
    'AffineParityStep',
    'QuadraticParitySource',
    'SwitchedAdderStep',
    'CarryStateTelescope',
    'FactorSwapParity',
    'CarryRowAffineSplit',
    'GlobalAffineRefresh',
    'AffineMomentCancellation',
    'AffineSmallMoments',
    'BoundaryObservable',
    'BooleanDegreeCancellation',
    'AffineXorCompression',
    'RowSpaceIntersectionCertificate',
    'HyperplaneSignature',
    'HyperplaneSignatureCoverage',
    'CommonSupportExtraction',
    'AffineProfilePotential',
    'BalancedProfileTree',
    'CarryPrefixComparator',
    'ComparatorPrefix',
    'RandomBalancedCut',
    'ComparatorBorrow',
    'GuardedPermutationMasks',
    'SelectorPrefixIntervals',
    'FixedSelectorFiber',
    'InverseInvolutionParity',
    'SquareZeroInverse',
    'RetryCostComposition',
    'MaskedOrbitPeeling',
    'BoundedScaleRay',
    'HalfTurnMaskSplit',
    'PrefixBudgetRecurrence',
    'ResidualMenuLowerBound',
    'VisitedProfileCap',
    'ComplementaryLiftFusion',
    'ResidualNormalizationPotential',
    'PartialMaskFusion',
    'TripleOriginOverlap',
    'TripleOriginCharge',
    'LiftOrbitReadout',
    'UniformScaleHit',
    'NegationOrbitKernel',
    'OddMaskAlignment',
    'IntegerMixedDifference',
    'NegativeCollisionCover',
    'ReflectedSpanBound',
    'WeightedSymmetricReadout',
    'SuccessWeightedProfileCap',
    'CompressedKernelCertificate',
    'OrbitAlignmentSeparation',
    'WeightedFloorRecurrence',
    'SharedTensorCoordinates',
    'CyclicRootReadout',
    'OrbitBasisRootReadout',
    'MaskDenominatorContinuant',
    'KnownRowTransport',
    'QuadraticSpanPooling',
    'FixedWidthPrefix',
    'MaximalIdealBilinearCompletion',
    'ScaleSumTransfer',
    'PersistentTensorCells',
    'SharedProbePrefixCoupling',
    'KernelDimensionDescent',
    'HalfturnPolarCompletion',
    'ExpectedDimensionCredit',
    'SingleCarryLattice',
    'PrimitiveRayFirstOrder',
    'TwoSheetCarryComposition',
    'DegreeFourJetExponent',
    'InverseCarryPairs',
    'SingleCarryBoxGeometry',
    'UnimodularConeLattice',
    'RepeatedTripleCarry',
    'CanonicalTripleCarry',
    'BoundedFiberCost',
    'CyclicGateInverse',
    'MixedCarryBlocks',
    'OrbitPrefixContraction',
    'GuardedCarryMask',
    'LazyGramExpectation',
    'CachedPrefixLift',
    'QuarterPrefixCarry',
    'DiagonalPrefixQuotient',
    'BoundaryCarryPool',
    'AlignedPrefixKernel',
    'TranslatedBoundaryPool',
    'DyadicLogBitLift',
    'LowSlopePullback',
    'FiniteSupportAtomReduction',
    'OutsideKernelAmalgamation',
    'LabelledGramDescent',
    'PublicPointKernelProjection',
    'PairedOverlapPolarSpan',
    'GraphCutPromiseReadout',
    'ComponentFixedAlignment',
    'ComponentBucketReadout',
    'OneHotPrefixReadout',
    'IntervalFilterAmalgamation',
    'CentralCandidateCuts',
    'OneHotRefinementTransport',
    'MovementSupportedAlignment',
    'HubTriangleReadout',
    'SparseMomentAffineReadout',
    'SafeBatchEndpointCuts',
    'CappedMeanDrift',
    'DyadicClassVerifiedReadout',
    'HypothesisRefutationReadout',
    'ConditionalPotentialCost',
    'HarmonicMassPotential',
    'FixedOverlayQuotientCount',
    'SharedPacketLinearRepair',
    'BoundedScaleSpanWitness',
    'ConstantGeometryDescent',
    'FiniteBinaryDualHitting',
    'RobustFourPieceDescent',
    'InverseMatchingRepair',
    'RankDeficitProfileTail',
    'RetainedCarryRowAddition',
    'ThreeStateCarryRow',
    'OddMomentScaleCatalogue',
    'MomentScaleLifts',
    'AnchoredCarryIntervalOrder',
    'QuadraticLogMoment',
    'FiniteIntegerDifferenceKernel',
    'PairedSelectorRefinement',
    'PairedTriangleKernelReadout',
    'AnchoredCarryBitCut',
    'SemiprimeBinomialThreshold',
    'SemiprimeThinBinomialBand',
    'BinomialBlockCutoffDensity',
    'BinomialFactorialReadout',
    'BinomialCartierNumerator',
    'SemiprimeSingularStride',
    'CyclicTraceNormalization',
    'SparseJetEvaluation',
    'HalfExponentBinomialReadout',
    'PublicEvenRootCover',
    'ProgressionPrefixBlocks',
    'ProgressionCofactorChildren',
    'NormalizedProgressionSelector',
    'BinaryCovarianceTail',
    'SharedTailRecurrence',
    'UniformTensorRate',
    'TranslatedCrossingSampler',
    'BilinearCharacterSum',
    'CompletePeriodCharacterJoin',
    'CharacterBandKernel',
    'FourierImportance',
    'QuadraticTriangleCharacter',
    'FiniteMaskProductError',
    'FourierAliasRefinement',
    'ProductCollisionParameters',
    'ProductWindowCandidates',
    'EndpointTangentCollars',
    'CollarLineReadout',
    'CollarGramVolume',
    'FixedSlabGram',
    'GridPolynomialCover',
    'FiniteFeatureLeverage',
    'IndexedCollarSlack',
    'UniqueTensorImportance',
    'SquareZeroMarkedMoment',
    'UnitDifferenceInterpolation',
    'BoundedCarryRun',
    'BoundedResidueFiber',
    'BatchedSmoothPart',
    'SeparatedPrimeProducts',
    'SparseRelationKernel',
    'DyadicRootCapacity',
    'ClassSquareCancellation',
    'PrimitiveOrderIdeal',
    'SUnitRelationReadout',
    'PooledValuationKernel',
    'TopCountSecondMoment',
    'QuotientStarCompression',
    'CubicIntegerEndpoints',
    'MixedQuadraticNorm',
    'ConicRootSource',
    'MixedUnitSquareClasses',
    'CubicSquareConstruction',
    'BootstrapCostFloor',
    'CubicUnitSaturation',
    'PrimitiveMonomialFibers',
    'QuadraticUnitNeighbors',
    'TwoStarSelection',
    'OddPowerQuadraticNorm',
    'TorsionImagePooling',
    'TridiagonalGramAnchor',
    'QuadraticNormCompiler',
    'NormMarginCells',
    'ExponentComponentDigits',
    'PrincipalUnitFiltration',
    'ConductorUnitDescent',
    'SupportedExponentInterpolation',
    'SupportedCrossCoprimality',
    'ReciprocalQuadraticProduct',
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean', default='lean', help='Lean 4.35.0 executable')
    parser.add_argument('--packages', type=Path, default=ROOT / '.lake/packages',
                        help='existing Lake package directory with compiled dependencies')
    parser.add_argument('--check-observation', action='store_true',
                        help='also elaborate the optional observation executable, without running it')
    parser.add_argument('--check-quadratic-family-inputs', action='store_true',
                        help='also kernel-check the optional finite prime and product certificates')
    parser.add_argument('--dependency-overlay', type=Path, action='append', default=[],
                        help='additional compiled dependency root (repeatable; read only)')
    args = parser.parse_args()
    packages = args.packages.resolve()
    version = subprocess.check_output([args.lean, '--version'], text=True)
    if 'version 4.35.0,' not in version:
        raise SystemExit('Expected Lean 4.35.0; found ' + version.strip())
    manifest = json.loads((ROOT / 'lake-manifest.json').read_text())
    mathlib_entry = next(p for p in manifest['packages'] if p['name'] == 'mathlib')
    actual = subprocess.check_output(
        ['git', '-C', str(packages / 'mathlib'), 'rev-parse', 'HEAD'], text=True).strip()
    if actual != mathlib_entry['rev']:
        raise SystemExit('The supplied mathlib checkout does not match the pinned revision')
    dependencies = []
    for package in manifest['packages']:
        location = packages / package['name']
        commit = subprocess.check_output(
            ['git', '-C', str(location), 'rev-parse', 'HEAD'], text=True).strip()
        if commit != package['rev']:
            raise SystemExit('Dependency revision mismatch: ' + package['name'])
        library = location / '.lake/build/lib/lean'
        if library.is_dir():
            dependencies.append(library)
    target = ROOT / '.lake/build/lib/lean'
    (target / 'Wimmelbilder').mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    overlays = [path.resolve() for path in args.dependency_overlay]
    if any(not path.is_dir() for path in overlays):
        raise SystemExit('Each dependency overlay must be an existing directory')
    env['LEAN_PATH'] = os.pathsep.join(map(str, [target, ROOT / 'formalization',
                                               *overlays, *dependencies]))
    sources = [Path('Wimmelbilder') / (name + '.lean') for name in MODULES]
    sources.append(Path('Wimmelbilder.lean'))
    for source in sources:
        print('Checking ' + str(source), flush=True)
        subprocess.run([args.lean, '-o', str(target / source.with_suffix('.olean')),
                        str(ROOT / 'formalization' / source)],
                       cwd=ROOT, env=env, check=True)
    if args.check_observation:
        source = ROOT / 'formalization/observations/LargeStreamChecks.lean'
        subprocess.run([args.lean, '-o', str(target / 'LargeStreamChecks.olean'), str(source)],
                       cwd=ROOT, env=env, check=True)
    if args.check_quadratic_family_inputs:
        source = ROOT / 'formalization/observations/QuadraticFamilyInputs.lean'
        print('Checking observations/QuadraticFamilyInputs.lean', flush=True)
        subprocess.run([args.lean, '-o', str(target / 'QuadraticFamilyInputs.olean'), str(source)],
                       cwd=ROOT, env=env, check=True)
    print(f'All {len(MODULES)} proof modules and the umbrella module checked.')
    print('No numerical observation was executed; no fresh dependency build was performed.')


if __name__ == '__main__':
    main()
