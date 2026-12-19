# openai/math: modules used by Paper IV, ported to Lean v4.35.0-rc3

**This repository is a port of other people's work.** The mathematics, the definitions, the
statements and the proofs are those of [openai/math](https://github.com/openai/math) (OpenAI),
at commit `d8a83e95f2784780115951f4e26343f0de305676`, directory `lean/OAI`,
released under the Apache License 2.0. The maintainer of this repository claims no authorship of
them. The port exists only so that a Lean package on another toolchain can require these modules.

| | Upstream | This port |
|---|---|---|
| Lean | v4.34.1 | v4.35.0-rc3 |
| Mathlib | as pinned upstream | `c55e6e786f49471c72fbddbec5415808896aec1e` |
| Modules | the whole library | 94 modules (and one list of imports), the closure needed by the consumer |

Upstream is not a Palomar entry (`data.palomar-registry.org` had no record for `openai/math` on
2026-12-16). The consumer is the package of *Block allocation for sparse semidefinite images*
(Paper IV of the PSD series), which uses the verified stack machines of
`OAI.Combinatorics.KMedianRecovery` (time bounds in Mathlib's `Turing.TM2ComputableInPolyTime`),
the perfect-matching polytope of `OAI.Combinatorics.PerfectMatching` and the minimum odd cuts of
`OAI.Computability.MatchingCount`.

## Changes (Apache License 2.0, section 4(b))

Every upstream file here is modified, and says so in its first comment. The changes are:

1. header: a provenance comment, the `module` keyword, `public import`, and
   `@[expose] public section` (Lean module system);
2. imports: `import Mathlib` is replaced by `OAI.MatchingDependencies`, a list of Mathlib modules
   written for the Paper IV release, and the further import changes of the table;
3. the text after the imports is unchanged, except for the proof changes marked in the table
   (forced by the module system; no statement or definition changes).

The comparison with upstream was made by Git blob hash after undoing the import changes (87
files) or by `diff` (7 files). `scripts/port.py` makes the port; `scripts/PORT-RECORD.json` holds
the hash of every text.

| Module | Change |
|---|---|
| `OAI.Combinatorics.KMedianRecovery.Branching.CopyComputes` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.CutMatrix` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.DivNatWords` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.Encode` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.Encode2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.Encode3` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.OptionEncode` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.PushWord` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.RationalInflatedShape` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.Reencode` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.RowEncode` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Encoding.Words` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Geometry.Nearest` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Geometry.NearestDistance` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Machines.LoopInput` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Machines.LoopInput2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Machines.Program` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Machines.Program2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Machines.SubProgram` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Model` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.BorrowBit` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.CenterUpdate` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.CommonDen` | header; `import Mathlib` replaced; adds `Mathlib.Data.Int.NatAbs` |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Computes` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Copies` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.DigitBit` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.EnumeratedRow` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.EvalTrans` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.ExecutionState` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Form` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.FormTrans` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.FrameStacks` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Freeze` | header; `import Mathlib` replaced; **proof change**: determinant_eq, case n = 0: `rfl` replaced by `simp [determinant]` (the body of Mathlib's BirdDet.Spec.birdDet is not exposed to other modules) |
| `OAI.Combinatorics.KMedianRecovery.Recovery.GetRow` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.GetRow2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Grid` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.GridFloor` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Height` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.InflationPos` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.InitialState` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Iterate` | header; `import Mathlib` replaced; **proof change**: determinant_eq, case n = 0: `rfl` replaced by `simp [determinant]` (the body of Mathlib's BirdDet.Spec.birdDet is not exposed to other modules) |
| `OAI.Combinatorics.KMedianRecovery.Recovery.IterationBlocks` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.KindRows` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.LeftNum` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.LengthPolynomial` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Mul` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.MulComputes` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Next` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Normalize` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.NumAbs` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Op` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack` | header; `import Mathlib` replaced; adds `Mathlib.Data.List.TakeWhile` |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack3` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack5` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack6` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack7` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Pack8` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.ProcessOutputs` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.QuadSmulVec` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.RealVector` | header; `import Mathlib` replaced; adds `Mathlib.LinearAlgebra.Matrix.AbsoluteValue` |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Row` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.SqNorm` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Stack` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Stack2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.StackLength` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.State` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Step` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Step2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.StepThen` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Store` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Store2` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.Value` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Recovery.VectorHeight` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Sampling.ExtractPrefix` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Strictness.LinearPayment` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.KMedianRecovery.Strictness.NormalizedDual` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.PerfectMatching.Basic` | header |
| `OAI.Combinatorics.PerfectMatching.CompletePairs` | header; imports `OddCuts` and `Model` instead of `DyadicEntropy` |
| `OAI.Combinatorics.PerfectMatching.Contraction` | header |
| `OAI.Combinatorics.PerfectMatching.Coupling` | header |
| `OAI.Combinatorics.PerfectMatching.FeasibilityRepair` | header; adds `Polytope` |
| `OAI.Combinatorics.PerfectMatching.Model` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.PerfectMatching.OddCuts` | header |
| `OAI.Combinatorics.PerfectMatching.Polyhedron` | header; `import Mathlib` replaced |
| `OAI.Combinatorics.PerfectMatching.Polytope` | header; adds `Mathlib.Combinatorics.SimpleGraph.Tutte` and `Mathlib.Analysis.Convex.KreinMilman` |
| `OAI.Combinatorics.PerfectMatching.Simplex` | header; `import Mathlib` replaced |
| `OAI.Computability.MatchingCount.CutAlgebra` | header |
| `OAI.Computability.MatchingCount.OddCutParity` | header |
| `OAI.Computability.MatchingCount.OddCutUncross` | header |
| `OAI.Computability.MatchingCount.ResidualSearch` | header |
| `OAI.Computability.MatchingCount.TerminalMincut` | header |
| `OAI.Computability.MatchingCount.UnitFlow` | header; imports `OAI.MatchingDependencies` instead of `ListNumeric` and `PerfectMatching.Main` |
| `OAI.Computability.MatchingCount.UnitMincut` | header |
| `OAI.MatchingDependencies` | **not an upstream file**: list of Mathlib imports |

## License

Apache License 2.0; `LICENSE` is the upstream file. The upstream files have no copyright headers
and upstream has no NOTICE file for them.
