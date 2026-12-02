-- provenance: ai
-- Run as a non-module with the already-built G environment (private theorem values).
import Main
import Lean

open Lean

namespace Atlas.ProofDAG

def roots := #[`riemannHypothesis, `riemannZeta_eq_zero_re, `LFunction_ne_zero_of_half_lt_re,
  `LFunction_eq_zero_re, `LFunction_eq_zero_re_of_isPrimitive]

def project (m : Name) : Bool :=
  m == `Main || m == `Statements || m.getRoot == `New || m.getRoot == `Lib

def kind : ConstantInfo → String
  | .defnInfo _ => "definition" | .thmInfo _ => "theorem" | .axiomInfo _ => "axiom"
  | .inductInfo _ => "inductive" | .ctorInfo _ => "constructor" | .recInfo _ => "recursor"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quotient"

def moduleOf (env : Environment) (n : Name) : CoreM Name := do
  let some i := env.getModuleIdxFor? n | throwError "No defining module for {n}"
  return env.header.moduleNames[i.toNat]!

-- Constructor types, mutual inductive families and recursor computation rules are
-- part of the environment even where a ConstantInfo has no ordinary value.
def structural (ci : ConstantInfo) : Array Name := Id.run do
  match ci with
  | .inductInfo v => return (v.all.filter (· != ci.name) ++ v.ctors).toArray
  | .ctorInfo v => return #[v.induct]
  | .recInfo v =>
    let mut ns := v.all.toArray
    for rule in v.rules do
      ns := (ns.push rule.ctor) ++ rule.rhs.getUsedConstants
    return ns
  | _ => return #[]

def ranges (env : Environment) (n : Name) : CoreM (Nat × Nat × String) := do
  if let some r ← findDeclarationRangesCore? n then
    return (r.selectionRange.pos.line, r.range.endPos.line, "declaration")
  let mut p := n.getPrefix
  while !p.isAnonymous do
    if env.getModuleIdxFor? p == env.getModuleIdxFor? n then
      if let some r ← findDeclarationRangesCore? p then
        return (r.selectionRange.pos.line, r.range.endPos.line, "parent")
    p := p.getPrefix
  if let some r ← findDeclarationRanges? n then
    return (r.selectionRange.pos.line, r.range.endPos.line, "builtin-or-parent")
  return (0, 0, "unavailable")

def names (xs : Array Name) := toJson (xs.map Name.toString)

def emit (env : Environment) (h : IO.FS.Handle) (ci : ConstantInfo) (mod : Name)
    (ts vs ss : Array Name) : CoreM Unit := do
  let n := ci.name
  let (a,b,source) ← ranges env n
  h.putStrLn (Json.mkObj [("name", toJson n.toString), ("module", toJson mod.toString),
    ("user_name", toJson (privateToUserName n).toString), ("internal", toJson n.isInternal),
    ("kind",toJson (kind ci)), ("line_start",toJson a), ("line_end",toJson b),
    ("range_origin",toJson source), ("type",names ts), ("value",names vs),
    ("structural",names ss)]).compress

def extract (dir : System.FilePath) : CoreM Unit := do
  let env ← getEnv
  let kernel := env.checked.get
  let modules := env.header.moduleNames.filter project
  IO.FS.writeFile (dir / "project_modules.json") (toJson (modules.map Name.toString)).compress
  let projectFile ← IO.FS.Handle.mk (dir / "project_dependencies.jsonl") .write
  let mut extraSeeds : Std.HashSet Name := {}
  let mut projectN := 0
  for (n, ci) in kernel.constants do
    let some idx := env.getModuleIdxFor? n | continue
    let m := env.header.moduleNames[idx.toNat]!
    unless project m do continue
    let ts := ci.type.getUsedConstants
    let vs := ((ci.value? (allowOpaque := true)).map Expr.getUsedConstants).getD #[]
    let ss := structural ci
    emit env projectFile ci m ts vs ss
    for d in ts do extraSeeds := extraSeeds.insert d
    if ci.isDefinition then
      for d in vs do extraSeeds := extraSeeds.insert d
    projectN := projectN + 1
  projectFile.flush
  IO.eprintln s!"Project inventory {projectN} constants in {modules.size} modules."
  let eh ← IO.FS.Handle.mk (dir / "exposure_extra.jsonl") .write
  let mut extraStack := extraSeeds.toArray
  let mut extraSeen : Std.HashSet Name := {}
  while !extraStack.isEmpty do
    let n := extraStack.back!
    extraStack := extraStack.pop
    if extraSeen.contains n then continue
    extraSeen := extraSeen.insert n
    let some ci := kernel.find? n | throwError "Missing type-exposure declaration: {n}"
    let m ← moduleOf env n
    if project m then continue
    let ts := if m.getRoot == `Mathlib then #[] else ci.type.getUsedConstants
    let vs := if m.getRoot != `Mathlib && ci.isDefinition then
        ((ci.value? (allowOpaque := false)).map Expr.getUsedConstants).getD #[] else #[]
    emit env eh ci m ts vs #[]
    extraStack := extraStack ++ ts ++ vs
  eh.flush
  IO.eprintln s!"Type/definition boundary inventory exported."
  let h ← IO.FS.Handle.mk (dir / "closure.jsonl") .write
  let mut seen : Std.HashSet Name := {}
  let mut stack := roots
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := kernel.find? n | throwError "Missing constant reachable from the five roots: {n}"
    let m ← moduleOf env n
    let ts := ci.type.getUsedConstants
    let vs := ((ci.value? (allowOpaque := true)).map Expr.getUsedConstants).getD #[]
    let ss := structural ci
    emit env h ci m ts vs ss
    for d in ts ++ vs ++ ss do
      unless seen.contains d do stack := stack.push d
    if seen.size % 50000 == 0 then IO.eprintln s!"Kernel graph: visited {seen.size}."
  h.flush
  IO.FS.writeFile (dir / "probe_counts.json") (Json.mkObj [
    ("project", toJson projectN), ("used", toJson seen.size), ("roots", names roots)]).compress
  IO.eprintln s!"Kernel graph complete: {seen.size} reachable constants."

set_option maxHeartbeats 0 in
#eval show CoreM Unit from do
  let some out ← IO.getEnv "ATLAS_DAG_OUT" | throwError "Set ATLAS_DAG_OUT to an existing scratch directory."
  extract out

end Atlas.ProofDAG
