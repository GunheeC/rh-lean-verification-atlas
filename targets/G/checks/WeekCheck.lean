-- machine_m1.py inserts the week's solution import and inspection commands.
-- A non-module driver has private-level imports, including theorem proof values.
import Lean
-- WEEK_IMPORT

open Lean Elab Command Meta

namespace Atlas.Weekly

private def moduleOf (env : Environment) (n : Name) : CoreM String := do
  let some idx := env.getModuleIdxFor? n
    | throwError "No imported defining module for {n}"
  return env.header.moduleNames[idx.toNat]!.toString

private def constants (env : Environment) (expr : Expr) : CoreM Json := do
  -- At the pinned Lean version getUsedConstants also visits the structure name in .proj.
  let rows ← expr.getUsedConstants.mapM fun n => do
    return Json.mkObj [("name", toJson n.toString), ("module", toJson (← moduleOf env n))]
  return Json.arr rows

elab "#week_decl " n:ident : command => liftTermElabM do
  let name ← resolveGlobalConstNoOverload n
  let env ← getEnv
  let ci ← getConstInfo name
  -- The human-readable #check uses the usual notation. Hash the fully explicit type
  -- separately, with implicit arguments, proof arguments and universes visible.
  let ty ← withOptions (fun opts => opts.setBool `pp.all true |>.setBool `pp.privateNames true
    |>.setBool `pp.deepTerms true |>.set `pp.maxSteps (1000000 : Nat)) (Meta.ppExpr ci.type)
  let displayTy ← withOptions (fun opts => opts.setBool `pp.deepTerms true
    |>.setBool `pp.proofs true |>.set `pp.maxSteps (1000000 : Nat)) (Meta.ppExpr ci.type)
  if (toString ty).contains "⋯" || (toString displayTy).contains "⋯" then
    throwError "Type rendering was truncated for {name}"
  let value := ci.value? (allowOpaque := true)
  -- The module system can expose a theorem as an axiom when its proof is hidden.
  if ci.isAxiom && !([`propext, `Classical.choice, `Quot.sound].contains name) then
    throwError "Unexpected axiom or hidden body for {name}"
  let deps ← match value with
    | some term => constants env term
    | none => pure (Json.arr #[])
  let kind := match ci with
    | .thmInfo _ => "theorem"
    | .defnInfo _ => "definition"
    | .opaqueInfo _ => "opaque"
    | .axiomInfo _ => "axiom"
    | .inductInfo _ => "inductive"
    | .ctorInfo _ => "constructor"
    | .recInfo _ => "recursor"
    | .quotInfo _ => "quotient"
  let row := Json.mkObj [
    ("name", toJson name.toString), ("module", toJson (← moduleOf env name)),
    ("type", toJson (toString ty)), ("display_type", toJson (toString displayTy)),
    ("kind", toJson kind),
    ("axioms", toJson ((← collectAxioms name).map Name.toString)),
    ("type_constants", ← constants env ci.type),
    ("value_constants", deps),
    ("has_value", toJson value.isSome)]
  IO.println ("WEEK_DECL " ++ row.compress)

end Atlas.Weekly

set_option pp.deepTerms true
-- WEEK_DECLARATIONS
