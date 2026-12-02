import Lean
import Statements

/-! Historical O edition, v4.33.1. Read the elaborated types of the five declarations
from the archived Main.olean. These types resolve in the Statements environment,
so there is no need to import the modules containing their proof terms.
RH_O_MAIN_OLEAN and RH_O_EXPOSURE_JSONL select the pinned object and output file.
Provenance: ai. -/

open Lean

namespace HistoricalDefinitionExposure

def kind : ConstantInfo → String
  | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem"
  | .axiomInfo _ => "axiom"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient"

def row (ci : ConstantInfo) (mod : Name) (deps body : Array Name) : Json :=
  Json.mkObj [("name", toJson ci.name.toString), ("module", toJson mod.toString),
    ("kind", toJson (kind ci)), ("type", toJson (deps.map Name.toString)),
    ("value", toJson (body.map Name.toString))]

def run (mainPath outPath : System.FilePath) : CoreM Unit := do
  let (data, _) ← readModuleData mainPath
  let roots := ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
  let output ← IO.FS.Handle.mk outPath .write
  let env ← getEnv
  let mut todo := #[]
  for root in roots do
    let some ci := data.constants.find? (fun ci => ci.name.toString == root)
      | throwError "Main object lacks {root}"
    unless kind ci == "theorem" do throwError "{root} has the wrong kind"
    let deps := ci.type.getUsedConstants
    output.putStrLn (row ci `Main deps #[]).compress
    todo := todo ++ deps
  let mut seen : NameSet := {}
  while !todo.isEmpty do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throwError "O dependency missing from Statements: {n}"
    let some idx := env.getModuleIdxFor? n | throwError "O dependency lacks a module: {n}"
    let mod := env.header.moduleNames[idx.toNat]!
    let stop := mod.getRoot == `Mathlib
    let deps := if stop then #[] else ci.type.getUsedConstants
    let body := if stop then #[] else match ci with
      | .defnInfo defn => defn.value.getUsedConstants
      | _ => #[]
    output.putStrLn (row ci mod deps body).compress
    todo := todo ++ deps ++ body
  output.flush

set_option maxHeartbeats 0 in
#eval show CoreM Unit from do
  let some mainPath ← IO.getEnv "RH_O_MAIN_OLEAN" | throwError "set RH_O_MAIN_OLEAN"
  let some outPath ← IO.getEnv "RH_O_EXPOSURE_JSONL" | throwError "set RH_O_EXPOSURE_JSONL"
  run mainPath outPath

end HistoricalDefinitionExposure
