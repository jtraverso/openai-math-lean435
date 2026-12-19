/-
Not an upstream file: a list of Mathlib imports added for the Paper IV release of
jtraverso/lovasz-theta, replacing the `import Mathlib` of the openai/math files.
-/
module

public import Mathlib.Tactic
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.Analysis.Matrix.Spectrum
public import Mathlib.LinearAlgebra.Matrix.SchurComplement
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.Convex.Extreme
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Analysis.Convex.Caratheodory
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Topology.Order.Compact
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Computability.TuringMachine.Computable
public import Mathlib.Data.Rat.Floor
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Nat.Bits
public import Mathlib.Data.Nat.Sqrt
public import Mathlib.Combinatorics.SimpleGraph.Matching

/-! Selected Mathlib imports for the pinned openai/math dependencies.
This replaces the upstream import of the complete Mathlib umbrella without
changing mathematical definitions, theorem statements or proofs. -/
