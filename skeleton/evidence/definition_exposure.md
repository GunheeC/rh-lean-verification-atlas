# Definitions exposed by anchored statements

**provenance: ai** · The first edge comes from the kernel type of the anchored declaration. The declaration's own body contributes only if another dependency actually refers to it. The traversal stops on entry into a Mathlib module. Outside Mathlib it follows each declaration’s type and unfolds kernel definitions, including instances and projections. Theorem proofs and opaque values stay closed. Inductive families, constructors and recursors remain identifiable in the graph. This is syntactic dependency evidence, and includes arguments that computation could erase.

**provenance: ai** · The [JSON graph](definition_exposure.json) has separate zero-based indexes for each edition. Look up the node ID, follow the anchor IDs in its edition, then look up each `definition_ids` entry in that edition's `constants`. The lists include definitions from Lean's standard library when they occur above the Mathlib boundary. The `opaque_boundary_ids` list records encountered opaque declarations. The [Lib matching register](../../progress/lib_matching.csv) supplies row IDs for exact declaration or definition-name mentions. A register pointer records a name match. The register's own source-check status still applies.

**provenance: ai** · G reads the kernel dependency extraction for 72fead102f663d5c7a407964a13dc0cf9d977207. Historical O reads the types in its manifest-verified Main object and resolves their names in that edition’s Statements environment. Compact has a source pin and no independently built local compact environment. Its entries retain the source locations with unmeasured status.

| Edition | Skeleton nodes with anchors | Anchor uses | Distinct anchored statements | Distinct exposed definitions |
|---|---:|---:|---:|---:|
| G | 172 | 454 | 396 | 1810 |
| O | 2 | 10 | 5 | 34 |
| G-compact | 157 | 299 | 186 | unmeasured |

**provenance: ai** · For each node, the count is the union over its anchored statements. A dash marks an edition without an anchor at this node. An unmeasured entry has an anchor and needs that edition's own environment.

| Skeleton node | G definitions | O definitions | G-compact | G anchor IDs | O anchor IDs |
|---|---:|---:|---|---|---|
| RH.0 | 34 | 34 | unmeasured | 23–27 | 0–4 |
| RH.1.1.1.1 | 93 | — | unmeasured | 12 | — |
| RH.1.1.1 | 97 | — | unmeasured | 13 | — |
| RH.1.1.2.1 | 21 | — | unmeasured | 4–5 | — |
| RH.1.1.2 | 29 | — | unmeasured | 6 | — |
| RH.1.1.3.1 | 15 | — | unmeasured | 1 | — |
| RH.1.1.3 | 107 | — | unmeasured | 1, 3, 353 | — |
| RH.1.1 | 107 | — | unmeasured | 353 | — |
| RH.1.2.1.1 | 26 | — | unmeasured | 2 | — |
| RH.1.2.1 | 98 | — | unmeasured | 355, 364 | — |
| RH.1.2.2 | 105 | — | unmeasured | 363, 365 | — |
| RH.1.2.3 | 44 | — | unmeasured | 367–368 | — |
| RH.1.2.4 | 95 | — | unmeasured | 360, 366 | — |
| RH.1.2 | 109 | — | unmeasured | 354, 356–359, 361–362, 369 | — |
| RH.1.3.1.1 | 21 | — | — | 370 | — |
| RH.1.3.1 | 56 | — | — | 371–373 | — |
| RH.1.3.2 | 45 | — | — | 9–10 | — |
| RH.1.3.3 | 41 | — | — | 7–8 | — |
| RH.1.3 | 105 | — | — | 374–376 | — |
| RH.1.4.1 | 137 | — | unmeasured | 291–292, 307, 314 | — |
| RH.1.4.2.1 | 32 | — | unmeasured | 11 | — |
| RH.1.4.2.2.1 | 56 | — | unmeasured | 73–74 | — |
| RH.1.4.2.2.2 | 155 | — | unmeasured | 75–77 | — |
| RH.1.4.2.2.3 | 128 | — | unmeasured | 78 | — |
| RH.1.4.2.2.4 | 128 | — | unmeasured | 79 | — |
| RH.1.4.2.2.5 | 48 | — | — | 87 | — |
| RH.1.4.2.2 | 129 | — | — | 93 | — |
| RH.1.4.2.3.1 | 18 | — | unmeasured | 100, 102–103 | — |
| RH.1.4.2.3 | 28 | — | — | 101 | — |
| RH.1.4.2.4.1 | 39 | — | unmeasured | 85–86, 96 | — |
| RH.1.4.2.4.2 | 42 | — | — | 89–92 | — |
| RH.1.4.2.4.3 | 42 | — | unmeasured | 88, 104–108 | — |
| RH.1.4.2.4.4 | 81 | — | — | 98–99 | — |
| RH.1.4.2.4 | 84 | — | — | 109 | — |
| RH.1.4.2.5.1 | 20 | — | unmeasured | 80 | — |
| RH.1.4.2.5.2.1 | 92 | — | unmeasured | 18–21, 35 | — |
| RH.1.4.2.5.2 | 83 | — | unmeasured | 81–83 | — |
| RH.1.4.2.5.3 | 95 | — | — | 0, 33, 84 | — |
| RH.1.4.2.5.4 | 98 | — | — | 72, 94 | — |
| RH.1.4.2.5.5 | 63 | — | — | 95 | — |
| RH.1.4.2.5 | 85 | — | — | 111 | — |
| RH.1.4.2.6 | 86 | — | — | 97, 110 | — |
| RH.1.4.2 | 57 | — | unmeasured | 112, 293 | — |
| RH.1.4.3 | 59 | — | — | 294 | — |
| RH.1.4.4 | 59 | — | unmeasured | 295 | — |
| RH.1.4.5 | 56 | — | — | 296–297 | — |
| RH.1.4 | 84 | — | unmeasured | 298–299 | — |
| RH.1.5.1 | 25 | — | unmeasured | 300 | — |
| RH.1.5.2.1 | 12 | — | unmeasured | 17 | — |
| RH.1.5.2 | 45 | — | unmeasured | 14–17, 43 | — |
| RH.1.5.3.1 | 32 | — | unmeasured | 44 | — |
| RH.1.5.3 | 32 | — | unmeasured | 44 | — |
| RH.1.5 | 34 | 34 | unmeasured | 23–27 | 0–4 |
| RH.1 | 116 | — | unmeasured | 299–300, 353, 369, 375 | — |
| RH.2.1 | 130 | — | unmeasured | 291 | — |
| RH.2.10 | 475 | — | unmeasured | 222 | — |
| RH.2.11 | 889 | — | unmeasured | 37, 223–226 | — |
| RH.2.12 | 683 | — | unmeasured | 323–327, 388 | — |
| RH.2.13 | 706 | — | unmeasured | 328–334 | — |
| RH.2.14 | 1099 | — | unmeasured | 335–342, 391 | — |
| RH.2.15 | 1117 | — | unmeasured | 343, 392–393, 395 | — |
| RH.2.16 | 1131 | — | unmeasured | 344–345, 394 | — |
| RH.2.17 | 1133 | — | unmeasured | 346–347 | — |
| RH.2.18 | 1065 | — | unmeasured | 348–352, 385–386 | — |
| RH.2.2 | 130 | — | unmeasured | 291 | — |
| RH.2.3 | 55 | — | unmeasured | 301–302 | — |
| RH.2.4 | 0 | — | unmeasured | 303–305 | — |
| RH.2.5 | 128 | — | unmeasured | 306–310 | — |
| RH.2.6 | 134 | — | unmeasured | 311–314 | — |
| RH.2.7 | 129 | — | — | 315–317 | — |
| RH.2.8 | 172 | — | unmeasured | 318–322 | — |
| RH.2.9 | 276 | — | unmeasured | 220–221, 390 | — |
| RH.2.A.1 | 854 | — | unmeasured | 391 | — |
| RH.2.A.10 | 1131 | — | — | 345 | — |
| RH.2.A.11 | 1133 | — | unmeasured | 347 | — |
| RH.2.A.2 | 192 | — | unmeasured | 32 | — |
| RH.2.A.3 | 431 | — | — | 36 | — |
| RH.2.A.4 | 112 | — | — | 389 | — |
| RH.2.A.5 | 683 | — | unmeasured | 326 | — |
| RH.2.A.6 | 683 | — | unmeasured | 327 | — |
| RH.2.A.7 | 702 | — | unmeasured | 333 | — |
| RH.2.A.8 | 1099 | — | — | 342 | — |
| RH.2.A.9 | 1113 | — | unmeasured | 343 | — |
| RH.2.A | 1144 | — | unmeasured | 343, 347 | — |
| RH.2.B.1 | 471 | — | unmeasured | 379 | — |
| RH.2.B.10 | 709 | — | unmeasured | 386 | — |
| RH.2.B.11 | 1064 | — | unmeasured | 351 | — |
| RH.2.B.2 | 544 | — | unmeasured | 381 | — |
| RH.2.B.3 | 286 | — | unmeasured | 377 | — |
| RH.2.B.4 | 312 | — | — | 387 | — |
| RH.2.B.5 | 375 | — | — | 378 | — |
| RH.2.B.6 | 364 | — | — | 380 | — |
| RH.2.B.7 | 531 | — | — | 382 | — |
| RH.2.B.8 | 719 | — | — | 383 | — |
| RH.2.B.9 | 689 | — | — | 384 | — |
| RH.2.B | 1064 | — | unmeasured | 352 | — |
| RH.2.C.1 | 496 | — | unmeasured | 39 | — |
| RH.2.C.10 | 366 | — | unmeasured | 31 | — |
| RH.2.C.11 | 438 | — | unmeasured | 22 | — |
| RH.2.C.2 | 896 | — | unmeasured | 41 | — |
| RH.2.C.3 | 853 | — | unmeasured | 40 | — |
| RH.2.C.4 | 755 | — | unmeasured | 37 | — |
| RH.2.C.5 | 441 | — | unmeasured | 38 | — |
| RH.2.C.6 | 855 | — | unmeasured | 45 | — |
| RH.2.C.7 | 0 | — | unmeasured | 29 | — |
| RH.2.C.8 | 622 | — | unmeasured | 28 | — |
| RH.2.C.9 | 717 | — | unmeasured | 30 | — |
| RH.2.C | 899 | — | unmeasured | 42 | — |
| RH.2.D.1.1 | 32 | — | unmeasured | 114–118 | — |
| RH.2.D.1.2 | 75 | — | unmeasured | 119–122 | — |
| RH.2.D.1.3 | 91 | — | unmeasured | 123–128 | — |
| RH.2.D.1.4 | 145 | — | unmeasured | 129–130 | — |
| RH.2.D.1.5 | 95 | — | unmeasured | 131–137 | — |
| RH.2.D.1.6 | 94 | — | unmeasured | 138–141 | — |
| RH.2.D.1.7 | 104 | — | unmeasured | 142–152 | — |
| RH.2.D.1.8 | 98 | — | unmeasured | 153–155 | — |
| RH.2.D.1 | 93 | — | unmeasured | 113, 126, 155 | — |
| RH.2.D.2.1 | 0 | — | unmeasured | 46, 49 | — |
| RH.2.D.2.2 | 81 | — | unmeasured | 47, 49 | — |
| RH.2.D.2.3 | 81 | — | unmeasured | 48–49, 60 | — |
| RH.2.D.2.4 | 83 | — | unmeasured | 50–59, 61–63 | — |
| RH.2.D.2.5 | 83 | — | unmeasured | 64–67 | — |
| RH.2.D.2.6 | 11 | — | unmeasured | 68–69 | — |
| RH.2.D.2.7 | 32 | — | unmeasured | 70–71 | — |
| RH.2.D.2.8 | 86 | — | unmeasured | 34, 48, 72 | — |
| RH.2.D.2 | 86 | — | unmeasured | 48–49, 72 | — |
| RH.2.D.3.1 | 99 | — | unmeasured | 156–159 | — |
| RH.2.D.3.2 | 141 | — | unmeasured | 160–161 | — |
| RH.2.D.3.3 | 139 | — | unmeasured | 162–166 | — |
| RH.2.D.3.4 | 0 | — | unmeasured | 167–169 | — |
| RH.2.D.3.5 | 215 | — | unmeasured | 170–173 | — |
| RH.2.D.3.6 | 4 | — | unmeasured | 174–176, 178 | — |
| RH.2.D.3 | 186 | — | unmeasured | 161, 165, 177 | — |
| RH.2.D.4.1 | 38 | — | unmeasured | 205–208 | — |
| RH.2.D.4.2 | 101 | — | unmeasured | 209–213 | — |
| RH.2.D.4.3 | 85 | — | unmeasured | 214 | — |
| RH.2.D.4.4 | 35 | — | unmeasured | 215 | — |
| RH.2.D.4.5 | 137 | — | unmeasured | 216–219 | — |
| RH.2.D.4 | 140 | — | unmeasured | 207, 211, 214, 218 | — |
| RH.2.D.5.1 | 369 | — | unmeasured | 180–181, 183–185 | — |
| RH.2.D.5.2 | 20 | — | unmeasured | 186–187, 189–190 | — |
| RH.2.D.5.3 | 8 | — | unmeasured | 186–188 | — |
| RH.2.D.5.4 | 57 | — | unmeasured | 191–195 | — |
| RH.2.D.5.5 | 30 | — | unmeasured | 196–198 | — |
| RH.2.D.5.6 | 371 | — | unmeasured | 181–182, 199 | — |
| RH.2.D.5.7 | 6 | — | unmeasured | 191–192 | — |
| RH.2.D.5.8 | 42 | — | unmeasured | 200–204 | — |
| RH.2.D.5 | 372 | — | unmeasured | 179, 181, 194 | — |
| RH.2.D | 0 | — | unmeasured | 49, 113 | — |
| RH.2.T.1 | 17 | — | unmeasured | 244 | — |
| RH.2.T.10 | 73 | — | — | 289 | — |
| RH.2.T.11 | 878 | — | unmeasured | 225 | — |
| RH.2.T.12 | 31 | — | — | 227–233 | — |
| RH.2.T.13 | 58 | — | — | 234–235 | — |
| RH.2.T.14 | 31 | — | — | 237–239 | — |
| RH.2.T.15 | 39 | — | — | 240–241 | — |
| RH.2.T.16 | 94 | — | unmeasured | 242–243, 245–252 | — |
| RH.2.T.17 | 149 | — | unmeasured | 253–254 | — |
| RH.2.T.18 | 51 | — | unmeasured | 256–263, 266–270 | — |
| RH.2.T.19 | 20 | — | unmeasured | 264, 276–280 | — |
| RH.2.T.2 | 24 | — | — | 255 | — |
| RH.2.T.20 | 70 | — | unmeasured | 286–288 | — |
| RH.2.T.21 | 45 | — | unmeasured | 273 | — |
| RH.2.T.3 | 28 | — | — | 236 | — |
| RH.2.T.4 | 53 | — | — | 271 | — |
| RH.2.T.5 | 44 | — | — | 272 | — |
| RH.2.T.6 | 44 | — | unmeasured | 281 | — |
| RH.2.T.7 | 56 | — | unmeasured | 274–275, 282 | — |
| RH.2.T.8 | 11 | — | — | 283–284 | — |
| RH.2.T.9 | 16 | — | — | 285 | — |
| RH.2.T | 83 | — | unmeasured | 265, 290 | — |
| RH.2 | 130 | — | unmeasured | 291 | — |
| RH.3.1 | — | — | unmeasured | — | — |
| RH.3.10 | — | — | unmeasured | — | — |
| RH.3.11 | — | — | unmeasured | — | — |
| RH.3.12 | — | — | unmeasured | — | — |
| RH.3.13 | — | — | unmeasured | — | — |
| RH.3.14 | — | — | unmeasured | — | — |
| RH.3.15 | — | — | unmeasured | — | — |
| RH.3.16 | — | — | unmeasured | — | — |
| RH.3.17 | — | — | unmeasured | — | — |
| RH.3.18 | — | — | unmeasured | — | — |
| RH.3.19 | — | — | unmeasured | — | — |
| RH.3.2 | — | — | unmeasured | — | — |
| RH.3.20 | — | — | unmeasured | — | — |
| RH.3.21 | — | — | unmeasured | — | — |
| RH.3.22 | — | — | unmeasured | — | — |
| RH.3.23 | — | — | unmeasured | — | — |
| RH.3.24 | — | — | unmeasured | — | — |
| RH.3.25 | — | — | unmeasured | — | — |
| RH.3.3 | — | — | unmeasured | — | — |
| RH.3.4 | — | — | unmeasured | — | — |
| RH.3.5 | — | — | unmeasured | — | — |
| RH.3.6 | — | — | unmeasured | — | — |
| RH.3.7 | — | — | unmeasured | — | — |
| RH.3.8 | — | — | unmeasured | — | — |
| RH.3.9 | — | — | unmeasured | — | — |

## G anchor statements

**provenance: ai** · Anchor IDs in the node table index the rows below. A set ID opens the corresponding row in the G exposure sets. Constant IDs agree with the JSON.

| Anchor ID | Source declaration | Source file and line | Exposure set ID |
|---:|---|---|---:|
| 0 | `New.HasPrimitiveRoot5040.exists_mul_self_eq_neg_one` | `grh/src/Lib/Adelic/Adeles/Basic.lean:438` | 216 |
| 1 | `New.entireL_ne_zero` | `grh/src/Lib/Analytic/EntireLFunction.lean:131` | 251 |
| 2 | `New.LSeriesHasSum_mul_vonMangoldt` | `grh/src/Lib/Analytic/EntireLFunction.lean:143` | 249 |
| 3 | `New.analyticOrderNatAt_entireL_eq_zero_iff` | `grh/src/Lib/Analytic/EntireLFunction.lean:172` | 252 |
| 4 | `New.mem_integrableExpSet_of_summable_taylor` | `grh/src/Lib/Analytic/Landau.lean:47` | 268 |
| 5 | `New.exists_Ioi_subset_integrableExpSet_of_analyticAt` | `grh/src/Lib/Analytic/Landau.lean:160` | 276 |
| 6 | `New.IsPolar.landau` | `grh/src/Lib/Analytic/Landau.lean:217` | 186 |
| 7 | `New.norm_taylorCoeff_dslope_le_inv_pow` | `grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean:292` | 169 |
| 8 | `New.eventually_abs_le_inv_pow_of_transform` | `grh/src/Lib/Analytic/PrimeNumberTheorem/Tauberian.lean:319` | 166 |
| 9 | `New.norm_logDeriv_entireL_le` | `grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean:163` | 72 |
| 10 | `New.eventually_norm_logDeriv_entireL_le` | `grh/src/Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean:196` | 121 |
| 11 | `New.exists_prime_modEq_one_log_mem` | `grh/src/Lib/Analytic/Primes.lean:389` | 180 |
| 12 | `New.zero_density_quadTwist` | `grh/src/Lib/Analytic/QuadraticTwist.lean:732` | 57 |
| 13 | `New.exists_entireL_quadTwist_ne_zero` | `grh/src/Lib/Analytic/QuadraticTwist.lean:796` | 65 |
| 14 | `New.prod_euler_factor_ne_zero` | `grh/src/Lib/Analytic/ZeroSymmetry.lean:24` | 266 |
| 15 | `New.exists_isPrimitive_changeLevel_eq` | `grh/src/Lib/Analytic/ZeroSymmetry.lean:42` | 262 |
| 16 | `New.gammaFactor_changeLevel` | `grh/src/Lib/Analytic/ZeroSymmetry.lean:49` | 262 |
| 17 | `New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero` | `grh/src/Lib/Analytic/ZeroSymmetry.lean:61` | 274 |
| 18 | `New.QuadField.absNorm_span_eq_mul_star` | `grh/src/Lib/General/NumberTheory/ImaginaryQuadraticField.lean:194` | 126 |
| 19 | `New.FinPlace.exists_natCast_mem` | `grh/src/Lib/General/NumberTheory/ImaginaryQuadraticField.lean:286` | 286 |
| 20 | `New.QuadField.q_eq_iff_chiK_ne_neg_one` | `grh/src/Lib/General/NumberTheory/ImaginaryQuadraticField.lean:499` | 125 |
| 21 | `New.QuadField.prime_inert_or_eq_mul` | `grh/src/Lib/General/NumberTheory/ImaginaryQuadraticField.lean:574` | 124 |
| 22 | `New.Variety.Model.exists_galois_rep` | `grh/src/Lib/Shimura/Eigenspace.lean:689` | 34 |
| 23 | `riemannHypothesis` | `grh/src/Main.lean:5` | 0 |
| 24 | `riemannZeta_eq_zero_re` | `grh/src/Main.lean:8` | 175 |
| 25 | `LFunction_ne_zero_of_half_lt_re` | `grh/src/Main.lean:13` | 129 |
| 26 | `LFunction_eq_zero_re` | `grh/src/Main.lean:17` | 130 |
| 27 | `LFunction_eq_zero_re_of_isPrimitive` | `grh/src/Main.lean:21` | 178 |
| 28 | `New.Selmer.denominatorLe_clearingBound` | `grh/src/New/Congruences/FirstOrder/DenominatorBound.lean:1321` | 36 |
| 29 | `New.exists_isRegularFamily` | `grh/src/New/Congruences/FitTwistsExist.lean:517` | 0 |
| 30 | `New.Selmer.exists_isMainSummand_descentPair` | `grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean:480` | 1 |
| 31 | `New.Selmer.summand_defect_le_at_place` | `grh/src/New/Congruences/LocalLoss/CrystallineDefect.lean:647` | 37 |
| 32 | `New.Parameters.norm_jet_minorProd_le_of_hasNormalForm` | `grh/src/New/Derivatives/Divisibility/Count.lean:707` | 68 |
| 33 | `New.Parameters.isPrimitiveRoot_zetaInt` | `grh/src/New/Derivatives/Field/PrimeDecomposition.lean:89` | 159 |
| 34 | `New.Parameters.conductor_mem_differentIdeal` | `grh/src/New/Derivatives/Field/PrimeDecomposition.lean:278` | 163 |
| 35 | `New.Parameters.chiK_eq_one_of_modEq_one` | `grh/src/New/Derivatives/Field/PrimeDecomposition.lean:852` | 207 |
| 36 | `New.Data.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff` | `grh/src/New/Derivatives/Sharpness/BoundAttained.lean:381` | 41 |
| 37 | `New.Data.lowerChainAtLevel_injective` | `grh/src/New/Determinant/Chain/ChainNorms.lean:794` | 25 |
| 38 | `New.Exchange.one_square_identity_of_isEdgeFamily` | `grh/src/New/Determinant/Exchange/OneSquare.lean:965` | 40 |
| 39 | `New.Data.exists_span_isAuxiliaryForm_eq_top` | `grh/src/New/Determinant/Twist/LongForms.lean:59` | 50 |
| 40 | `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div` | `grh/src/New/Determinant/Twist/LongForms.lean:139` | 24 |
| 41 | `New.Data.exists_chainDeterminant_one_div_eq` | `grh/src/New/Determinant/Twist/LongForms.lean:162` | 21 |
| 42 | `New.Data.integral_forms_long` | `grh/src/New/Determinant/Twist/LongForms.lean:214` | 16 |
| 43 | `New.zeros_on_line` | `grh/src/New/Main.lean:28` | 127 |
| 44 | `New.zeta_zeros_on_line` | `grh/src/New/Main.lean:47` | 128 |
| 45 | `New.Data.heightLe_liftDeterminant_ratio` | `grh/src/New/OneLift/LiftVolumeHeight.lean:729` | 23 |
| 46 | `New.Parameters.constantBound` | `grh/src/New/Reduction/Data/AdmissibleData.lean:50` | 0 |
| 47 | `New.Parameters.IsSparse` | `grh/src/New/Reduction/Data/AdmissibleData.lean:58` | 162 |
| 48 | `New.Parameters.logLevelMin` | `grh/src/New/Reduction/Data/AdmissibleData.lean:67` | 162 |
| 49 | `New.Data` | `grh/src/New/Reduction/Data/AdmissibleData.lean:77` | 0 |
| 50 | `New.Data.x` | `grh/src/New/Reduction/Data/AdmissibleData.lean:172` | 0 |
| 51 | `New.Data.E` | `grh/src/New/Reduction/Data/AdmissibleData.lean:181` | 0 |
| 52 | `New.Data.cyclotomicConductor` | `grh/src/New/Reduction/Data/AdmissibleData.lean:194` | 0 |
| 53 | `New.Data.k` | `grh/src/New/Reduction/Data/AdmissibleData.lean:200` | 0 |
| 54 | `New.Data.halfGap` | `grh/src/New/Reduction/Data/AdmissibleData.lean:206` | 0 |
| 55 | `New.Data.reducedHalfGap` | `grh/src/New/Reduction/Data/AdmissibleData.lean:212` | 0 |
| 56 | `New.Data.a` | `grh/src/New/Reduction/Data/AdmissibleData.lean:215` | 0 |
| 57 | `New.Data.offWeight` | `grh/src/New/Reduction/Data/AdmissibleData.lean:218` | 0 |
| 58 | `New.Data.n` | `grh/src/New/Reduction/Data/AdmissibleData.lean:225` | 0 |
| 59 | `New.Data.posRank` | `grh/src/New/Reduction/Data/AdmissibleData.lean:230` | 0 |
| 60 | `New.Data.M` | `grh/src/New/Reduction/Data/AdmissibleData.lean:235` | 0 |
| 61 | `New.Data.aPlaces` | `grh/src/New/Reduction/Data/AdmissibleData.lean:238` | 158 |
| 62 | `New.Data.shiftedWeight` | `grh/src/New/Reduction/Data/AdmissibleData.lean:243` | 158 |
| 63 | `New.Data.liftWeight` | `grh/src/New/Reduction/Data/AdmissibleData.lean:246` | 158 |
| 64 | `New.Data.primeSum` | `grh/src/New/Reduction/Data/AdmissibleData.lean:251` | 158 |
| 65 | `New.Data.errorUnit` | `grh/src/New/Reduction/Data/AdmissibleData.lean:255` | 0 |
| 66 | `New.Data.jetSize` | `grh/src/New/Reduction/Data/AdmissibleData.lean:259` | 0 |
| 67 | `New.Data.directionAmount` | `grh/src/New/Reduction/Data/AdmissibleData.lean:264` | 0 |
| 68 | `New.one_le_rootDiscr` | `grh/src/New/Reduction/Data/AdmissibleData.lean:277` | 282 |
| 69 | `New.rootDiscr_mem_Icc` | `grh/src/New/Reduction/Data/AdmissibleData.lean:284` | 285 |
| 70 | `New.sum_log_div_card_mem_Icc` | `grh/src/New/Reduction/Data/AdmissibleData.lean:300` | 260 |
| 71 | `New.log_mul_div_two_pi_mem_Icc` | `grh/src/New/Reduction/Data/AdmissibleData.lean:313` | 171 |
| 72 | `New.Parameters.logLevelMin_mem_Icc` | `grh/src/New/Reduction/Data/AdmissibleData.lean:338` | 147 |
| 73 | `New.eq_of_add_mul_eq_of_sum_sq_eq` | `grh/src/New/Reduction/Data/Existence.lean:59` | 187 |
| 74 | `New.exists_three_term_free` | `grh/src/New/Reduction/Data/Existence.lean:80` | 168 |
| 75 | `New.Parameters.exists_orderOf_placeClass_eq` | `grh/src/New/Reduction/Data/Existence.lean:119` | 100 |
| 76 | `New.Parameters.placeClass_sq_eq` | `grh/src/New/Reduction/Data/Existence.lean:140` | 58 |
| 77 | `New.modEq_orderOf_of_div_pow_eq` | `grh/src/New/Reduction/Data/Existence.lean:154` | 173 |
| 78 | `New.Parameters.exists_large_isSparse` | `grh/src/New/Reduction/Data/Existence.lean:167` | 90 |
| 79 | `New.Parameters.exists_isSparse` | `grh/src/New/Reduction/Data/Existence.lean:244` | 90 |
| 80 | `New.exists_ne_isPrincipal_mul` | `grh/src/New/Reduction/Data/Existence.lean:274` | 217 |
| 81 | `New.Parameters.IsPrincipalLevelPrime` | `grh/src/New/Reduction/Data/Existence.lean:290` | 0 |
| 82 | `New.Parameters.IsPrincipalLevelPrime.mul_mem_Icc` | `grh/src/New/Reduction/Data/Existence.lean:300` | 267 |
| 83 | `New.Parameters.exists_prime_pair_norm` | `grh/src/New/Reduction/Data/Existence.lean:310` | 123 |
| 84 | `New.Parameters.exists_mul_star_eq_prime` | `grh/src/New/Reduction/Data/Existence.lean:356` | 142 |
| 85 | `New.exists_isLeast_pow` | `grh/src/New/Reduction/Data/Existence.lean:368` | 218 |
| 86 | `New.exists_isLeast_two_pow_three_pow` | `grh/src/New/Reduction/Data/Existence.lean:381` | 172 |
| 87 | `New.mul_rank_lt_two_pow` | `grh/src/New/Reduction/Data/Existence.lean:405` | 165 |
| 88 | `New.Parameters.q₂_sq_le` | `grh/src/New/Reduction/Data/Existence.lean:425` | 190 |
| 89 | `New.log_floor_exp_mem_Icc` | `grh/src/New/Reduction/Data/Existence.lean:435` | 275 |
| 90 | `New.exists_isLeast_dvd_and_exp_lt` | `grh/src/New/Reduction/Data/Existence.lean:443` | 185 |
| 91 | `New.pow_mul_exp_le_exp_pow_six` | `grh/src/New/Reduction/Data/Existence.lean:457` | 201 |
| 92 | `New.exists_isLeast_dvd_log_log_mem_Icc` | `grh/src/New/Reduction/Data/Existence.lean:467` | 179 |
| 93 | `New.Parameters.exists_isSparse_of_ranks` | `grh/src/New/Reduction/Data/Existence.lean:488` | 89 |
| 94 | `New.Parameters.exists_prime_log_mem_Icc_mul_star_eq` | `grh/src/New/Reduction/Data/Existence.lean:513` | 137 |
| 95 | `New.ite_mul_div_mem_Icc` | `grh/src/New/Reduction/Data/Existence.lean:533` | 115 |
| 96 | `New.exp_five_mul_log` | `grh/src/New/Reduction/Data/Existence.lean:539` | 203 |
| 97 | `New.rpow_div_six_pow_six` | `grh/src/New/Reduction/Data/Existence.lean:542` | 177 |
| 98 | `New.Parameters.IsAdmissibleData` | `grh/src/New/Reduction/Data/Existence.lean:552` | 162 |
| 99 | `New.Data.HasFields` | `grh/src/New/Reduction/Data/Existence.lean:593` | 162 |
| 100 | `New.Parameters.IsLargeScale` | `grh/src/New/Reduction/Data/Existence.lean:621` | 0 |
| 101 | `New.Parameters.exists_eventually_isLargeScale` | `grh/src/New/Reduction/Data/Existence.lean:647` | 176 |
| 102 | `New.Parameters.IsLargeScale.one_le` | `grh/src/New/Reduction/Data/Existence.lean:681` | 282 |
| 103 | `New.Parameters.IsLargeScale.hundred_le` | `grh/src/New/Reduction/Data/Existence.lean:685` | 223 |
| 104 | `New.Parameters.IsLargeScale.q₂_sq_le` | `grh/src/New/Reduction/Data/Existence.lean:689` | 196 |
| 105 | `New.Parameters.IsLargeScale.q₁_mul_d_le` | `grh/src/New/Reduction/Data/Existence.lean:694` | 195 |
| 106 | `New.Parameters.IsLargeScale.two_pow_le` | `grh/src/New/Reduction/Data/Existence.lean:699` | 198 |
| 107 | `New.Parameters.IsLargeScale.q₁_mul_d_le_exp` | `grh/src/New/Reduction/Data/Existence.lean:705` | 195 |
| 108 | `New.Parameters.IsLargeScale.exists_isLeast_dvd_log_log_mem_Icc` | `grh/src/New/Reduction/Data/Existence.lean:715` | 181 |
| 109 | `New.Parameters.IsAdmissibleData.exists_hasFields` | `grh/src/New/Reduction/Data/Existence.lean:734` | 151 |
| 110 | `New.eventually_exists_data_of_isAdmissibleData` | `grh/src/New/Reduction/Data/Existence.lean:800` | 146 |
| 111 | `New.Parameters.IsLargeScale.exists_isAdmissibleData` | `grh/src/New/Reduction/Data/Existence.lean:820` | 145 |
| 112 | `New.eventually_exists_data` | `grh/src/New/Reduction/Data/Existence.lean:898` | 136 |
| 113 | `New.Parameters` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:64` | 0 |
| 114 | `New.l₀` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:90` | 0 |
| 115 | `New.mul_lt_l₀` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:92` | 202 |
| 116 | `New.l₀_le_mul` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:97` | 199 |
| 117 | `New.towerDeg` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:103` | 0 |
| 118 | `New.Parameters.q₁` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:110` | 0 |
| 119 | `New.Parameters.dvd_d_add_one_div_four_of_dvd_q₁` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:119` | 92 |
| 120 | `New.Parameters.sixty_four_lt_d` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:136` | 283 |
| 121 | `New.Parameters.chiK_eq_one_of_dvd` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:144` | 182 |
| 122 | `New.Parameters.thirteen_le_of_chiK_ne_one` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:162` | 277 |
| 123 | `New.Parameters.K` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:171` | 0 |
| 124 | `New.Parameters.q₁_mul_d_dvd_q₂` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:181` | 183 |
| 125 | `New.Parameters.coprime_q₁_d` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:188` | 67 |
| 126 | `New.Parameters.E` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:195` | 0 |
| 127 | `New.Parameters.Φ` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:200` | 0 |
| 128 | `New.Parameters.bigOmega` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:204` | 0 |
| 129 | `New.Parameters.irreducible_cyclotomic` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:211` | 205 |
| 130 | `New.Parameters.toCycloField` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:236` | 113 |
| 131 | `New.Parameters.algHom_eq_of_mk_eq` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:253` | 161 |
| 132 | `New.Parameters.galOfPlace` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:278` | 144 |
| 133 | `New.Parameters.placeMulEquiv` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:282` | 144 |
| 134 | `New.Parameters.placeOfInt` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:287` | 162 |
| 135 | `New.Parameters.placeClass` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:292` | 134 |
| 136 | `New.Parameters.ζ` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:296` | 204 |
| 137 | `New.Parameters.phi_algebraMap` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:307` | 139 |
| 138 | `New.Parameters.expand_pow_cyclotomic` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:335` | 261 |
| 139 | `New.Parameters.expand_towerDeg_cyclotomic` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:345` | 210 |
| 140 | `New.Parameters.numInfPlaces_E` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:353` | 156 |
| 141 | `New.Parameters.card_placeClass_eq_one_eq_towerDeg` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:362` | 133 |
| 142 | `New.Parameters.isPrimitiveRoot_zeta` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:371` | 160 |
| 143 | `New.Parameters.phi_mul` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:377` | 140 |
| 144 | `New.Parameters.star_zeta` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:381` | 141 |
| 145 | `New.Parameters.galOfPlace_zeta` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:389` | 143 |
| 146 | `New.Parameters.two_pow_dvd_q₁` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:393` | 184 |
| 147 | `New.Parameters.placeOfInt_pow` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:398` | 120 |
| 148 | `New.Parameters.placeMulEquiv_placeOfInt` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:406` | 120 |
| 149 | `New.Parameters.placeClass_placeOfInt` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:418` | 101 |
| 150 | `New.Parameters.galOfPlace_placeOfInt_zeta` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:424` | 119 |
| 151 | `New.Parameters.d_pow_ne_neg_one` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:436` | 272 |
| 152 | `New.Parameters.placeClass_placeOfInt_eq_neg_one_iff` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:458` | 101 |
| 153 | `New.Parameters.exists_zeta_pow_eq` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:482` | 152 |
| 154 | `New.Parameters.norm_zeta_eq_one` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:507` | 160 |
| 155 | `New.Parameters.prod_phi_eq_norm` | `grh/src/New/Reduction/Data/FieldsAndPlaces.lean:514` | 139 |
| 156 | `New.Data.weight_mem_Icc` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:57` | 157 |
| 157 | `New.Data.shiftedWeight_mem_Icc` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:88` | 149 |
| 158 | `New.Data.log_shiftedWeight_le` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:97` | 149 |
| 159 | `New.Data.log_liftWeight_le` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:131` | 148 |
| 160 | `New.Data.targetParameter` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:160` | 158 |
| 161 | `New.Data.targetParameter_eq` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:170` | 114 |
| 162 | `New.Data.logLevelTarget` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:198` | 0 |
| 163 | `New.Data.logLevelTarget_mem_Icc` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:212` | 111 |
| 164 | `New.Data.N_modEq_one` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:222` | 208 |
| 165 | `New.Data.log_N_mem_Icc_logLevelTarget` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:228` | 110 |
| 166 | `New.Data.log_N_mem_Icc` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:234` | 215 |
| 167 | `New.Data.TameChar` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:260` | 0 |
| 168 | `New.Data.TameChar.normQ` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:277` | 0 |
| 169 | `New.Data.Twist` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:281` | 0 |
| 170 | `New.Data.untwistedLiftChar` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:308` | 138 |
| 171 | `New.Data.untwistedLiftChar_hasWeight` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:318` | 70 |
| 172 | `New.Data.liftChar` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:332` | 138 |
| 173 | `New.Data.liftTamePart` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:336` | 71 |
| 174 | `New.Data.LiftIndex` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:349` | 0 |
| 175 | `New.Data.TameChar.pow` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:361` | 0 |
| 176 | `New.Data.MFoldTwist` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:372` | 0 |
| 177 | `New.Data.chainChar` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:378` | 138 |
| 178 | `New.Data.MFoldTwist.powTwist` | `grh/src/New/Reduction/Data/LevelAndTwists.lean:387` | 289 |
| 179 | `New.Data.HasLogBound` | `grh/src/New/Reduction/Data/Magnitudes.lean:49` | 295 |
| 180 | `New.Data.le_constantBound` | `grh/src/New/Reduction/Data/Magnitudes.lean:56` | 47 |
| 181 | `New.Data.scale_inequalities` | `grh/src/New/Reduction/Data/Magnitudes.lean:77` | 46 |
| 182 | `New.Data.cast_offWeight` | `grh/src/New/Reduction/Data/Magnitudes.lean:96` | 116 |
| 183 | `New.Data.cast_weight` | `grh/src/New/Reduction/Data/Magnitudes.lean:112` | 81 |
| 184 | `New.Data.q₁_dvd_weight` | `grh/src/New/Reduction/Data/Magnitudes.lean:127` | 135 |
| 185 | `New.Data.levelPrime_modEq_one` | `grh/src/New/Reduction/Data/Magnitudes.lean:144` | 209 |
| 186 | `New.Data.hasLogUpper_iff` | `grh/src/New/Reduction/Data/Magnitudes.lean:175` | 280 |
| 187 | `New.Data.hasLogLower_iff` | `grh/src/New/Reduction/Data/Magnitudes.lean:179` | 278 |
| 188 | `New.Data.HasLogBound.pos` | `grh/src/New/Reduction/Data/Magnitudes.lean:183` | 284 |
| 189 | `New.Data.HasLogBound.of_mem_Icc` | `grh/src/New/Reduction/Data/Magnitudes.lean:193` | 224 |
| 190 | `New.Data.HasLogBound.of_lower_of_upper` | `grh/src/New/Reduction/Data/Magnitudes.lean:208` | 225 |
| 191 | `New.Data.hasLogUpper_of_abs_le` | `grh/src/New/Reduction/Data/Magnitudes.lean:341` | 280 |
| 192 | `New.Data.hasLogUpper_of_le_of_nonneg` | `grh/src/New/Reduction/Data/Magnitudes.lean:346` | 279 |
| 193 | `New.Data.hasLogLower_of_le` | `grh/src/New/Reduction/Data/Magnitudes.lean:381` | 278 |
| 194 | `New.Data.lt_of_hasLogBound` | `grh/src/New/Reduction/Data/Magnitudes.lean:398` | 3 |
| 195 | `New.Data.nat_lt_of_hasLogBound` | `grh/src/New/Reduction/Data/Magnitudes.lean:408` | 2 |
| 196 | `New.Data.ten_thousand_le_m` | `grh/src/New/Reduction/Data/Magnitudes.lean:436` | 281 |
| 197 | `New.Data.r_add_one` | `grh/src/New/Reduction/Data/Magnitudes.lean:440` | 221 |
| 198 | `New.Data.k_le_r` | `grh/src/New/Reduction/Data/Magnitudes.lean:445` | 220 |
| 199 | `New.Data.M_mem_Icc` | `grh/src/New/Reduction/Data/Magnitudes.lean:508` | 122 |
| 200 | `New.Data.hundred_mul_m_le_k` | `grh/src/New/Reduction/Data/Magnitudes.lean:572` | 211 |
| 201 | `New.Data.n_mono` | `grh/src/New/Reduction/Data/Magnitudes.lean:581` | 212 |
| 202 | `New.Data.k_even` | `grh/src/New/Reduction/Data/Magnitudes.lean:586` | 221 |
| 203 | `New.Data.r_add_six_le_t` | `grh/src/New/Reduction/Data/Magnitudes.lean:596` | 213 |
| 204 | `New.Data.k_add_t_add_one_le_halfGap` | `grh/src/New/Reduction/Data/Magnitudes.lean:605` | 188 |
| 205 | `New.Data.x_pow_le_x₁` | `grh/src/New/Reduction/Data/Sizes.lean:46` | 270 |
| 206 | `New.Data.logX₁_pow_le_logB` | `grh/src/New/Reduction/Data/Sizes.lean:58` | 269 |
| 207 | `New.Data.m_sq_mem_Icc` | `grh/src/New/Reduction/Data/Sizes.lean:69` | 206 |
| 208 | `New.Data.x₁_pow_le_sqrt_b` | `grh/src/New/Reduction/Data/Sizes.lean:87` | 200 |
| 209 | `New.Data.r_le_two_mul_k` | `grh/src/New/Reduction/Data/Sizes.lean:103` | 211 |
| 210 | `New.Data.m_pow_le_two_pow_l₀` | `grh/src/New/Reduction/Data/Sizes.lean:116` | 219 |
| 211 | `New.Data.f_mem_Icc` | `grh/src/New/Reduction/Data/Sizes.lean:125` | 154 |
| 212 | `New.Data.f_even` | `grh/src/New/Reduction/Data/Sizes.lean:135` | 155 |
| 213 | `New.Data.q₂_le` | `grh/src/New/Reduction/Data/Sizes.lean:146` | 194 |
| 214 | `New.Data.log_classNumber_le` | `grh/src/New/Reduction/Data/Sizes.lean:161` | 150 |
| 215 | `New.Data.a_div_x₁_mem_Icc` | `grh/src/New/Reduction/Data/Sizes.lean:182` | 259 |
| 216 | `New.Data.levelPrime_mem_Ioo` | `grh/src/New/Reduction/Data/Sizes.lean:206` | 271 |
| 217 | `New.Data.bigOmega_le_one` | `grh/src/New/Reduction/Data/Sizes.lean:213` | 102 |
| 218 | `New.Data.log_M_div_bigOmega_mem_Icc` | `grh/src/New/Reduction/Data/Sizes.lean:219` | 88 |
| 219 | `New.Data.abs_log_M_mul_rootDisc_le` | `grh/src/New/Reduction/Data/Sizes.lean:232` | 112 |
| 220 | `New.Data.levelOf_lastResidueLevel_le_chosenLevel` | `grh/src/New/Reduction/IntegralTargetForms.lean:38` | 69 |
| 221 | `New.Data.classAut_lastResidueLevel_eq_bot` | `grh/src/New/Reduction/IntegralTargetForms.lean:50` | 48 |
| 222 | `New.Data.targetLattice` | `grh/src/New/Reduction/IntegralTargetForms.lean:64` | 51 |
| 223 | `New.Data.mem_integralVectors_targetLattice` | `grh/src/New/Reduction/IntegralTargetForms.lean:90` | 19 |
| 224 | `New.Data.normSqAt_targetLattice` | `grh/src/New/Reduction/IntegralTargetForms.lean:102` | 18 |
| 225 | `New.Data.volume_targetLattice` | `grh/src/New/Reduction/IntegralTargetForms.lean:108` | 17 |
| 226 | `New.Data.injective_lift_targetLattice` | `grh/src/New/Reduction/IntegralTargetForms.lean:113` | 20 |
| 227 | `New.ColengthDvd` | `grh/src/New/Reduction/Lattices/Colength.lean:34` | 0 |
| 228 | `New.ColengthDvd.of_le` | `grh/src/New/Reduction/Lattices/Colength.lean:39` | 237 |
| 229 | `New.ColengthDvd.of_dvd` | `grh/src/New/Reduction/Lattices/Colength.lean:42` | 239 |
| 230 | `New.ColengthDvd.trans` | `grh/src/New/Reduction/Lattices/Colength.lean:49` | 232 |
| 231 | `New.ColengthDvd.comap` | `grh/src/New/Reduction/Lattices/Colength.lean:64` | 237 |
| 232 | `New.ColengthDvd.map` | `grh/src/New/Reduction/Lattices/Colength.lean:74` | 235 |
| 233 | `New.ColengthDvd.comp` | `grh/src/New/Reduction/Lattices/Colength.lean:91` | 231 |
| 234 | `New.IsOntoUpToColength` | `grh/src/New/Reduction/Lattices/Colength.lean:104` | 0 |
| 235 | `New.IsOntoUpToColength.prod` | `grh/src/New/Reduction/Lattices/Colength.lean:112` | 82 |
| 236 | `New.colengthDvd_inf_comap_span` | `grh/src/New/Reduction/Lattices/Colength.lean:131` | 238 |
| 237 | `New.ColengthDvd.of_det_dvd` | `grh/src/New/Reduction/Lattices/Colength.lean:160` | 237 |
| 238 | `New.colengthDvd_top_smul_top` | `grh/src/New/Reduction/Lattices/Colength.lean:189` | 234 |
| 239 | `New.colengthDvd_sup_span` | `grh/src/New/Reduction/Lattices/Colength.lean:199` | 233 |
| 240 | `New.ColengthDvd.relLength_le` | `grh/src/New/Reduction/Lattices/Colength.lean:216` | 236 |
| 241 | `New.IsOntoUpToColength.exists_relLength_le` | `grh/src/New/Reduction/Lattices/Colength.lean:257` | 229 |
| 242 | `New.PrimePadicIso` | `grh/src/New/Reduction/Lattices/Heights.lean:30` | 0 |
| 243 | `New.HeightLe` | `grh/src/New/Reduction/Lattices/Heights.lean:41` | 0 |
| 244 | `New.log_product_formula` | `grh/src/New/Reduction/Lattices/Heights.lean:53` | 222 |
| 245 | `New.HeightLe.mono` | `grh/src/New/Reduction/Lattices/Heights.lean:77` | 193 |
| 246 | `New.HeightLe.rpow_mul` | `grh/src/New/Reduction/Lattices/Heights.lean:88` | 66 |
| 247 | `New.HeightLe.of_mul_le` | `grh/src/New/Reduction/Lattices/Heights.lean:107` | 193 |
| 248 | `New.HeightLe.of_le` | `grh/src/New/Reduction/Lattices/Heights.lean:125` | 193 |
| 249 | `New.HeightLe.inv_const` | `grh/src/New/Reduction/Lattices/Heights.lean:134` | 189 |
| 250 | `New.HeightLe.mul` | `grh/src/New/Reduction/Lattices/Heights.lean:141` | 193 |
| 251 | `New.HeightLe.prod` | `grh/src/New/Reduction/Lattices/Heights.lean:159` | 193 |
| 252 | `New.HeightLe.pow` | `grh/src/New/Reduction/Lattices/Heights.lean:169` | 193 |
| 253 | `New.HeightLe.norm_algebraMap_norm_gen_le` | `grh/src/New/Reduction/Lattices/Heights.lean:175` | 39 |
| 254 | `New.HeightLe.nonneg_of_one` | `grh/src/New/Reduction/Lattices/Heights.lean:191` | 192 |
| 255 | `New.HeightLe.neg_le_of_norm_map_le` | `grh/src/New/Reduction/Lattices/Heights.lean:225` | 191 |
| 256 | `New.PrimePadicIso.conj` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:52` | 0 |
| 257 | `New.PrimePadicIso.place` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:55` | 292 |
| 258 | `New.PrimePadicIso.integers` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:58` | 0 |
| 259 | `New.PrimePadicIso.conj_snd_apply` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:60` | 291 |
| 260 | `New.PrimePadicIso.norm_place` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:63` | 290 |
| 261 | `New.PrimePadicIso.inv_pow_le_norm_of_dvd` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:67` | 263 |
| 262 | `New.PrimePadicIso.Carries` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:75` | 258 |
| 263 | `New.PrimePadicIso.Carries.fromBlocks` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:86` | 77 |
| 264 | `New.conjAut` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:103` | 0 |
| 265 | `New.TwistedLattice` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:109` | 0 |
| 266 | `New.TwistedLattice.integralVectors` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:146` | 288 |
| 267 | `New.TwistedLattice.mem_integralVectors` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:150` | 287 |
| 268 | `New.TwistedLattice.IndexLe` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:159` | 253 |
| 269 | `New.TwistedLattice.IndexLe.mono` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:168` | 257 |
| 270 | `New.TwistedLattice.IndexLe.of_comp_equiv` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:174` | 255 |
| 271 | `New.TwistedLattice.indexLe_of_colengthDvd` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:188` | 230 |
| 272 | `New.TwistedLattice.IndexLe.sumElim` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:207` | 76 |
| 273 | `New.TwistedLattice.indexLe_card_mul` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:220` | 241 |
| 274 | `New.TwistedLattice.toBlocks₁₁_formGram_sumElim` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:251` | 294 |
| 275 | `New.TwistedLattice.toBlocks₂₂_formGram_sumElim` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:255` | 294 |
| 276 | `New.TwistedLattice.conjCoord` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:265` | 293 |
| 277 | `New.TwistedLattice.normSqAt` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:269` | 0 |
| 278 | `New.TwistedLattice.CovolumeLe` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:275` | 253 |
| 279 | `New.TwistedLattice.map_inner_lift_one` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:283` | 265 |
| 280 | `New.TwistedLattice.CovolumeLe.norm_map_det_gram_le` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:294` | 256 |
| 281 | `New.TwistedLattice.covolumeLe_of_normSqAt_le` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:317` | 240 |
| 282 | `New.TwistedLattice.CovolumeLe.sumElim` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:330` | 75 |
| 283 | `New.TwistedLattice.volume` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:353` | 0 |
| 284 | `New.TwistedLattice.volume_eq_det_adjoint_comp` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:359` | 273 |
| 285 | `New.TwistedLattice.volume_ne_zero` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:363` | 264 |
| 286 | `New.TwistedLattice.norm_det_mul_det_gram_le_one` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:375` | 254 |
| 287 | `New.TwistedLattice.exists_matrix_elim_mem_lattice` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:388` | 228 |
| 288 | `New.TwistedLattice.norm_pow_mul_det_gram_le` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:412` | 74 |
| 289 | `New.TwistedLattice.heightLe_pow_mul_det_gram` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:450` | 73 |
| 290 | `New.TwistedLattice.covolume_add_index_nonneg` | `grh/src/New/Reduction/Lattices/TwistedLattice.lean:477` | 79 |
| 291 | `New.star_inequality` | `grh/src/New/Reduction/MainInequality.lean:87` | 94 |
| 292 | `New.Data.primeRemainder_le` | `grh/src/New/Reduction/OneSidedBound.lean:33` | 105 |
| 293 | `New.eventually_exists_data_scales` | `grh/src/New/Reduction/OneSidedBound.lean:74` | 170 |
| 294 | `New.eventually_abs_primeRemainder_exp_le` | `grh/src/New/Reduction/OneSidedBound.lean:95` | 103 |
| 295 | `New.eventually_primeRemainder_natCast_le` | `grh/src/New/Reduction/OneSidedBound.lean:125` | 103 |
| 296 | `New.primeRemainder_sub_primeRemainder_floor_le` | `grh/src/New/Reduction/OneSidedBound.lean:159` | 107 |
| 297 | `New.natFloor_rpow_le_two_mul_rpow` | `grh/src/New/Reduction/OneSidedBound.lean:170` | 197 |
| 298 | `New.dvd_two_mul_succ_and_not_dvd_succ` | `grh/src/New/Reduction/OneSidedBound.lean:185` | 93 |
| 299 | `New.eventually_primeRemainder_le_rpow` | `grh/src/New/Reduction/OneSidedBound.lean:200` | 91 |
| 300 | `New.grh` | `grh/src/New/Reduction/OneSidedBound.lean:239` | 129 |
| 301 | `New.lambdaKResidueClass_eq_ite` | `grh/src/New/Reduction/PrimeSums.lean:38` | 250 |
| 302 | `New.sum_lambdaKResidueClass_mul_posPart` | `grh/src/New/Reduction/PrimeSums.lean:45` | 104 |
| 303 | `New.Data.mainAmount` | `grh/src/New/Reduction/PrimeSums.lean:62` | 0 |
| 304 | `New.Data.mainPrimeSum` | `grh/src/New/Reduction/PrimeSums.lean:68` | 0 |
| 305 | `New.Data.totalRemainder` | `grh/src/New/Reduction/PrimeSums.lean:73` | 0 |
| 306 | `New.Data.card_aPlaces` | `grh/src/New/Reduction/PrimeSums.lean:79` | 132 |
| 307 | `New.Data.f_eq_card_aPlaces_mul` | `grh/src/New/Reduction/PrimeSums.lean:83` | 131 |
| 308 | `New.Data.mem_aPlaces_iff_of_mul_mem_bPlaces` | `grh/src/New/Reduction/PrimeSums.lean:89` | 98 |
| 309 | `New.Data.card_filter_mem_bPlaces` | `grh/src/New/Reduction/PrimeSums.lean:101` | 78 |
| 310 | `New.Data.sum_aPlaces_lambdaKResidueClass_mul_posPart` | `grh/src/New/Reduction/PrimeSums.lean:114` | 97 |
| 311 | `New.Data.sum_aPlaces_primeSum` | `grh/src/New/Reduction/PrimeSums.lean:135` | 96 |
| 312 | `New.Data.sum_log_weight` | `grh/src/New/Reduction/PrimeSums.lean:153` | 153 |
| 313 | `New.Data.card_aPlaces_mul_mainPrimeSum` | `grh/src/New/Reduction/PrimeSums.lean:165` | 99 |
| 314 | `New.Data.totalRemainder_eq` | `grh/src/New/Reduction/PrimeSums.lean:177` | 95 |
| 315 | `New.Data.lambdaKResidueClass_mul_posPart_le_ite` | `grh/src/New/Reduction/PrimeSums.lean:187` | 80 |
| 316 | `New.Data.primeSum_le` | `grh/src/New/Reduction/PrimeSums.lean:206` | 118 |
| 317 | `New.Data.primeSum_mem_Icc` | `grh/src/New/Reduction/PrimeSums.lean:223` | 117 |
| 318 | `New.Data.jetSize_mem_Icc` | `grh/src/New/Reduction/PrimeSums.lean:235` | 87 |
| 319 | `New.Data.jetSize_sub_primeSum_mem_Icc` | `grh/src/New/Reduction/PrimeSums.lean:253` | 86 |
| 320 | `New.Data.directionAmount_mem_Icc` | `grh/src/New/Reduction/PrimeSums.lean:267` | 83 |
| 321 | `New.Data.le_mainAmount` | `grh/src/New/Reduction/PrimeSums.lean:289` | 84 |
| 322 | `New.Data.mainAmount_nonneg` | `grh/src/New/Reduction/PrimeSums.lean:295` | 85 |
| 323 | `New.Data.divisibilityError` | `grh/src/New/Reduction/ShortAndEnough.lean:41` | 0 |
| 324 | `New.Data.divisibilityError_nonneg` | `grh/src/New/Reduction/ShortAndEnough.lean:43` | 14 |
| 325 | `New.Data.divisibilityError_eq_zero` | `grh/src/New/Reduction/ShortAndEnough.lean:49` | 14 |
| 326 | `New.Data.sum_divisibilityError_mul_log_le` | `grh/src/New/Reduction/ShortAndEnough.lean:56` | 14 |
| 327 | `New.Data.exists_colengthDvd_gaugeLe_divisibilityError` | `grh/src/New/Reduction/ShortAndEnough.lean:74` | 14 |
| 328 | `New.Data.gainExponent` | `grh/src/New/Reduction/ShortAndEnough.lean:89` | 0 |
| 329 | `New.Data.invGainFactor` | `grh/src/New/Reduction/ShortAndEnough.lean:93` | 0 |
| 330 | `New.Data.prime_of_mem_smallNonsplitPrimes_union` | `grh/src/New/Reduction/ShortAndEnough.lean:98` | 227 |
| 331 | `New.Data.invGainFactor_pos` | `grh/src/New/Reduction/ShortAndEnough.lean:106` | 11 |
| 332 | `New.Data.sum_log_smallNonsplitPrimes_union_le` | `grh/src/New/Reduction/ShortAndEnough.lean:112` | 226 |
| 333 | `New.Data.log_invGainFactor_le` | `grh/src/New/Reduction/ShortAndEnough.lean:127` | 12 |
| 334 | `New.Data.norm_invGainFactor` | `grh/src/New/Reduction/ShortAndEnough.lean:153` | 13 |
| 335 | `New.Data.seesawConst` | `grh/src/New/Reduction/ShortAndEnough.lean:170` | 0 |
| 336 | `New.Data.scaledInclusion` | `grh/src/New/Reduction/ShortAndEnough.lean:174` | 44 |
| 337 | `New.Data.projectedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:180` | 33 |
| 338 | `New.Data.normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:185` | 33 |
| 339 | `New.Data.coe_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:191` | 9 |
| 340 | `New.Data.integralRamified` | `grh/src/New/Reduction/ShortAndEnough.lean:208` | 44 |
| 341 | `New.Data.exists_lowerChain_poincare_eq` | `grh/src/New/Reduction/ShortAndEnough.lean:217` | 26 |
| 342 | `New.Data.normSqAt_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:231` | 7 |
| 343 | `New.Data.span_short_integralRamified_eq_top` | `grh/src/New/Reduction/ShortAndEnough.lean:254` | 6 |
| 344 | `New.Data.finrank_sourceForm_le_two_mul` | `grh/src/New/Reduction/ShortAndEnough.lean:290` | 44 |
| 345 | `New.Data.normalizedPoincare_mem_integralVectors` | `grh/src/New/Reduction/ShortAndEnough.lean:304` | 5 |
| 346 | `New.Data.indexLe_of_mem_image_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:342` | 4 |
| 347 | `New.Data.indexLe_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:373` | 4 |
| 348 | `New.Data.range_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:386` | 9 |
| 349 | `New.Data.five_halves_mul_one_add_log_le` | `grh/src/New/Reduction/ShortAndEnough.lean:393` | 167 |
| 350 | `New.Data.targetDim_pos` | `grh/src/New/Reduction/ShortAndEnough.lean:403` | 53 |
| 351 | `New.Data.exists_le_finrank_iSup_range_normalizedPoincare` | `grh/src/New/Reduction/ShortAndEnough.lean:410` | 8 |
| 352 | `New.Data.enough_forms` | `grh/src/New/Reduction/ShortAndEnough.lean:448` | 8 |
| 353 | `New.LFunction_ne_zero_of_primeRemainder_le` | `grh/src/New/Reduction/Zeros/Criterion.lean:37` | 60 |
| 354 | `New.lambdaKResidueClass` | `grh/src/New/Reduction/Zeros/PrimeError.lean:45` | 0 |
| 355 | `New.logDerivMean` | `grh/src/New/Reduction/Zeros/PrimeError.lean:56` | 0 |
| 356 | `New.primeRemainder` | `grh/src/New/Reduction/Zeros/PrimeError.lean:65` | 0 |
| 357 | `New.sum_vonMangoldt_div_le` | `grh/src/New/Reduction/Zeros/PrimeError.lean:96` | 174 |
| 358 | `New.re_logDerivMean_one_eq_add_re_logDeriv` | `grh/src/New/Reduction/Zeros/PrimeError.lean:151` | 109 |
| 359 | `New.re_logDerivMean_one` | `grh/src/New/Reduction/Zeros/PrimeError.lean:166` | 108 |
| 360 | `New.analyticAt_logDerivMean_of_one_le_re` | `grh/src/New/Reduction/Zeros/PrimeError.lean:172` | 246 |
| 361 | `New.primeRemainder_eq_sum_posPart` | `grh/src/New/Reduction/Zeros/PrimeError.lean:198` | 242 |
| 362 | `New.primeRemainder_eq_sum` | `grh/src/New/Reduction/Zeros/PrimeError.lean:215` | 243 |
| 363 | `New.LSeries_lambdaKResidueClass` | `grh/src/New/Reduction/Zeros/PrimeError.lean:230` | 164 |
| 364 | `New.LSeries_lambdaKResidueClass_eq_add_logDerivMean` | `grh/src/New/Reduction/Zeros/PrimeError.lean:263` | 63 |
| 365 | `New.integral_primeRemainder` | `grh/src/New/Reduction/Zeros/PrimeError.lean:293` | 61 |
| 366 | `New.ofReal_re_logDerivMean_one` | `grh/src/New/Reduction/Zeros/PrimeError.lean:335` | 64 |
| 367 | `New.tendsto_sub_mul_logDerivMean` | `grh/src/New/Reduction/Zeros/PrimeError.lean:363` | 248 |
| 368 | `New.tendsto_logDerivMean_residue` | `grh/src/New/Reduction/Zeros/PrimeError.lean:387` | 247 |
| 369 | `New.isPolar_primeRemainder` | `grh/src/New/Reduction/Zeros/PrimeError.lean:414` | 59 |
| 370 | `New.sum_Icc_vonMangoldt_le_six_mul` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:39` | 214 |
| 371 | `New.primeRemainder_eq_integral_countError_sub` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:80` | 244 |
| 372 | `New.abs_primeRemainder_sub_le` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:116` | 107 |
| 373 | `New.abs_primeRemainder_exp_sub_le` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:137` | 106 |
| 374 | `New.eventually_norm_logDerivMean_div_le` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:178` | 245 |
| 375 | `New.eventually_abs_primeRemainder_le` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:217` | 62 |
| 376 | `New.tendsto_primeRemainder` | `grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean:233` | 61 |
| 377 | `New.exists_isCutPair_besselAverage` | `grh/src/New/Spanning/Bessel/CutTailBound.lean:411` | 55 |
| 378 | `New.Filling.linkSecondMoment_isOpenElement_le` | `grh/src/New/Spanning/MainTerm/EnergyEstimate.lean:631` | 38 |
| 379 | `New.Data.targetDim_eq_finrank_goodForms_spaceW` | `grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean:406` | 52 |
| 380 | `New.Filling.secondMoment_remainingTerms_le` | `grh/src/New/Spanning/RemainingTerms/Sum.lean:682` | 35 |
| 381 | `New.Data.targetDim_le_card_mul_besselDegree_mul_mass` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:93` | 31 |
| 382 | `New.Data.bad_types_rare` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:244` | 32 |
| 383 | `New.Data.isNearIsometry_e₀_comp_scaledPoincare` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:257` | 30 |
| 384 | `New.Data.sum_hilbertSchmidtNorm_scaledPoincare_sq_le` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:270` | 28 |
| 385 | `New.Data.finrank_targetForms_ne_zero` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:307` | 54 |
| 386 | `New.Data.isSpread_goodPoincare` | `grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean:339` | 29 |
| 387 | `New.Filling.HasAmplitudeBlocks.hilbertSchmidtNorm_sq_eq_secondMoment` | `grh/src/New/Spanning/Unfolding/Moments.lean:137` | 45 |
| 388 | `New.Data.exists_err_gaugeLe_compositeLift` | `grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean:494` | 15 |
| 389 | `New.FrobeniusCycle.index_mul_finrank_defectConditions_le` | `grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean:939` | 56 |
| 390 | `New.Data.classAut_eq_bot_of_le_chosenLevel` | `grh/src/New/UpperBound/Objects/LiftChains.lean:535` | 49 |
| 391 | `New.Data.seesaw_identity` | `grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean:624` | 27 |
| 392 | `New.Data.weylNormSq_compositeLift_le` | `grh/src/New/UpperBound/Size/ArchimedeanSize.lean:436` | 10 |
| 393 | `New.Data.normSqAt_goodProjTranslate_le` | `grh/src/New/UpperBound/Size/ArchimedeanSize.lean:526` | 22 |
| 394 | `New.Data.le_finrank_ramifiedSourceForms` | `grh/src/New/UpperBound/Size/ShortColumns.lean:944` | 43 |
| 395 | `New.Data.span_isShort_ramifiedSourceForms_eq_top` | `grh/src/New/UpperBound/Size/ShortColumns.lean:1002` | 42 |

### G exposure sets

**provenance: ai** · A range lists every consecutive constant ID between its endpoints. The empty set means the root type reaches no definition above the Mathlib boundary.

| Set ID | Definitions | Constant IDs |
|---:|---:|---|
| 0 | 0 | ∅ |
| 1 | 717 | 1, 225–226, 228–230, 233–239, 242, 254, 257–258, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 833–834, 836, 838, 842, 844–851, 853, 858–861, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1148–1149, 1234, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1543, 1549–1550, 1559, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1631–1632, 1639–1641, 1643, 1655, 1661–1662, 1665, 1668, 1689, 1704–1705, 1723, 1726, 1741, 1745, 1757, 1761, 1769–1770, 1777, 1780, 1789, 1791, 1802, 1807–1808, 1812–1813, 1823, 1873, 1875–1877, 1879, 1884–1885, 1905, 1927, 1948, 2011, 2015, 2038, 2057, 2066, 2078, 2101, 2104, 2106, 2113, 2153, 2182, 2184, 2194, 2203–2204, 2239, 2251, 2266, 2268, 2271–2272, 2289, 2295, 2300, 2304, 2314, 2346–2347, 2349, 2371, 2380, 2388, 2405, 2411, 2425, 2428, 2439–2440, 2443–2444, 2454–2455, 2464–2467, 2486, 2495, 2497, 2501–2502, 2510–2511, 2546–2547, 2554, 2571, 2738–2739, 2741, 2743, 2838, 2847, 2861, 2864, 2866, 2868, 2889–2892, 2929–2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2952, 2954, 2967–2969, 3103, 3109, 3117–3118, 3121–3122, 3131, 3134, 3142, 3149, 3156, 3158, 3181–3182, 3209–3210, 3212, 3251–3253, 3303–3304, 3306, 3336, 3341, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3545, 3568, 3570–3571, 3574, 3812, 3832–3834, 3836–3837, 3839, 3841, 3843, 3849, 3852, 3865–3866, 3880, 3895, 3898, 3902, 3928, 3937, 3947–3948, 3966, 3981, 4021–4024, 4027, 4031–4032, 4034, 4042, 4052, 4060–4061, 4082–4088, 4104–4105, 4154, 4169, 4177, 4182, 4192, 4194–4197, 4200, 4268, 4277, 4297–4299, 4304, 4313, 4408, 4423, 4425, 4429–4431, 4435, 4449–4450, 4500–4501, 4506, 4511, 4514, 4525, 4544, 4546, 4548–4549, 4563, 4608, 4611, 4625, 4634, 4636, 4638, 4640–4641, 4647, 4654–4657, 4661, 4674, 4687, 4691, 4730, 4733–4734, 4736, 4740–4741, 4766, 4783, 4785–4786, 4790, 4793, 4795–4798, 4800, 4812, 4816–4817, 4819, 4821, 4825–4832, 4844–4850, 4862, 4871, 4895–4897, 4910–4917, 4928–4946, 4989–4990, 4998–4999, 5012, 5016–5018, 5024, 5077–5078, 5081, 5084–5085, 5087–5089, 5095–5096, 5101, 5119, 5138, 5143, 5155, 5164–5165, 5171, 5178, 5186, 5204–5205, 5212, 5217, 5230–5232, 5235, 5239–5240, 5252, 5259, 5263, 5272, 5277, 5307, 5312, 5317, 5321, 5327–5328, 5341–5342, 5352–5354, 5370, 5379, 5391, 5394, 5405, 5417, 5419, 5433–5434, 5438, 5445, 5451, 5455, 5459, 5461, 5472–5473, 5475, 5484, 5505–5506, 5510–5511, 5515, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5562, 5567–5569, 5574, 5577–5578, 5582, 5584, 5587, 5594, 5610, 5619–5620, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6032, 6035, 6063, 6071, 6076–6078, 6084, 6088–6089, 6091, 6101, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6368–6371, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801, 6807, 6822, 6827, 6837, 6839–6840, 6842–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6927, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 2 | 53 | 1, 225–226, 228–230, 254, 257–258, 718, 1043, 1051–1054, 1063–1064, 1136–1142, 1148–1149, 1511–1514, 1523–1524, 1526–1527, 1584, 1614, 1754–1755, 5739, 6368–6371, 6666–6667, 6791, 6794, 6827, 6842, 6870, 6885, 6902, 6945 |
| 3 | 49 | 1, 225–226, 228–230, 254, 257–258, 718, 1043, 1051–1054, 1063–1064, 1136–1142, 1148–1149, 1511–1514, 1523–1524, 1526, 1754–1755, 5739, 6368–6371, 6666–6667, 6790, 6794, 6827, 6842, 6870, 6902, 6945 |
| 4 | 1133 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599–600, 605, 607, 609, 612, 615–617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1768–1770, 1775, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871–1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2124, 2128, 2141, 2153, 2157, 2165–2166, 2168–2169, 2172–2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388, 2393–2394, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2437, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3862, 3865–3866, 3868, 3879–3881, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4205, 4212, 4218, 4227–4228, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4591, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5307, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6093–6095, 6106, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 5 | 1131 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599–600, 605, 607, 609, 612, 615–617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1768–1770, 1775, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871–1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2128, 2141, 2153, 2157, 2165–2166, 2168–2169, 2172–2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388, 2393–2394, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2437, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3862, 3865–3866, 3868, 3879–3881, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4205, 4212, 4218, 4227–4228, 4238–4239, 4250–4251, 4254–4255, 4262, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4591, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5307, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6093–6095, 6106, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 6 | 1113 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599–600, 605, 607, 609, 612, 615–617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1768–1770, 1775, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871–1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1908, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2124, 2128, 2141, 2150, 2153, 2157, 2165–2166, 2168–2169, 2172–2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2229, 2235, 2239, 2243, 2245, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2291, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388, 2393, 2405, 2408–2409, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2437, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181–3182, 3204, 3209–3219, 3232–3233, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3372, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3824, 3827–3828, 3841, 3843, 3862, 3865–3866, 3868, 3879–3880, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4591, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143–5144, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5218, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5307, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 7 | 1099 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599–600, 605, 607, 609, 612, 615–617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1768–1770, 1775, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871–1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2128, 2141, 2153, 2157, 2165–2166, 2168–2169, 2172–2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388, 2393, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2437, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181–3182, 3204, 3209–3219, 3232–3233, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3868, 3879–3880, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5307, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 8 | 1064 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 597, 600, 605, 609, 612, 617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2128, 2141, 2153, 2157, 2165–2166, 2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2235, 2239, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388–2389, 2393, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181, 3209–3212, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3868, 3879–3880, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 9 | 1063 | 1, 225–226, 228, 230, 233–239, 242–243, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 597, 600, 605, 609, 612, 617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1596–1599, 1602–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1879, 1881, 1884–1885, 1890–1892, 1894, 1910, 1929–1933, 1948, 1950, 1954–1955, 2007, 2009–2015, 2023, 2030, 2038, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2128, 2141, 2153, 2157, 2165–2166, 2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2208, 2210–2211, 2217, 2226, 2235, 2239, 2251, 2253–2254, 2261, 2268–2274, 2276, 2279–2281, 2284, 2295, 2304, 2308, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2357, 2359–2360, 2376, 2388, 2393, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2435, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3133, 3149, 3152, 3156, 3161–3162, 3174, 3181, 3209–3212, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3868, 3879–3880, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4689, 4691, 4730, 4734–4736, 4738, 4747, 4756, 4758, 4765–4770, 4780, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5128, 5131–5132, 5134, 5137–5138, 5143, 5147, 5151, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5312–5315, 5317, 5321, 5327, 5331, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5534, 5543–5544, 5553–5554, 5556, 5559, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6804, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6877, 6883–6885, 6888, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 10 | 682 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540, 567, 571, 597, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1737, 1740–1741, 1745–1746, 1757, 1761, 1770, 1777, 1780–1781, 1789, 1802–1803, 1807–1809, 1812–1816, 1854, 1858–1859, 1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1908, 1933, 1950, 2007, 2009, 2011–2014, 2057, 2083, 2101, 2106, 2113, 2150, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2243, 2245, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2291, 2314, 2325–2326, 2331, 2346–2347, 2357, 2359, 2388, 2405, 2409, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864–2865, 2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3347, 3350, 3366, 3368, 3370, 3372, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4454, 4463, 4470, 4476, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4802, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5128, 5134, 5144, 5147, 5164, 5178, 5188, 5204–5205, 5218, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5595, 5604, 5608–5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 11 | 705 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1596–1599, 1605–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1746, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1910, 1933, 1950, 2007, 2009–2014, 2057, 2083, 2101, 2106, 2128, 2141, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2357, 2359, 2388, 2405, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864, 2888–2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4490, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4669, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5109, 5128, 5134, 5147, 5164, 5178, 5188, 5204–5205, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5321, 5327, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5409, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5591, 5595, 5597, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6070–6071, 6076–6077, 6085, 6087, 6089, 6091, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6876, 6883, 6885, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 12 | 702 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1596–1599, 1605–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1746, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1820, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1910, 1933, 1950, 2007, 2009–2014, 2057, 2083, 2101, 2106, 2128, 2141, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2357, 2359, 2388, 2405, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864, 2888–2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4490, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4669, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5109, 5128, 5134, 5147, 5164, 5178, 5188, 5204–5205, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5321, 5327, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5409, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5591, 5595, 5597, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6876, 6883, 6885, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 13 | 701 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 816–817, 819, 826–827, 830–831, 836–838, 842, 844–851, 853, 855–856, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1596–1599, 1605–1606, 1614, 1617–1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1746, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1910, 1933, 1950, 2007, 2009–2014, 2057, 2083, 2101, 2106, 2128, 2141, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2357, 2359, 2388, 2405, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864, 2888–2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4490, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4669, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5109, 5128, 5134, 5147, 5164, 5178, 5188, 5204–5205, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5321, 5327, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5409, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5591, 5595, 5597, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6093–6095, 6117, 6119, 6121, 6124, 6126–6127, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856–6857, 6859, 6870–6876, 6883, 6885, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 14 | 683 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1746, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1910, 1933, 1950, 2007, 2009, 2011–2014, 2057, 2083, 2101, 2106, 2128, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2359, 2388, 2405, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864, 2888–2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4490, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4669, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5109, 5128, 5134, 5147, 5164, 5178, 5188, 5204–5205, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5321, 5327, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5409, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5591, 5595, 5597, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6859, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 15 | 682 | 1, 225–226, 228, 230, 233–239, 242–243, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540, 567, 571, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1679, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1723, 1728, 1737, 1740–1741, 1745–1746, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1801, 1803, 1807–1809, 1812–1816, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1884–1885, 1890–1892, 1933, 1950, 2007, 2009, 2011–2014, 2057, 2083, 2101, 2106, 2128, 2153, 2157, 2165–2166, 2184, 2189, 2194, 2200, 2203–2204, 2208, 2210–2211, 2217, 2239, 2251, 2253–2254, 2269, 2271–2273, 2276, 2279, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2359, 2388, 2405, 2411–2412, 2425, 2428–2430, 2435, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2864, 2888–2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3133, 3152, 3156, 3161–3162, 3174, 3303–3306, 3336, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4021–4022, 4032, 4039, 4041–4042, 4052, 4054, 4058, 4074–4076, 4101, 4113, 4118, 4154, 4161–4162, 4169, 4172–4173, 4177, 4182, 4187–4189, 4191–4192, 4194, 4200–4205, 4212, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4454, 4463, 4470, 4476, 4490, 4500, 4526, 4549, 4555, 4558–4559, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4655–4657, 4669, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4895–4898, 4900, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5013, 5029–5041, 5068–5069, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5109, 5128, 5134, 5147, 5164, 5178, 5188, 5204–5205, 5235, 5240, 5259, 5263, 5282, 5287, 5293, 5299, 5313, 5315, 5321, 5327, 5331, 5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384, 5391, 5394, 5405, 5407, 5409, 5417, 5419–5420, 5433–5434, 5445, 5459, 5461, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5514–5515, 5526, 5534, 5543, 5553, 5556, 5561, 5569, 5574, 5579–5580, 5591, 5595, 5597, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6859, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 16 | 899 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1723, 1737, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1820, 1823, 1868, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1908, 1929–1932, 1948, 1950, 2011, 2015, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2150, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2211, 2226, 2229, 2235, 2239, 2243, 2251, 2253–2254, 2268, 2270–2274, 2279, 2284, 2291, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388–2389, 2393–2394, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2551, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3370, 3372, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3865–3866, 3880–3881, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4200, 4218, 4227–4228, 4230–4231, 4234, 4238–4241, 4245–4246, 4250–4251, 4254–4255, 4262, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4579–4581, 4591, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4669, 4672, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4746–4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5131–5132, 5134, 5138, 5143–5144, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5321, 5327, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6095, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 17 | 878 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1723, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1823, 1868–1869, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1929–1932, 1948, 2011, 2015, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2393–2394, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2551, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3865–3866, 3880–3881, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4129, 4133, 4135–4136, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4200, 4218, 4227–4228, 4239, 4250, 4255, 4262, 4265, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567–4569, 4579–4581, 4591, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4669, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5131–5132, 5134, 5138, 5143, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5321, 5327, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5551, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6095, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 18 | 879 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1723, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1823, 1868, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1929–1932, 1948, 2011, 2015, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2393–2394, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2551, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3183, 3189, 3200, 3204, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3865–3866, 3880–3881, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4200, 4218, 4227–4228, 4230, 4239–4241, 4245–4246, 4250, 4255, 4259, 4262, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567–4569, 4579–4581, 4591, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4669, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5131–5132, 5134, 5138, 5143, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5321, 5327, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6095, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 19 | 874 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1723, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1823, 1868, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1929–1932, 1948, 2011, 2015, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2393–2394, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2551, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3865–3866, 3880–3881, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4200, 4218, 4227–4228, 4238–4239, 4250–4251, 4254–4255, 4262, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567–4569, 4579–4581, 4591, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4669, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5131–5132, 5134, 5138, 5143, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5321, 5327, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6095, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 20 | 871 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1543, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1723, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1823, 1868, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1929–1932, 1948, 2011, 2015, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2393–2394, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2551, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2888–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3183, 3189, 3200, 3206–3219, 3231–3233, 3240, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3336, 3347, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3816, 3819, 3824, 3827–3828, 3841, 3843, 3865–3866, 3880–3881, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4199–4200, 4218, 4227–4228, 4239, 4250, 4255, 4262, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4449–4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567–4569, 4579–4581, 4591, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4669, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4994, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5079, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108–5109, 5131–5132, 5134, 5138, 5143, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5321, 5327, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5591, 5594–5597, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6088–6089, 6095, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945, 6950 |
| 21 | 896 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 833–834, 836, 838, 842, 844–851, 853, 858–861, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1234, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1650, 1655, 1668, 1678–1680, 1683, 1704, 1741, 1745, 1747–1748, 1757, 1761, 1768–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1816, 1823, 1868–1869, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1905, 1929–1932, 1948, 2011, 2015, 2021, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2157–2158, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2195, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2289, 2295, 2304, 2310, 2314, 2325, 2346–2347, 2349–2351, 2371, 2376, 2388–2389, 2393, 2405, 2408, 2411, 2422, 2425, 2428, 2437, 2439–2440, 2443, 2447–2448, 2454–2455, 2464–2467, 2469, 2475, 2486, 2492–2494, 2496–2497, 2501–2504, 2510–2511, 2571, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2863–2865, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3182, 3189, 3206, 3209–3219, 3231–3233, 3240, 3246, 3251–3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3884, 3886, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4129, 4133, 4135–4136, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200, 4218, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567–4569, 4579–4581, 4608, 4611, 4645–4646, 4648, 4654–4657, 4660–4661, 4674, 4686–4687, 4691, 4730, 4734–4736, 4738, 4740, 4744, 4747, 4765–4770, 4783, 4785–4786, 4790–4792, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4865–4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5119, 5131–5132, 5134, 5138, 5143, 5147, 5153, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5238–5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5341–5342, 5348, 5352–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513, 5515, 5517, 5526, 5531–5532, 5543, 5552–5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6927, 6929, 6933, 6939–6941, 6943, 6945 |
| 22 | 825 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1741, 1745, 1747–1748, 1757, 1761, 1768, 1770, 1777, 1780, 1789, 1802–1803, 1807–1808, 1812–1816, 1823, 1868, 1872–1873, 1875–1877, 1879, 1881, 1885, 1890–1891, 1894, 1929–1932, 1948, 2011, 2030, 2038, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2113, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2216, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2304, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2405, 2408, 2411, 2422, 2425, 2428, 2433, 2439–2440, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3182, 3204, 3209–3219, 3232–3233, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200, 4218, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4563, 4567, 4569, 4579–4581, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5131–5132, 5134, 5138, 5143, 5147, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5531–5532, 5543, 5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 23 | 855 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 597, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 833–834, 836, 838, 842, 844–851, 853, 858–861, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1234, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1549–1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1769–1770, 1775, 1777, 1780, 1789, 1803, 1807–1808, 1812–1815, 1823, 1873, 1875–1877, 1879, 1881, 1885, 1904–1905, 1908, 1929–1933, 1948, 1950, 2011, 2015, 2021, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2111, 2113, 2150, 2153, 2174, 2182, 2184, 2194–2195, 2203–2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2279, 2289, 2291, 2295, 2304, 2314, 2346–2347, 2349–2351, 2371, 2376, 2388–2389, 2393, 2405, 2411, 2425, 2428, 2439–2440, 2443, 2447–2448, 2454–2455, 2464–2467, 2469, 2475, 2486, 2492–2494, 2496–2497, 2501–2504, 2510–2511, 2571, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2863–2865, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2972, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3182, 3189, 3206, 3209–3219, 3231–3233, 3240, 3246, 3251–3253, 3303–3304, 3306, 3309, 3316–3317, 3321, 3325–3326, 3350, 3366, 3370, 3372, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3824, 3828, 3841, 3843, 3865–3866, 3880, 3884, 3886, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4129, 4133, 4135–4136, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200, 4218, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4463, 4470, 4476, 4498, 4500, 4525, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4608, 4611, 4645–4646, 4648, 4654–4657, 4660–4661, 4672, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4740, 4744, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4865–4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5119, 5134, 5138, 5143–5144, 5147, 5153, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5238–5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5341–5342, 5345, 5348, 5352–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513, 5515, 5517, 5526, 5531–5532, 5543, 5552–5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6927, 6929, 6933, 6939–6941, 6943, 6945 |
| 24 | 853 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 538, 540–541, 567, 571, 597, 605, 609, 612, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 833–834, 836, 838, 842, 844–851, 853, 858–861, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1234, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1549–1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1769–1770, 1775, 1777, 1780, 1789, 1803, 1807–1808, 1812–1815, 1823, 1873, 1875–1877, 1879, 1881, 1885, 1905, 1908, 1929–1932, 1948, 1950, 2011, 2015, 2021, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2111, 2113, 2150, 2153, 2174, 2182, 2184, 2194–2195, 2203–2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2279, 2289, 2291, 2295, 2304, 2314, 2346–2347, 2349–2351, 2371, 2376, 2388–2389, 2393, 2405, 2411, 2425, 2428, 2439–2440, 2443, 2447–2448, 2454–2455, 2464–2467, 2469, 2475, 2486, 2492–2494, 2496–2497, 2501–2504, 2510–2511, 2571, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2838–2840, 2842, 2847, 2861, 2863–2865, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 2972, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102–3103, 3114–3115, 3120, 3131, 3149, 3152, 3156, 3181–3182, 3189, 3206, 3209–3219, 3231–3233, 3240, 3246, 3251–3253, 3303–3304, 3306, 3309, 3316–3317, 3321, 3325–3326, 3350, 3366, 3370, 3372, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3528, 3531, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3824, 3828, 3841, 3843, 3865–3866, 3880, 3884, 3886, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4064, 4066–4067, 4075–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4129, 4133, 4135–4136, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194–4197, 4200, 4218, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4407–4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4463, 4470, 4476, 4498, 4500, 4525, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4563, 4565, 4567–4569, 4608, 4611, 4645–4646, 4648, 4654–4657, 4660–4661, 4672, 4674, 4687, 4691, 4730, 4734–4736, 4738, 4740, 4744, 4747, 4765–4770, 4783, 4785–4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4826–4832, 4862, 4865–4866, 4871, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5029–5041, 5068–5069, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5119, 5134, 5138, 5143–5144, 5147, 5153, 5164–5165, 5171, 5178, 5186, 5188, 5204–5205, 5231–5232, 5235, 5238–5240, 5252, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5317, 5341–5342, 5345, 5348, 5352–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5438, 5445, 5455, 5459, 5461, 5465, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513, 5515, 5517, 5526, 5531–5532, 5543, 5552–5553, 5556, 5559, 5567–5569, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6927, 6929, 6933, 6939–6941, 6943, 6945 |
| 25 | 755 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 595–597, 599, 605, 607, 609, 612, 615–617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1704, 1741, 1745, 1747–1748, 1757, 1761, 1768, 1770, 1775, 1777, 1780, 1789, 1803, 1807–1808, 1812–1816, 1823, 1868, 1872–1873, 1875–1877, 1881, 1885, 1890–1891, 1894, 1929–1932, 2011, 2049–2058, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2153, 2157, 2165, 2168–2169, 2172–2174, 2182, 2184, 2193–2194, 2203–2205, 2226, 2229, 2235, 2239, 2251, 2253–2254, 2268, 2270–2274, 2284, 2295, 2314, 2325, 2346–2347, 2350, 2376, 2388, 2405, 2408, 2411, 2422, 2425, 2428, 2439–2440, 2738, 2741, 2743, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2889, 2930, 2933, 2935–2939, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3114–3115, 3120, 3152, 3156, 3181–3182, 3209–3219, 3232–3233, 3246, 3251, 3253, 3303–3304, 3306, 3309, 3316–3318, 3321, 3325–3326, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186, 4188–4189, 4191–4192, 4194, 4200, 4218, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4463, 4470, 4476, 4498, 4500, 4525, 4535, 4538–4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4579–4581, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4674, 4687, 4691, 4734–4736, 4738, 4747, 4765, 4767–4770, 4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4866, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5131–5132, 5134, 5147, 5164–5165, 5178, 5188, 5204–5205, 5231–5232, 5235, 5240, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5307, 5312, 5314, 5341–5342, 5348, 5353–5354, 5369–5370, 5391, 5394, 5405, 5407, 5412, 5416–5417, 5419, 5433–5434, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513, 5515, 5517, 5526, 5543, 5553, 5556, 5567–5569, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012–6013, 6071, 6076, 6117, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6876, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 26 | 957 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 597, 600, 605, 609, 612, 617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1670, 1672–1674, 1676–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1803, 1807–1809, 1812–1816, 1820, 1823–1824, 1826, 1838, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1881, 1884–1885, 1890–1892, 1894, 1929–1932, 1950, 1954–1955, 2007, 2011–2014, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2153, 2157, 2165–2166, 2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2211, 2226, 2235, 2239, 2251, 2253–2254, 2268–2274, 2276, 2280–2281, 2284, 2295, 2314, 2318, 2325–2326, 2331, 2334, 2341–2342, 2346–2347, 2350, 2359–2360, 2376, 2388, 2405, 2408, 2411–2412, 2422–2423, 2425, 2428–2430, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2745, 2749, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2889, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2939, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3114–3115, 3120, 3133, 3152, 3156, 3161–3162, 3174, 3181, 3209–3212, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3868, 3879–3880, 3889, 3891–3892, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4648–4649, 4652, 4655–4657, 4660–4661, 4672, 4674, 4687, 4689, 4691, 4734–4736, 4738, 4747, 4756, 4758, 4765, 4767–4770, 4780, 4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4866, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5128, 5131–5132, 5134, 5137, 5147, 5151, 5164–5165, 5178, 5188, 5204–5205, 5231–5232, 5234–5235, 5240, 5255, 5259, 5263, 5269, 5276, 5279, 5282, 5287–5288, 5293, 5299, 5312, 5314, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5534, 5543–5544, 5553–5554, 5556, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6876, 6883–6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 27 | 854 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 597, 605, 609, 612, 617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 793, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 866, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1641, 1668, 1678–1680, 1683, 1692, 1694, 1696, 1698–1699, 1704, 1737, 1740–1741, 1745–1748, 1757, 1761, 1763, 1770, 1777, 1780–1781, 1789, 1803, 1807–1809, 1812–1816, 1823, 1826, 1854, 1858–1859, 1867–1868, 1871, 1873, 1875–1877, 1881, 1884–1885, 1890–1892, 1894, 1929–1932, 2007, 2011–2014, 2040–2041, 2049–2058, 2083, 2085, 2089–2090, 2092, 2101, 2104, 2106, 2153, 2157, 2165–2166, 2174, 2182, 2184, 2189, 2193–2194, 2200, 2203–2205, 2226, 2235, 2239, 2251, 2253–2254, 2268–2274, 2276, 2281, 2284, 2295, 2314, 2318, 2325–2326, 2331, 2341, 2346–2347, 2350, 2359, 2376, 2388, 2405, 2408, 2411–2412, 2422, 2425, 2428–2430, 2439–2440, 2738, 2741, 2743, 2745, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2809, 2838–2840, 2842, 2847, 2861, 2864–2865, 2889, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2939, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3114–3115, 3120, 3133, 3152, 3156, 3161–3162, 3174, 3181, 3209–3212, 3246, 3251, 3253, 3303–3306, 3309, 3316–3318, 3321, 3325–3326, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3509, 3513, 3521, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 3880, 3889, 3891–3892, 3966, 3981, 4001, 4021–4022, 4032, 4034, 4038–4039, 4041–4043, 4048, 4052, 4054, 4058–4061, 4066–4067, 4074–4076, 4082–4088, 4101, 4103–4105, 4112–4113, 4118, 4129, 4133, 4135–4136, 4142–4144, 4148, 4154, 4161–4162, 4165, 4167, 4169, 4172–4173, 4177, 4182–4183, 4186–4189, 4191–4192, 4194, 4200–4205, 4212, 4218, 4227–4228, 4268, 4270, 4275, 4277, 4286, 4292, 4297–4299, 4304, 4306, 4309, 4313, 4408, 4415, 4417, 4423–4425, 4428–4430, 4450, 4454, 4463, 4470, 4476, 4487, 4490, 4498, 4500, 4525–4526, 4541, 4544, 4546, 4548–4549, 4555, 4558–4559, 4561, 4565, 4567–4569, 4579–4581, 4594, 4608, 4611, 4645–4646, 4648, 4655–4657, 4660–4661, 4672, 4674, 4687, 4691, 4734–4736, 4738, 4747, 4765, 4767–4770, 4786, 4790–4791, 4802, 4804, 4810, 4812, 4817, 4819, 4866, 4895–4897, 4904, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5095–5096, 5101, 5104, 5108, 5128, 5131–5132, 5134, 5147, 5164–5165, 5178, 5188, 5204–5205, 5231–5232, 5235, 5240, 5255, 5259, 5263, 5269, 5276, 5282, 5287–5288, 5293, 5299, 5312, 5314, 5341–5342, 5345, 5348, 5353–5354, 5369–5370, 5375, 5384–5385, 5391, 5394, 5405, 5407, 5409, 5412, 5416–5417, 5419–5420, 5433–5434, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5483–5484, 5487, 5489, 5495–5496, 5500, 5503–5506, 5510–5511, 5513–5515, 5517, 5526, 5534, 5543, 5553, 5556, 5561, 5567–5569, 5572, 5574, 5579–5580, 5586–5587, 5594–5596, 5604, 5607–5608, 5610, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5795, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6845, 6847–6849, 6856, 6870–6876, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 28 | 689 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 600, 605, 609, 612, 617, 695, 697–699, 708–709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1668, 1670, 1672–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1770, 1777, 1780–1781, 1813–1816, 1820, 1823–1824, 1826, 1838, 1867, 1879, 1881, 1884–1885, 1890, 1929–1932, 1950, 1954–1955, 2011, 2040–2041, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2165, 2174, 2184, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2280–2281, 2283, 2295, 2304, 2314, 2338, 2346–2347, 2350, 2360, 2376, 2388, 2405, 2411, 2423, 2428, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2645–2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2668–2669, 2676, 2678, 2685–2687, 2692, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2718–2720, 2726, 2730, 2736–2738, 2741, 2743, 2749, 2838, 2847, 2861, 2864, 2889–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2939, 2967–2969, 3114, 3156, 3303–3304, 3306, 3316, 3350, 3366, 3370, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3868, 3879–3880, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016–4017, 4019, 4021–4022, 4032, 4034, 4042, 4052, 4060–4061, 4082–4088, 4103–4105, 4112, 4135–4136, 4143, 4148, 4154, 4169, 4177, 4182–4183, 4186–4187, 4192, 4194, 4200, 4268, 4277, 4297–4299, 4304, 4306, 4309, 4313, 4415, 4428–4430, 4450, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4544, 4546, 4548–4549, 4561, 4567, 4569, 4594, 4608, 4611, 4645–4646, 4649, 4652, 4655–4657, 4661, 4674, 4687, 4689, 4691, 4734, 4736, 4756, 4758, 4767–4769, 4780, 4786, 4790, 4805–4806, 4817, 4895–4897, 4910–4917, 4983, 4985, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016, 5081, 5084–5085, 5088, 5095–5096, 5101, 5137, 5151, 5164–5165, 5171, 5178, 5186, 5204–5205, 5228, 5231–5232, 5234–5235, 5240, 5255, 5259, 5276, 5279, 5312, 5341–5342, 5353, 5370, 5375, 5385, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5484, 5505–5506, 5510–5511, 5514–5515, 5526, 5543–5544, 5551, 5553–5554, 5567–5569, 5572, 5574, 5587–5588, 5594, 5610, 5619, 5621, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883–6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 29 | 709 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 600, 605, 609, 612, 617, 695, 697–699, 708, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1668, 1670, 1672–1674, 1676–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1770, 1777, 1780–1781, 1813–1816, 1820, 1823–1824, 1826, 1838, 1867, 1879, 1881, 1884–1885, 1890, 1929–1932, 1948, 1950, 1954–1955, 2011, 2015, 2023, 2030, 2038, 2040–2041, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2165, 2174, 2184, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2280–2281, 2295, 2304, 2314, 2346–2347, 2350, 2360, 2376, 2388, 2393, 2405, 2411, 2423, 2428, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2676, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2738, 2741, 2743, 2749, 2838, 2847, 2861, 2864, 2889–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3114, 3131, 3149, 3154, 3156, 3303–3304, 3306, 3316, 3350, 3366, 3370, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3868, 3879–3880, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4042, 4052, 4060–4061, 4082–4088, 4103–4105, 4112, 4135–4136, 4143, 4148, 4154, 4169, 4177, 4182–4183, 4186–4187, 4192, 4194–4197, 4200, 4268, 4277, 4297–4299, 4304, 4306, 4309, 4313, 4415, 4428–4430, 4450, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4544, 4546, 4548–4549, 4561, 4563, 4567, 4594, 4608, 4611, 4645–4646, 4649, 4652, 4655–4657, 4661, 4674, 4687, 4689, 4691, 4730, 4734, 4736, 4756, 4758, 4766–4769, 4780, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4895–4897, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5137–5138, 5143, 5151, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5276, 5279, 5312, 5317, 5341–5342, 5353, 5370, 5375, 5385, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5484, 5505–5506, 5510–5511, 5514–5515, 5526, 5531–5532, 5543–5544, 5553–5554, 5559, 5567–5569, 5572, 5574, 5587, 5594, 5610, 5619, 5621, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883–6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 30 | 719 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 600, 605, 609, 612, 617, 695, 697–699, 708, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1629, 1668, 1670, 1672–1674, 1676–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1770, 1777, 1780–1781, 1813–1816, 1820, 1823–1824, 1826, 1838, 1867, 1879, 1881, 1884–1885, 1890, 1929–1932, 1948, 1950, 1954–1955, 2011, 2038, 2040–2041, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2165, 2174, 2184, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2280–2281, 2283, 2295, 2304, 2314, 2338, 2346–2347, 2350, 2360, 2376, 2388, 2405, 2411, 2423, 2428, 2439–2440, 2514, 2516, 2541, 2551, 2575, 2578, 2582, 2585, 2589, 2596, 2599, 2608, 2611–2612, 2624, 2626–2628, 2632, 2641–2643, 2646, 2648–2649, 2653, 2656–2657, 2659, 2661, 2668–2669, 2676, 2678, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2719–2720, 2726, 2730, 2736–2738, 2741, 2743, 2749, 2838, 2847, 2861, 2864, 2889–2891, 2895, 2897, 2904–2906, 2914–2915, 2919–2921, 2926–2927, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3114, 3131, 3135, 3149, 3156, 3303–3304, 3306, 3316, 3350, 3366, 3370, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3868, 3879–3880, 3966–3969, 3972–3973, 3977–3981, 3983, 4001, 4006, 4009, 4012–4014, 4016, 4019, 4021–4022, 4024, 4027, 4031–4032, 4034, 4042, 4052, 4060–4061, 4082–4088, 4103–4105, 4112, 4135–4136, 4143, 4148, 4154, 4169, 4177, 4182–4183, 4186–4187, 4192, 4194–4197, 4200, 4268, 4277, 4297–4299, 4304, 4306, 4309, 4313, 4415, 4428–4430, 4450, 4487, 4490, 4498, 4500, 4519, 4525–4526, 4544, 4546, 4548–4549, 4561, 4563, 4567, 4594, 4608, 4611, 4645–4646, 4649, 4652, 4655–4657, 4661, 4674, 4687, 4689, 4691, 4730, 4734, 4736, 4756, 4758, 4766–4769, 4780, 4783, 4785–4786, 4790, 4805–4806, 4817, 4826–4832, 4862, 4871, 4895–4897, 4910–4917, 4983, 4985, 4989–4990, 4992–4993, 4998–4999, 5011–5014, 5016–5018, 5024, 5077, 5081, 5084–5085, 5088, 5095–5096, 5101, 5137–5138, 5143, 5151, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5234–5235, 5240, 5252, 5255, 5259, 5276, 5279–5280, 5312, 5317, 5341–5342, 5353, 5370, 5375, 5385, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5438, 5445, 5455, 5459, 5461, 5470, 5472, 5475, 5480, 5484, 5505–5506, 5510–5511, 5514–5515, 5526, 5531–5532, 5543–5544, 5553–5554, 5559, 5567–5569, 5572, 5574, 5587–5588, 5594, 5610, 5619, 5621, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6334, 6336, 6340, 6343, 6375, 6406, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6604–6605, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883–6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 31 | 544 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 605, 609, 612, 617, 695, 697–698, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1549–1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1675, 1678–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1777, 1780, 1813–1816, 1820, 1823, 1879, 1881, 1884–1885, 1890, 1929–1932, 1948, 1950, 1954–1955, 2011, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2174, 2184, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388–2389, 2393, 2405, 2411, 2423, 2428, 2439–2440, 2641, 2645, 2648, 2738, 2741, 2743, 2838, 2847, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4006, 4009, 4012, 4016, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4052, 4060–4061, 4082–4088, 4104–4105, 4154, 4169, 4182–4183, 4187, 4192, 4194–4197, 4268, 4277, 4297–4299, 4304, 4313, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4567, 4569, 4594, 4645–4646, 4657, 4661, 4674, 4687, 4691, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4897, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5084–5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5228, 5231–5232, 5240, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5484, 5505–5506, 5510–5511, 5514–5515, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 32 | 531 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 605, 609, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1678–1680, 1683, 1704, 1737, 1741, 1745, 1748, 1757, 1761, 1777, 1780, 1813–1816, 1820, 1823, 1879, 1881, 1884–1885, 1890, 1929–1932, 1948, 1950, 1954–1955, 2011, 2019, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2174, 2184, 2187, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388, 2405, 2411, 2423, 2428, 2439–2440, 2627, 2649, 2662, 2738, 2741, 2743, 2838, 2847, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3107–3108, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3398–3399, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4006, 4009, 4012, 4016, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4052, 4060–4061, 4082–4088, 4104–4105, 4154, 4169, 4182–4183, 4187, 4192, 4194–4197, 4268, 4277, 4297–4299, 4304, 4313, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4567, 4594, 4645–4646, 4657, 4661, 4674, 4687, 4691, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4897, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5084–5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5240, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5484, 5505–5506, 5510–5511, 5514–5515, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 33 | 546 | 1, 225–226, 228, 230, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 514, 540–541, 567, 571, 612, 617, 695, 697–699, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1551, 1562–1563, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1668, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1763, 1777, 1780–1781, 1813–1816, 1823, 1867, 1879, 1881, 1884–1885, 1890, 1929–1932, 1948, 2011, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2165, 2174, 2184, 2189, 2204, 2239, 2251, 2253–2254, 2268, 2271–2274, 2276, 2295, 2304, 2314, 2318, 2341, 2346–2347, 2350, 2376, 2388, 2393, 2405, 2411, 2428, 2439–2440, 2738, 2741, 2838, 2847, 2861, 2864, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3156, 3303–3304, 3306, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3524, 3528, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031–4032, 4034, 4042, 4052, 4060–4061, 4082–4088, 4104–4105, 4154, 4169, 4177, 4182–4183, 4192, 4194–4197, 4200, 4268, 4277, 4297–4299, 4304, 4313, 4428–4430, 4450, 4490, 4500, 4525, 4544, 4546, 4548–4549, 4563, 4594, 4608, 4611, 4645–4646, 4655, 4657, 4661, 4674, 4687, 4691, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4895–4897, 4910–4917, 4989–4990, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5085, 5088, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5235, 5240, 5252, 5259, 5312, 5317, 5341–5342, 5353, 5370, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5438, 5445, 5455, 5459, 5461, 5472, 5475, 5484, 5505–5506, 5510–5511, 5515, 5526, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5610, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801–6802, 6807, 6822, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 34 | 438 | 1, 225–226, 228, 230, 233–239, 242, 280, 282–283, 285, 287, 447–448, 450–451, 454, 484, 514, 567, 571, 617, 698, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 819, 826, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1144–1146, 1150–1151, 1153, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1685–1686, 1704–1705, 2738–2741, 2743, 2866, 2869, 2871–2873, 2882, 2884–2887, 2889, 2893, 2965, 3118, 3142, 3303–3304, 3331, 3341, 3575–3577, 3579–3583, 3585, 3588–3592, 3596, 3598–3602, 3607, 3609, 3611, 3615, 3627, 3635–3638, 3645–3647, 3650–3652, 3655–3657, 3660–3662, 3665–3667, 3670–3672, 3675, 3679–3690, 3716–3727, 3753–3764, 3790, 3792–3793, 3796, 3798–3800, 3802, 3809, 3812, 3831, 3841, 3843, 3865, 3880, 4268, 4318, 4321, 4324, 4326–4328, 4335–4336, 4339–4341, 4347, 4350, 4353–4356, 4358, 4361, 4367–4369, 4377, 4381–4382, 4384–4385, 4387–4389, 4391–4392, 4394, 4396–4399, 4403–4404, 4440, 4447–4448, 4450, 4453, 4513–4514, 4583, 4594, 4638, 4644, 4647, 4687, 4724, 4732, 4796, 4821, 4897, 4910–4917, 4928–4946, 4996, 4998–4999, 5027, 5081, 5085, 5095, 5103, 5119, 5178, 5197, 5204–5205, 5272, 5382–5383, 5445, 5451, 5475, 5556, 5569, 5574, 5583, 5613, 5619–5620, 5631, 5707, 5739, 5744–5745, 5795, 5930, 5981, 5983, 6012, 6032, 6035, 6070–6071, 6076–6077, 6085, 6087, 6089, 6091, 6095, 6117, 6119, 6124, 6130, 6259, 6334, 6343, 6375, 6597, 6666–6667, 6723–6724, 6727, 6781–6782, 6794, 6801, 6807, 6822–6823, 6827, 6839–6840, 6842–6843, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945, 6956 |
| 35 | 364 | 1, 225–226, 228, 230, 233–239, 242, 280, 282–283, 285, 287, 448, 450–451, 454, 484, 540, 567, 571, 595–597, 599–600, 605, 607, 609, 615–617, 698–699, 708, 718, 721, 726, 729, 732, 735, 738, 800, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1670, 1672–1673, 1676, 1704, 1737, 2551, 2575–2576, 2578, 2611–2612, 2624, 2626–2628, 2632, 2639–2643, 2646–2649, 2653, 2656–2657, 2659, 2661, 2665, 2668–2669, 2673, 2675–2676, 2678, 2680, 2684–2688, 2694–2697, 2700–2701, 2703–2704, 2706–2707, 2709–2710, 2713–2715, 2717–2719, 2722, 2725–2726, 2728–2730, 2738, 2741, 2746–2749, 2838, 2847, 2861, 2889, 3114, 3303–3304, 3812, 3868, 3879–3880, 3966–3969, 3971–3975, 3977–3981, 3983, 4006, 4009, 4012–4014, 4016, 4018–4019, 4021–4022, 4042, 4052, 4154, 4169, 4182, 4187, 4192, 4268, 4277, 4297–4299, 4304, 4313, 4450, 4487, 4519, 4544, 4546, 4548, 4574, 4656, 4687, 4691, 4753–4756, 4780, 4790, 4897, 4910–4917, 4998, 5012, 5016, 5085, 5095–5096, 5101, 5126, 5151–5152, 5194, 5196, 5205, 5232, 5234, 5240, 5255, 5279, 5370, 5433, 5444, 5455, 5470, 5472, 5475, 5484, 5515, 5543–5544, 5572, 5587–5588, 5619, 5621, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6599–6601, 6606, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6807, 6822–6823, 6827, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883–6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6945 |
| 36 | 622 | 1, 225–226, 228, 230, 233–235, 237–239, 242, 280, 282–283, 285, 287, 447–448, 450–451, 454, 484, 514, 538, 567, 571, 597, 605, 609, 612, 617, 695, 697–700, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 815–817, 819, 826–828, 830–831, 836, 838, 842, 844–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1543, 1549–1550, 1559, 1562–1563, 1568, 1578, 1584, 1586–1593, 1596–1599, 1605–1606, 1614, 1617–1618, 1623, 1629, 1631–1632, 1639–1641, 1643, 1655, 1661–1662, 1665, 1668, 1689, 1704–1705, 1723, 1726, 1737, 1741, 1745, 1770, 1777, 1789, 1791, 1807–1808, 1812, 1880, 1885, 1893, 1950, 2057, 2153, 2184, 2239, 2253, 2271–2272, 2311, 2314, 2388, 2411, 2443, 2445, 2455–2456, 2464–2468, 2477, 2481, 2484, 2486, 2488, 2490, 2495, 2497, 2501–2502, 2510, 2546–2547, 2554, 2571, 2738–2739, 2741, 2743, 2838, 2847, 2861, 2864–2865, 2888–2891, 2929, 2967–2969, 3104, 3109–3110, 3118, 3121–3122, 3134, 3142, 3144, 3156, 3158, 3180–3182, 3189, 3200, 3206, 3209–3219, 3231–3233, 3240, 3251–3253, 3303–3304, 3306, 3336, 3339, 3341, 3344, 3347, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3539, 3542, 3545, 3568, 3570–3571, 3574, 3812, 3832–3834, 3836–3837, 3839, 3841, 3843, 3849, 3852, 3865–3867, 3880, 3895–3896, 3899, 3909, 3913, 3915, 3927–3929, 3931, 3937, 3945, 3950, 3954–3955, 3960–3961, 4032, 4042, 4052, 4064, 4154, 4169, 4177, 4182, 4187, 4194, 4200, 4268, 4277, 4297–4299, 4313, 4407, 4423, 4425, 4429–4431, 4435, 4449–4450, 4500–4501, 4506, 4511, 4514, 4549, 4567–4570, 4572, 4598, 4608, 4611, 4625, 4634, 4636, 4638, 4640–4641, 4647, 4654–4655, 4657, 4661, 4668–4669, 4687, 4691, 4727, 4733–4734, 4739–4741, 4793, 4795, 4797–4798, 4800, 4802, 4812, 4816–4817, 4819–4821, 4825, 4844–4850, 4895–4897, 4907, 4910–4917, 4928–4946, 4989–4990, 4998–4999, 5078–5079, 5081, 5085, 5087–5089, 5095–5096, 5101, 5109, 5119, 5164–5165, 5171, 5178, 5186, 5200, 5204–5205, 5212, 5217, 5235, 5239–5240, 5259, 5267, 5272, 5277, 5307, 5321, 5327–5328, 5330, 5341, 5352–5353, 5370, 5376, 5379, 5391, 5394, 5405, 5417, 5419, 5426, 5433, 5445, 5451, 5459, 5461, 5465, 5475, 5484, 5505–5506, 5510–5511, 5513, 5515, 5526, 5543, 5553, 5556, 5569, 5574, 5577, 5582, 5584, 5591, 5597, 5604, 5607–5608, 5610, 5619–5620, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6032, 6035, 6063, 6071, 6076–6078, 6084–6085, 6088–6089, 6091, 6095, 6101, 6106, 6117, 6119, 6124, 6130, 6259, 6311, 6334, 6336, 6340, 6343, 6375, 6406, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801, 6807, 6822, 6827, 6839–6840, 6843–6844, 6870–6876, 6883, 6885, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945, 6950 |
| 37 | 366 | 1, 225–226, 228, 230, 233–235, 237–239, 242, 280, 282–283, 285, 287, 447–448, 450–451, 454, 484, 514, 567, 571, 605, 609, 617, 695, 709, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810, 812–813, 819, 826, 830–831, 838, 842, 844–845, 847–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1234, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1596–1599, 1605–1606, 1614, 1617–1618, 1623, 1665, 1706, 1712, 1717, 1720, 1745, 1770, 2057, 2153, 2184, 2239, 2253, 2314, 2388, 2411, 2546, 2893, 3118, 3255–3256, 3259–3261, 3268, 3274–3275, 3282, 3284, 3286–3288, 3297–3298, 3302, 3331, 3339, 3341, 3350, 3366, 3396, 3437–3455, 3534–3535, 3575–3577, 3579–3585, 3589–3592, 3596, 3602, 3607, 3609, 3611, 3615, 3623, 3627, 3635–3638, 3645–3647, 3650–3652, 3655–3657, 3660–3662, 3665–3667, 3670–3672, 3675, 3679–3690, 3716–3727, 3753–3764, 3790, 3792–3793, 3798–3800, 3802–3803, 3809, 3831, 3841, 3867, 3900, 3916, 3926–3927, 3929, 4399, 4440, 4447, 4583, 4638, 4644, 4647, 4724, 5027, 5087, 5103, 5197, 5378, 5399, 5553, 5577, 5583, 5613, 5707, 5739, 5744–5745, 5756–5759, 5762–5763, 5795, 5930, 5983, 6012, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6343, 6375, 6597, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6801, 6807, 6823, 6827, 6839, 6843, 6870–6876, 6883, 6885, 6890, 6893–6894, 6900, 6902, 6906, 6908, 6911, 6922, 6933, 6945 |
| 38 | 375 | 1, 225–226, 228, 230, 233–235, 237–239, 242, 280, 282–283, 285, 287, 448, 450–451, 454, 484, 540, 567, 571, 596–597, 599–600, 605, 607, 609, 617, 699, 708–709, 718, 721, 726, 729, 732, 735, 738, 797–800, 812–813, 819, 830–831, 838, 842, 844–845, 847–851, 858–859, 863, 866, 882, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1670, 1672–1673, 1675–1676, 1704, 1737, 2551, 2575, 2578, 2610–2612, 2622, 2624, 2626–2628, 2632, 2639–2643, 2645–2649, 2653, 2656–2657, 2659, 2661, 2663, 2665, 2668–2669, 2672, 2676, 2678, 2682, 2685–2688, 2692, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714, 2718–2719, 2722, 2725–2726, 2728, 2730–2731, 2738, 2741, 2749, 2838, 2847, 2861, 2889, 3114, 3303–3304, 3812, 3868, 3879–3880, 3966–3969, 3972–3974, 3977–3981, 3983, 4006, 4009, 4012–4014, 4016–4019, 4021–4022, 4042, 4052, 4154, 4169, 4182, 4187, 4192, 4268, 4277, 4297–4299, 4304, 4313, 4450, 4487, 4519, 4544, 4546, 4548, 4567, 4569, 4656, 4687, 4691, 4753–4756, 4780, 4790, 4819, 4897, 4910–4917, 4998, 5012, 5016, 5085, 5095–5096, 5101, 5119, 5126, 5151–5152, 5194, 5196, 5205, 5228, 5232, 5234, 5240, 5255, 5279, 5370, 5433, 5455, 5470, 5472, 5475, 5484, 5505, 5515, 5543–5544, 5556, 5572, 5587–5588, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6071, 6076–6077, 6085, 6089, 6095, 6117, 6119, 6124, 6130, 6259, 6343, 6375, 6597, 6599, 6601, 6606, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6807, 6822–6823, 6827, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883–6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6945 |
| 39 | 138 | 1, 225–226, 228, 230, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 738, 798–799, 815–817, 827–828, 836, 838, 846–851, 884, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1543, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 5707, 5739, 5795, 6076–6077, 6088, 6106, 6117, 6124, 6343, 6375, 6666–6667, 6723–6724, 6727, 6794, 6807, 6827, 6839, 6843, 6870–6873, 6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6945, 6950 |
| 40 | 441 | 1, 225–226, 228, 230, 234–236, 238, 242, 280, 282–283, 285, 287, 447–448, 450–451, 454–455, 484, 540, 567, 571, 695, 698–699, 709, 718, 721, 729, 732, 735, 738, 793, 797–800, 803, 810, 819, 826, 830, 836, 838, 842, 844, 846, 848–851, 853, 858–859, 863, 866, 882, 1035, 1043, 1051–1052, 1054, 1063–1064, 1136–1142, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1641, 1650, 1655, 1704, 2556–2557, 2560, 2562–2563, 2570–2571, 2738, 2741, 2743, 2750, 2752, 2757, 2760, 2778, 2780, 2783, 2786–2787, 2793, 2800, 2802–2803, 2838–2840, 2842, 2847, 2861, 2889, 2967, 2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3114–3115, 3152, 3303–3304, 3309–3310, 3317–3319, 3321, 3325–3326, 3348, 3812, 3880, 3886, 4034, 4038–4039, 4041–4043, 4048, 4054, 4059, 4061, 4066–4067, 4075–4076, 4082–4088, 4101, 4104–4105, 4113, 4129, 4133, 4142–4144, 4154, 4161–4162, 4165, 4169, 4172–4173, 4182, 4186, 4188–4189, 4191, 4194, 4218, 4224, 4227–4228, 4268, 4277, 4286, 4292, 4297–4299, 4304, 4313, 4408, 4415, 4417, 4423–4425, 4428, 4450, 4463, 4470, 4476, 4541, 4544, 4546, 4548–4549, 4555, 4558, 4561, 4656, 4661, 4686–4687, 4691, 4734–4736, 4738, 4747, 4765, 4790, 4792, 4810, 4812, 4817, 4865–4866, 4897, 4904, 4910–4917, 4998–4999, 5011–5014, 5016, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5095, 5104, 5108, 5134, 5147, 5188, 5204–5205, 5232, 5240, 5244, 5255, 5263, 5276, 5282–5283, 5287–5288, 5293, 5342, 5348, 5354, 5357, 5369, 5391, 5407, 5412, 5416, 5433–5434, 5445, 5455, 5470, 5472, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5505, 5517, 5543, 5556, 5569, 5574, 5579–5580, 5586–5587, 5595, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5930, 5981, 5983, 6012–6013, 6071, 6076, 6117, 6130, 6259, 6311, 6375, 6431–6432, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6781–6782, 6794, 6801, 6807, 6823, 6827, 6843–6845, 6847–6849, 6856, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6939–6941, 6943, 6945 |
| 41 | 431 | 1, 225–226, 228, 230, 234–236, 238, 243, 280, 283, 285, 447–448, 450–451, 454–455, 484, 514, 567, 571, 617, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 798–800, 803, 810, 826, 838, 848–851, 853, 863, 866, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1692, 1694, 1696, 1698–1699, 1704, 1737, 1745, 1820, 1950, 2095, 2153, 2208, 2210–2211, 2216, 2239, 2271–2272, 2279, 2314, 2411, 2420–2421, 2428, 2433, 2439, 2738, 2741, 2757, 2760, 2778, 2783, 2786, 2793, 2800, 2802, 2806, 2838–2839, 2847, 2861, 2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3060, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3152, 3303–3304, 3309, 3317–3318, 3321, 3325–3326, 3347, 3350, 3366, 3368, 3370, 3378, 3386, 3388, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3513, 3521, 3528, 3531, 3534–3535, 3539, 3542, 3565–3566, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3862, 3865–3866, 4039, 4041–4042, 4054, 4067, 4075–4076, 4101, 4113, 4118, 4142, 4161–4162, 4165, 4172–4173, 4182, 4188–4189, 4191, 4194, 4268, 4297–4299, 4313, 4408, 4415, 4417, 4423–4424, 4428, 4450, 4463, 4470, 4476, 4541, 4549, 4555, 4558–4559, 4565, 4656–4657, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4810, 4812, 4817, 4866, 4897–4898, 4900, 4904, 4998–4999, 5013, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5104, 5108, 5147, 5188, 5204–5205, 5240, 5244, 5263, 5287, 5313, 5315, 5331, 5342, 5345, 5348, 5369, 5407, 5412, 5416, 5433–5434, 5445, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5503–5504, 5515, 5517, 5543, 5553, 5569, 5574, 5579–5580, 5586, 5595, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5822, 5930, 5981, 5983, 6012–6013, 6071, 6076, 6117, 6130, 6259, 6311, 6343, 6375, 6587, 6589, 6592, 6597, 6663, 6666–6667, 6780–6782, 6794, 6801–6802, 6804, 6807, 6827, 6837, 6840, 6843–6845, 6847, 6859, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6943, 6945 |
| 42 | 359 | 1, 225–226, 228, 230, 234–236, 238, 280, 282–283, 285, 287, 448, 450–451, 454, 456, 484, 514, 540, 567, 571, 597, 612, 617, 695, 697–699, 718, 721, 726, 729, 732, 735, 738, 797–800, 816–817, 819, 827, 838, 842, 848–851, 858–859, 863, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1629, 1668, 1704, 1723, 1737, 1741, 1745, 1757, 1763, 1777, 1781, 1813, 1815–1816, 1867, 1884–1885, 1890, 1933, 1950, 2011, 2057, 2153, 2165, 2184, 2189, 2204, 2211, 2239, 2251, 2253–2254, 2271–2273, 2276, 2314, 2318, 2341, 2347, 2388, 2411, 2428, 2439, 2738, 2741, 2838, 2847, 2861, 2864–2865, 2888–2889, 3153, 3156, 3303–3304, 3306, 3336, 3347, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3812, 3841, 3880, 4032, 4042, 4052, 4154, 4169, 4177, 4182, 4200, 4268, 4277, 4297–4299, 4313, 4429–4430, 4449–4450, 4490, 4500, 4594, 4608, 4611, 4655, 4687, 4691, 4802, 4895–4897, 4910–4917, 4989–4990, 4998–4999, 5079, 5081, 5085, 5088, 5095–5096, 5101, 5164, 5178, 5205, 5235, 5240, 5259, 5321, 5327, 5353, 5370, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5459, 5461, 5475, 5484, 5505–5506, 5510–5511, 5515, 5526, 5543, 5553, 5591, 5597, 5604, 5608–5610, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6666–6667, 6780–6782, 6794, 6802, 6807, 6822, 6827, 6837, 6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 43 | 339 | 1, 225–226, 228, 230, 234–236, 238, 280, 282–283, 285, 287, 448, 450–451, 454, 456, 484, 514, 540, 567, 571, 612, 617, 695, 697–699, 718, 721, 726, 729, 732, 735, 738, 797–800, 816–817, 819, 827, 838, 842, 848–851, 858–859, 863, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1668, 1704, 1737, 1741, 1745, 1757, 1763, 1777, 1781, 1813, 1815–1816, 1867, 1884–1885, 1890, 1950, 2011, 2057, 2153, 2165, 2184, 2189, 2204, 2239, 2251, 2253–2254, 2271–2273, 2276, 2314, 2318, 2341, 2347, 2388, 2411, 2428, 2439, 2738, 2741, 2838, 2847, 2861, 2864, 2889, 3156, 3303–3304, 3306, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3812, 3841, 3880, 4032, 4042, 4052, 4154, 4169, 4177, 4182, 4200, 4268, 4277, 4297–4299, 4313, 4429–4430, 4450, 4490, 4500, 4594, 4608, 4611, 4655, 4687, 4691, 4895–4897, 4910–4917, 4989–4990, 4998–4999, 5081, 5085, 5088, 5095–5096, 5101, 5164, 5178, 5205, 5235, 5240, 5259, 5353, 5370, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5459, 5461, 5475, 5484, 5505–5506, 5510–5511, 5515, 5526, 5543, 5553, 5610, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6666–6667, 6780–6782, 6794, 6802, 6807, 6822, 6827, 6837, 6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 44 | 337 | 1, 225–226, 228, 230, 234–236, 238, 280, 282–283, 285, 287, 448, 450–451, 454, 456, 484, 514, 540, 567, 571, 612, 617, 695, 697–699, 718, 721, 726, 729, 732, 735, 738, 797–800, 816–817, 819, 827, 838, 842, 848–851, 858–859, 863, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1537, 1539–1542, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1668, 1704, 1741, 1745, 1757, 1763, 1777, 1781, 1813, 1815–1816, 1867, 1884–1885, 1890, 2011, 2057, 2153, 2165, 2184, 2189, 2204, 2239, 2251, 2253–2254, 2271–2273, 2276, 2314, 2318, 2341, 2347, 2388, 2411, 2428, 2439, 2738, 2741, 2838, 2847, 2861, 2864, 2889, 3156, 3303–3304, 3306, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3812, 3841, 3880, 4032, 4042, 4052, 4154, 4169, 4177, 4182, 4200, 4268, 4277, 4297–4299, 4313, 4429–4430, 4450, 4490, 4500, 4594, 4608, 4611, 4655, 4687, 4691, 4895–4897, 4910–4917, 4989–4990, 4998–4999, 5081, 5085, 5088, 5095–5096, 5101, 5164, 5178, 5205, 5235, 5240, 5259, 5353, 5370, 5391, 5394, 5405, 5409, 5417, 5419, 5433, 5459, 5461, 5475, 5484, 5505–5506, 5510–5511, 5515, 5526, 5543, 5553, 5610, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6666–6667, 6780–6782, 6794, 6802, 6807, 6822, 6827, 6837, 6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6943, 6945 |
| 45 | 312 | 1, 225–226, 228, 230, 234–236, 238, 280, 282–283, 285, 287, 448, 450–451, 454, 484, 540, 567, 571, 600, 605, 609, 617, 708, 718, 721, 726, 729, 732, 735, 738, 800, 863, 866, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1670, 1672–1674, 1676, 1704, 1737, 2551, 2575, 2578, 2611–2612, 2615, 2624, 2626–2628, 2632, 2639–2643, 2646–2649, 2653, 2656–2657, 2659, 2661, 2668–2669, 2676, 2678, 2680, 2685–2687, 2694–2697, 2700–2701, 2703–2704, 2707, 2709–2710, 2714–2715, 2719, 2725–2726, 2728, 2730, 2736–2738, 2741, 2749, 2838, 2847, 2861, 2889, 3114, 3303–3304, 3812, 3868, 3879–3880, 3966–3969, 3972–3973, 3977–3981, 3983, 4006, 4009, 4012–4014, 4019, 4021–4022, 4042, 4052, 4154, 4169, 4182, 4187, 4192, 4268, 4277, 4297–4299, 4304, 4313, 4450, 4487, 4519, 4544, 4546, 4548, 4656, 4687, 4691, 4756, 4780, 4790, 4805–4806, 4897, 4910–4917, 4983, 4985, 4998, 5012, 5016, 5085, 5095–5096, 5101, 5151, 5205, 5232, 5234, 5240, 5255, 5279, 5370, 5433, 5455, 5470, 5472, 5475, 5484, 5515, 5543–5544, 5572, 5587–5588, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5981, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6599, 6601, 6666–6667, 6780–6782, 6794, 6807, 6823, 6827, 6840, 6843–6845, 6847–6849, 6856, 6870–6876, 6883–6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6939–6941, 6945 |
| 46 | 356 | 1, 225–226, 228, 230, 234–236, 238, 280, 283, 285, 447–448, 450–451, 454–455, 484, 514, 567, 571, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 798–800, 803, 810, 826, 838, 848–851, 853, 863, 866, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1704, 2211, 2216–2217, 2738, 2741, 2778, 2793, 2800, 2802, 2838–2839, 2847, 2861, 2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3152, 3303–3304, 3347, 3350, 3366, 3370, 3391, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3539, 3542, 3559, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 4039, 4041, 4075, 4101, 4161–4162, 4172–4173, 4182, 4189, 4191, 4194, 4268, 4297–4299, 4313, 4315, 4408, 4415, 4417, 4423–4424, 4428, 4450, 4463, 4470, 4476, 4549, 4555, 4558–4559, 4565, 4656–4657, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4812, 4817, 4897, 4904, 4998–4999, 5013, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5092, 5104, 5147, 5188, 5204–5205, 5240, 5263, 5342, 5345, 5348, 5369, 5407, 5433–5434, 5445, 5471, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5504, 5515, 5543, 5553, 5569, 5574, 5579–5580, 5595, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5741, 5744–5745, 5930, 5981, 5983, 6012–6013, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6587, 6589, 6592, 6597, 6666–6667, 6780–6782, 6794, 6801, 6807, 6827, 6843–6845, 6847, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6943, 6945 |
| 47 | 352 | 1, 225–226, 228, 230, 234–236, 238, 280, 283, 285, 447–448, 450–451, 454–455, 484, 514, 567, 571, 695, 697–699, 709, 718, 721, 726, 729, 732, 735, 738, 798–800, 803, 810, 826, 838, 848–851, 853, 863, 866, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1704, 2738, 2741, 2778, 2793, 2800, 2802, 2838–2839, 2847, 2861, 2889, 2967–2969, 2987–2989, 3011, 3021, 3025, 3036, 3038, 3047, 3052, 3054, 3057, 3065, 3069–3076, 3088–3089, 3096, 3099, 3102, 3115, 3152, 3303–3304, 3347, 3350, 3366, 3370, 3391, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3539, 3542, 3559, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 4039, 4041, 4075, 4101, 4161–4162, 4172–4173, 4182, 4189, 4191, 4194, 4268, 4297–4299, 4313, 4315, 4408, 4415, 4417, 4423–4424, 4428, 4450, 4463, 4470, 4476, 4549, 4555, 4558–4559, 4565, 4656–4657, 4672, 4687, 4691, 4734–4735, 4738, 4765, 4812, 4817, 4897, 4904, 4998–4999, 5013, 5029–5041, 5068–5069, 5081, 5084–5085, 5088, 5092, 5104, 5147, 5188, 5204–5205, 5240, 5263, 5342, 5345, 5348, 5369, 5407, 5433–5434, 5445, 5471, 5475, 5480, 5484, 5487, 5489, 5495–5496, 5500, 5504, 5515, 5543, 5553, 5569, 5574, 5579–5580, 5595, 5619, 5621, 5626, 5630–5631, 5707, 5739, 5744–5745, 5930, 5981, 5983, 6012–6013, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6587, 6589, 6592, 6597, 6666–6667, 6780–6782, 6794, 6801, 6807, 6827, 6843–6845, 6847, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6943, 6945 |
| 48 | 275 | 1, 225–226, 228, 230, 234–235, 238, 280, 283, 285, 448, 450–451, 454, 484, 540, 571, 596–597, 599, 607, 617, 695, 697–699, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1678–1679, 1683, 1704, 1741, 1745, 1757, 1761, 1780, 1789, 1813–1814, 1885, 2101, 2104, 2106, 2153, 2172–2173, 2182, 2184, 2239, 2251, 2271–2272, 2314, 2346, 2388, 2411, 2440, 2738, 2741, 2838, 2847, 2861, 2889, 3181, 3209–3210, 3251, 3253, 3303–3304, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3812, 3841, 3880, 3966, 3981, 4021–4022, 4042, 4052, 4154, 4169, 4182, 4187, 4192, 4268, 4277, 4297–4299, 4313, 4450, 4538–4540, 4567, 4645–4646, 4687, 4691, 4910–4917, 4992–4993, 4998, 5081, 5085, 5095–5096, 5101, 5164, 5205, 5240, 5307, 5370, 5433, 5475, 5484, 5505–5506, 5510–5511, 5514–5515, 5543, 5553, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6597, 6599, 6601, 6666–6667, 6780–6782, 6794, 6807, 6827, 6840, 6843–6844, 6848–6849, 6856, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6939–6941, 6945 |
| 49 | 203 | 1, 225–226, 228, 230, 234–235, 238, 280, 283, 285, 448, 454, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1051, 1054, 1063–1064, 1136–1142, 1277, 1285, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1704, 1741, 1745, 1884–1885, 2153, 2184, 2239, 2251, 2271–2272, 2314, 2388, 2411, 2738, 2741, 2838, 2847, 2861, 2889, 3303–3304, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3812, 3841, 3880, 4042, 4052, 4154, 4169, 4182, 4187, 4268, 4277, 4297–4299, 4313, 4450, 4567, 4687, 4691, 4910–4917, 4998, 5081, 5085, 5095–5096, 5101, 5164, 5205, 5240, 5370, 5433, 5475, 5484, 5505–5506, 5510–5511, 5514–5515, 5543, 5553, 5619, 5630–5631, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6597, 6666–6667, 6781–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6883, 6890, 6893, 6900, 6902, 6911, 6939–6941, 6945 |
| 50 | 496 | 1, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 538, 540–541, 567, 571, 605, 609, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1549–1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1641, 1650, 1655, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1769–1770, 1775, 1777, 1780, 1789, 1801, 1803, 1807–1808, 1812–1814, 1823, 1873, 1875–1877, 1879, 1881, 1885, 1929–1932, 1948, 2011, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2158, 2174, 2184, 2204, 2239, 2251, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388, 2393, 2405, 2411, 2414, 2425, 2428, 2439–2440, 2738, 2741, 2743, 2838, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4060–4061, 4082–4088, 4104–4105, 4182–4183, 4192, 4194–4197, 4268, 4304, 4313, 4423, 4425, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4645–4646, 4657, 4661, 4674, 4686–4687, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4792, 4817, 4826–4832, 4862, 4871, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5505–5506, 5510–5511, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6311, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6663, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 51 | 475 | 1, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 538, 540–541, 567, 571, 605, 609, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1277, 1285, 1289, 1390, 1506, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1549–1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1641, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1769–1770, 1777, 1780, 1789, 1807, 1812–1814, 1823, 1879, 1881, 1885, 1929–1932, 1948, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2111, 2113, 2153, 2174, 2184, 2239, 2251, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388, 2393, 2405, 2411, 2428, 2439–2440, 2738, 2741, 2743, 2838, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4060–4061, 4082–4088, 4104–4105, 4182–4183, 4192, 4194–4197, 4268, 4304, 4313, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4645–4646, 4657, 4661, 4674, 4687, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5505–5506, 5510–5511, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 52 | 471 | 1, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 540–541, 567, 571, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1769, 1777, 1780, 1813–1814, 1823, 1879, 1881, 1885, 1929–1932, 1948, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2174, 2184, 2239, 2251, 2268, 2271–2274, 2289, 2295, 2304, 2314, 2346–2347, 2349–2350, 2371, 2376, 2388–2389, 2393, 2405, 2411, 2428, 2439–2440, 2738, 2741, 2838, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4060–4061, 4082–4088, 4104–4105, 4182–4183, 4192, 4194–4197, 4268, 4304, 4313, 4408, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4645–4646, 4656–4657, 4661, 4674, 4687, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5084–5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5252, 5263, 5312, 5317, 5341–5342, 5370, 5391, 5433–5434, 5438, 5445, 5455, 5472, 5475, 5484, 5505–5506, 5510–5511, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 53 | 461 | 1, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 540–541, 567, 571, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1777, 1780, 1813–1814, 1823, 1879, 1881, 1885, 1929–1932, 1948, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2174, 2184, 2239, 2251, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388–2389, 2393, 2405, 2411, 2428, 2439–2440, 2738, 2741, 2838, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4060–4061, 4082–4088, 4104–4105, 4182–4183, 4192, 4194–4197, 4268, 4304, 4313, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4645–4646, 4657, 4661, 4674, 4687, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5505–5506, 5510–5511, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 54 | 460 | 1, 233–239, 242, 245, 280, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 540–541, 567, 571, 612, 617, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 836, 838, 842, 844–846, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1678–1680, 1683, 1704, 1741, 1745, 1748, 1757, 1761, 1777, 1780, 1813–1814, 1823, 1879, 1881, 1885, 1929–1932, 1948, 2015, 2038, 2049–2051, 2055, 2057, 2085, 2090, 2092, 2101, 2104, 2106, 2153, 2174, 2184, 2239, 2251, 2268, 2271–2274, 2295, 2304, 2314, 2346–2347, 2350, 2376, 2388, 2393, 2405, 2411, 2428, 2439–2440, 2738, 2741, 2838, 2861, 2889–2891, 2930, 2933, 2935–2941, 2943–2944, 2947–2950, 2967–2969, 3103, 3131, 3149, 3303–3304, 3316, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 3966, 3981, 4001, 4021–4022, 4024, 4027, 4031, 4034, 4042, 4060–4061, 4082–4088, 4104–4105, 4182–4183, 4192, 4194–4197, 4268, 4304, 4313, 4428, 4450, 4525, 4544, 4546, 4548–4549, 4563, 4645–4646, 4657, 4661, 4674, 4687, 4730, 4734, 4736, 4766–4769, 4783, 4785–4786, 4790, 4817, 4826–4832, 4862, 4871, 4910–4917, 4992–4993, 4998–4999, 5012, 5016–5018, 5024, 5077, 5081, 5085, 5095–5096, 5101, 5138, 5143, 5164–5165, 5171, 5178, 5186, 5204–5205, 5231–5232, 5252, 5312, 5317, 5341–5342, 5370, 5391, 5433, 5438, 5445, 5455, 5472, 5475, 5505–5506, 5510–5511, 5531–5532, 5543, 5553, 5559, 5567–5569, 5574, 5587, 5594, 5619, 5630–5631, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6587, 6589, 6592, 6597, 6599, 6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6798–6799, 6801, 6807, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6877, 6883, 6885, 6888, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6929, 6933, 6939–6941, 6943, 6945 |
| 55 | 286 | 1, 233–239, 242, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 540, 571, 595–597, 599–600, 607, 615–617, 708, 718, 721, 726, 729, 732, 735, 738, 797–800, 803, 810–813, 816–817, 819, 826–827, 830–831, 838, 842, 844–845, 848–851, 853, 858–859, 863, 882, 884, 1035, 1043, 1234, 1277, 1285, 1289, 1390, 1511–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1551, 1562, 1568, 1576, 1578, 1584, 1586–1593, 1598–1599, 1602–1606, 1614, 1618, 1623, 1670, 2514, 2516–2518, 2521, 2525, 2532, 2541, 2746–2749, 2832, 2836–2837, 2930, 2932–2934, 2936–2939, 3114, 3868–3869, 3873, 3875, 3879, 3966–3969, 3971–3973, 3975, 3977, 3979–3984, 3987, 3996, 3998, 4000, 4006–4011, 4014, 4016–4022, 4192, 4268, 4277, 4304, 4313, 4487, 4515, 4517, 4522–4523, 4525, 4544, 4546, 4548, 4561, 4615, 4667, 4674, 4764, 4786, 4790, 4819, 5012, 5016, 5231–5232, 5255, 5276, 5312, 5342, 5433, 5444, 5455, 5470, 5472, 5544, 5567, 5572, 5587, 5590, 5594, 5707, 5739, 5744–5745, 5795, 5930, 5983, 6012, 6259, 6375, 6587, 6589, 6592, 6597, 6599–6601, 6666–6667, 6723–6724, 6727, 6780–6782, 6801, 6807, 6822–6823, 6827, 6837, 6839–6840, 6843–6844, 6848–6849, 6856, 6870–6876, 6883–6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6933, 6945 |
| 56 | 112 | 1, 233–239, 242, 448, 450–451, 454, 484, 617, 695, 699, 718, 721, 729, 732, 735, 738, 882, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1531, 1533, 1535, 1584, 1591–1593, 1614, 1618, 2573, 2811–2815, 2817–2818, 2821, 2824–2827, 3330, 4487, 4721, 5137, 5183, 5187, 5307, 5311, 5523, 5566, 5707, 5739, 5744–5745, 5930, 5981, 5983, 6012, 6259, 6375, 6587, 6589, 6592, 6597, 6666–6667, 6780–6782, 6807, 6827, 6839–6840, 6843, 6845, 6847, 6870–6871, 6873–6876, 6883, 6885, 6890, 6902, 6922, 6945 |
| 57 | 93 | 1, 233–235, 237–239, 242, 285, 448, 454, 484, 571, 718, 721, 726, 729, 732, 738, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1590, 1593, 1598–1599, 1605–1606, 1614, 3106, 5707, 5739, 5744–5745, 5795, 5930, 6375, 6666–6667, 6723–6724, 6727, 6780–6782, 6807, 6827, 6839, 6843, 6870–6874, 6876, 6883, 6885, 6902, 6911, 6922, 6933, 6945 |
| 58 | 153 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 695, 698, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 884, 1035, 1043, 1277, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1549–1550, 1562–1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5795, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6723–6724, 6727, 6780–6782, 6794, 6807, 6827, 6839, 6843, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 59 | 107 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 708, 718, 721, 726, 729, 732, 738, 800, 863, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 3145, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5795, 5930, 6343, 6375, 6666–6667, 6723–6724, 6727, 6780–6782, 6807, 6827, 6839, 6843, 6870–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 60 | 107 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 732, 738, 800, 863, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5795, 5930, 6375, 6597, 6666–6667, 6723–6724, 6727, 6780–6782, 6807, 6827, 6839, 6843, 6870–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 61 | 105 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 732, 738, 800, 863, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5795, 5930, 6375, 6666–6667, 6723–6724, 6727, 6780–6782, 6807, 6827, 6839, 6843, 6870–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 62 | 103 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 732, 738, 800, 863, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5795, 5930, 6375, 6666–6667, 6723–6724, 6727, 6780, 6807, 6827, 6839, 6843, 6870–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 63 | 98 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 738, 800, 863, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5144, 5218, 5345, 5707, 5739, 5744–5745, 5795, 6375, 6666–6667, 6723–6724, 6727, 6780, 6807, 6827, 6839, 6843, 6870–6873, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 64 | 95 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 738, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 5795, 6375, 6666–6667, 6723–6724, 6727, 6780, 6807, 6827, 6839, 6843, 6870–6873, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 65 | 97 | 1, 233–235, 237–239, 242, 448, 454, 484, 514, 571, 718, 721, 726, 729, 738, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 4559, 4672, 5345, 5707, 5739, 5744–5745, 5795, 6375, 6597, 6666–6667, 6723–6724, 6727, 6780–6782, 6807, 6827, 6839, 6843, 6870–6873, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 66 | 93 | 1, 233–235, 237–239, 242, 448, 454, 571, 718, 726, 729, 732, 738, 884, 1035, 1043, 1277, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1590, 1593, 1598–1599, 1605–1606, 1614, 1618, 2972, 3824, 3828, 5707, 5739, 5795, 5930, 6071, 6130, 6375, 6597, 6666–6667, 6723–6724, 6727, 6781–6782, 6807, 6827, 6839, 6843, 6870, 6872–6874, 6876, 6883, 6885, 6902, 6911, 6922, 6933, 6945 |
| 67 | 88 | 1, 233–235, 237–239, 242, 448, 454, 571, 718, 726, 729, 732, 738, 884, 1035, 1043, 1289, 1390, 1506, 1511–1517, 1520–1524, 1526, 1530–1531, 1533, 1535, 1542, 1549–1550, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 3396, 3534–3535, 5553, 5707, 5739, 5795, 5930, 6375, 6666–6667, 6723–6724, 6727, 6807, 6827, 6839, 6843, 6870, 6872–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 68 | 192 | 1, 234–236, 238, 243, 282–283, 285, 287, 447–448, 450–451, 454–456, 484, 612, 617, 695, 698–699, 718, 721, 729, 732, 735, 738, 798–800, 803, 810, 826, 838, 848–851, 853, 863, 882, 1035, 1043, 1234, 1277, 1285, 1390, 1511–1517, 1520–1524, 1526–1527, 1531, 1533, 1535, 1567, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1668, 2864, 2961, 3156, 3306, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3520, 3528, 3531, 3534–3535, 3570, 3841, 4200, 4429–4430, 4542, 4559, 4617, 4624, 4719, 4801, 4898, 4900, 5128, 5224–5225, 5235–5236, 5313, 5315, 5331, 5333, 5335, 5353, 5427, 5526, 5553, 5583, 5585, 5707, 5739, 5744–5745, 5930, 5983, 6012, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6666–6667, 6780–6782, 6794, 6801–6802, 6804, 6807, 6822, 6827, 6837, 6840, 6843, 6859, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6908, 6911, 6922, 6927, 6945 |
| 69 | 226 | 1, 234–235, 238, 280, 283, 285, 448, 450–451, 454, 484, 540, 571, 596–597, 599, 607, 617, 699, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1530–1531, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1678–1679, 1683, 1741, 1745, 1757, 1761, 1780, 1789, 1813–1814, 1884–1885, 2101, 2104, 2106, 2153, 2172–2173, 2182, 2184, 2239, 2251, 2271–2272, 2314, 2346, 2388, 2411, 2440, 2738, 2741, 2889, 3181, 3209–3210, 3251, 3253, 3303–3304, 3350, 3366, 3396, 3419–3421, 3437–3455, 3534–3535, 3841, 3880, 3966, 3981, 4021–4022, 4192, 4268, 4450, 4538–4540, 4645–4646, 4687, 4910–4917, 4992–4993, 4998, 5081, 5085, 5095–5096, 5101, 5164, 5205, 5307, 5370, 5475, 5505–5506, 5510–5511, 5553, 5619, 5631, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6336, 6340, 6343, 6375, 6597, 6599, 6601, 6666–6667, 6780–6782, 6794, 6807, 6827, 6840, 6843–6844, 6848–6849, 6856, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6939–6941, 6945 |
| 70 | 215 | 1, 234–235, 238, 280, 283, 285, 448, 484, 567, 571, 695, 697–698, 718, 721, 726, 729, 732, 735, 738, 798–800, 836, 838, 846, 848–851, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1641, 1704, 1745, 1761, 1873, 1875–1877, 2011, 2057, 2204, 2271–2272, 2314, 2347, 2411, 2425, 2428, 2439, 2738, 2741, 2967–2969, 3303–3304, 3350, 3366, 3370, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3498, 3534–3535, 3537, 3539, 3542, 3568, 3570–3571, 3574, 3812, 3841, 3843, 3865–3866, 3880, 4194, 4423, 4425, 4450, 4549, 4657, 4734, 4817, 4910–4917, 4999, 5081, 5085, 5204–5205, 5445, 5475, 5543, 5553, 5569, 5574, 5630–5631, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6939–6941, 6945 |
| 71 | 105 | 1, 234–235, 238, 280, 283, 285, 448, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 2411, 2738, 3304, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 3880, 4910–4917, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6781–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6939–6941, 6945 |
| 72 | 45 | 1, 234–235, 238, 285, 448, 484, 718, 721, 729, 732, 738, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 1618, 4672, 5374, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6827, 6870–6871, 6873–6874, 6876, 6902, 6922, 6945 |
| 73 | 73 | 1, 234–235, 238, 448, 450–451, 454, 540, 617, 699, 718, 729, 732, 735, 1035, 1277, 1390, 1511–1517, 1523–1524, 1526–1527, 1531, 1614, 1618, 2972, 3347, 3816, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5739, 5930, 6259, 6597, 6599, 6601, 6666–6667, 6780–6782, 6807, 6827, 6840, 6843, 6848–6849, 6856, 6870, 6873–6875, 6902, 6945 |
| 74 | 68 | 1, 234–235, 238, 448, 450–451, 454, 540, 617, 699, 718, 729, 732, 735, 1035, 1277, 1390, 1511–1517, 1523–1524, 1526–1527, 1531, 1614, 3347, 3816, 3819, 3824, 3827–3828, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5739, 5930, 6259, 6597, 6599, 6601, 6666–6667, 6780, 6807, 6827, 6840, 6843, 6848–6849, 6856, 6870, 6873–6875, 6902, 6945 |
| 75 | 56 | 1, 234–235, 238, 448, 450–451, 454, 540, 617, 699, 718, 729, 1035, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 4230–4231, 4239–4241, 4245–4246, 4250, 4255, 4259, 4262, 4746, 5707, 5739, 5744–5745, 6071, 6130, 6599, 6601, 6666–6667, 6807, 6840, 6843, 6848–6849, 6856, 6870, 6873, 6945 |
| 76 | 44 | 1, 234–235, 238, 448, 450–451, 454, 540, 718, 729, 1035, 1277, 1390, 1527, 1614, 3347, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5739, 6597, 6599, 6601, 6781–6782, 6807, 6848–6849, 6856, 6870, 6873, 6945 |
| 77 | 30 | 1, 234–235, 238, 448, 450–451, 454, 540, 718, 1277, 3347, 3819, 3824, 3827–3828, 4591, 5707, 5739, 6597, 6599, 6601, 6781–6782, 6807, 6848–6849, 6856, 6870, 6945 |
| 78 | 116 | 1, 234–235, 238, 448, 454, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 1816, 1821, 2279, 2411, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4897, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 79 | 83 | 1, 234–235, 238, 448, 454, 484, 617, 695, 699, 718, 721, 729, 732, 735, 882, 1035, 1277, 1390, 1511–1517, 1523–1524, 1526–1527, 1531, 1614, 1618, 2972, 3347, 3819, 3824, 3827–3828, 4230–4231, 4234, 4238–4241, 4245–4246, 4250–4251, 4254–4255, 4259, 4262, 4265, 4591, 4746, 5707, 5739, 5744–5745, 5930, 6071, 6130, 6259, 6597, 6599, 6601, 6666–6667, 6780–6782, 6827, 6840, 6843, 6870–6871, 6873–6875, 6902, 6945 |
| 80 | 111 | 1, 234–235, 238, 448, 454, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1517, 1523–1524, 1526–1527, 1531, 1584, 1591–1593, 1614, 1618, 1623, 1745, 1815, 2217, 2253–2254, 2411, 2428, 2435, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 4559, 5144, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6843, 6870–6871, 6873–6876, 6885, 6890, 6893, 6900, 6902, 6922, 6945 |
| 81 | 101 | 1, 234–235, 238, 448, 454, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 1815, 1821, 2216–2217, 2253–2254, 2411, 2428, 2433, 2435, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 4897, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 82 | 58 | 1, 234–235, 238, 448, 454, 514, 617, 718, 729, 732, 735, 1035, 1136–1139, 1144–1147, 1150–1151, 1153, 1155, 1234, 1277, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 1728, 3137, 5707, 5739, 5744–5745, 5930, 6259, 6666–6667, 6781–6782, 6840, 6842–6843, 6870, 6873–6875, 6945 |
| 83 | 166 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 695, 698, 718, 721, 726, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1563, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1737, 1745, 1770, 1815–1816, 1820, 1908, 1950, 2150, 2184, 2211, 2253–2254, 2279, 2291, 2411, 2428, 2439, 3350, 3366, 3372, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4565, 4672, 5144, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 84 | 167 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 695, 698, 718, 721, 726, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1737, 1745, 1770, 1815, 1908, 1950, 2150, 2153, 2184, 2216, 2239, 2243, 2253–2254, 2279, 2291, 2314, 2411, 2428, 2433, 2439, 3350, 3366, 3372, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4565, 4672, 5144, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 85 | 163 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 695, 698, 718, 721, 726, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1745, 1770, 1815, 1908, 2150, 2153, 2184, 2239, 2243, 2253–2254, 2279, 2291, 2314, 2411, 2428, 2439, 3350, 3366, 3372, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4565, 4672, 5144, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 86 | 159 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 695, 698, 718, 721, 726, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1745, 1770, 1815, 2150, 2184, 2211, 2253–2254, 2279, 2291, 2411, 2428, 2439, 3350, 3366, 3372, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4565, 4672, 5144, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 87 | 137 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1770, 1815, 2150, 2184, 2211, 2253–2254, 2411, 3350, 3366, 3372, 3396, 3437–3455, 3534–3535, 3841, 4559, 4565, 4672, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 88 | 133 | 1, 234–235, 238, 448, 484, 514, 571, 605, 609, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1770, 2184, 2211, 2411, 3350, 3366, 3372, 3396, 3437–3455, 3534–3535, 3841, 4559, 4565, 4672, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 89 | 129 | 1, 234–235, 238, 448, 484, 514, 571, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1539–1542, 1562–1563, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 3350, 3364, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5226, 5553, 5707, 5739, 5741, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6945 |
| 90 | 128 | 1, 234–235, 238, 448, 484, 514, 571, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1539–1542, 1562–1563, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 3350, 3364, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5226, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6945 |
| 91 | 84 | 1, 234–235, 238, 448, 484, 514, 571, 718, 721, 729, 732, 738, 800, 863, 1035, 1043, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1539–1542, 1562–1563, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1623, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6666–6667, 6780–6782, 6807, 6827, 6870–6871, 6873–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6945 |
| 92 | 70 | 1, 234–235, 238, 448, 484, 514, 571, 718, 721, 729, 732, 738, 1035, 1043, 1390, 1511–1517, 1520–1524, 1526, 1530, 1533, 1535, 1539–1542, 1562–1563, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 3396, 3534–3535, 5553, 5707, 5739, 5930, 6375, 6666–6667, 6807, 6827, 6870–6871, 6873–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6945 |
| 93 | 63 | 1, 234–235, 238, 448, 484, 514, 571, 718, 721, 729, 738, 1035, 1043, 1390, 1511–1517, 1520–1524, 1526, 1530, 1533, 1535, 1539–1542, 1562–1563, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 5707, 5739, 6375, 6666–6667, 6807, 6827, 6870–6871, 6873, 6876, 6883, 6885, 6890, 6902, 6911, 6945 |
| 94 | 130 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1815–1816, 1950, 2211, 2239, 2245, 2253–2254, 2279, 2291, 2409, 2411, 2428, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4672, 5144, 5218, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 95 | 134 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1815–1816, 1821, 1950, 2216–2217, 2245, 2253–2254, 2279, 2291, 2409, 2411, 2428, 2433, 2435, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 96 | 130 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 1815–1816, 1821, 2216–2217, 2253–2254, 2279, 2291, 2411, 2428, 2433, 2435, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 97 | 123 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 1815–1816, 1821, 2216–2217, 2253–2254, 2279, 2411, 2428, 2433, 2435, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 4559, 5144, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 98 | 113 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 1816, 1821, 2279, 2411, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 99 | 117 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1815–1816, 1821, 1950, 2216–2217, 2245, 2253–2254, 2411, 2428, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 4559, 4672, 5218, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 100 | 100 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 5226, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 101 | 99 | 1, 234–235, 238, 448, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3531, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 102 | 95 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 2411, 3350, 3366, 3372, 3396, 3437–3455, 3534–3535, 3841, 4559, 4565, 4672, 5345, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6922, 6945 |
| 103 | 59 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 738, 800, 863, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1623, 3396, 3534, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6827, 6870–6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 104 | 55 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 738, 800, 863, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6870–6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 105 | 61 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 738, 800, 863, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 2211, 2216–2217, 2239, 2433, 2435, 3396, 3534, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780, 6807, 6827, 6870–6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 106 | 55 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 738, 800, 863, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6827, 6870–6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 107 | 53 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 732, 738, 800, 863, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780, 6807, 6827, 6870–6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 108 | 46 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 738, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1623, 4559, 4565, 4672, 5218, 5345, 5707, 5739, 5744–5745, 6375, 6780, 6807, 6827, 6870–6871, 6873, 6876, 6890, 6902, 6922, 6945 |
| 109 | 45 | 1, 234–235, 238, 448, 484, 514, 718, 721, 729, 738, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1623, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 6375, 6780, 6807, 6827, 6870–6871, 6873, 6876, 6890, 6902, 6922, 6945 |
| 110 | 137 | 1, 234–235, 238, 448, 484, 571, 605, 609, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1737, 1745, 1770, 1777, 1950, 2184, 2211–2212, 2239, 2332, 2411, 2428, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 111 | 136 | 1, 234–235, 238, 448, 484, 571, 605, 609, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1737, 1745, 1770, 1950, 2184, 2211–2212, 2239, 2332, 2411, 2428, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 112 | 129 | 1, 234–235, 238, 448, 484, 571, 605, 609, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1745, 1770, 2184, 2211, 2332, 2411, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 113 | 145 | 1, 234–235, 238, 448, 484, 571, 718, 721, 726, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 4634, 4636, 4641, 4741, 4928–4946, 5553, 5620, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 114 | 141 | 1, 234–235, 238, 448, 484, 571, 718, 721, 729, 732, 735, 738, 797–800, 816–817, 819, 827, 838, 842, 848–851, 858–859, 863, 882, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 1745, 2057, 2153, 2204, 2239, 2314, 2347, 2405, 2411, 2428, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6781–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6883, 6885, 6890, 6893, 6900, 6902, 6911, 6922, 6945 |
| 115 | 63 | 1, 234–235, 238, 448, 484, 571, 718, 721, 729, 738, 1035, 1043, 1277, 1390, 1511–1517, 1520–1524, 1526, 1530, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 5707, 5739, 6375, 6666–6667, 6807, 6827, 6870–6871, 6873, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6945 |
| 116 | 70 | 1, 234–235, 238, 448, 484, 571, 718, 721, 729, 738, 1035, 1043, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1539–1542, 1562, 1578, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 1815, 2217, 2253–2255, 2267, 2435, 5707, 5739, 6375, 6666–6667, 6807, 6827, 6870–6871, 6873, 6876, 6883, 6885, 6890, 6902, 6911, 6945 |
| 117 | 117 | 1, 234–235, 238, 448, 484, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 1815, 2211, 2253–2254, 2279, 2291, 2411, 2428, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 4559, 5144, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 118 | 117 | 1, 234–235, 238, 448, 484, 695, 698, 718, 721, 729, 732, 735, 738, 799–800, 838, 848–851, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 1815, 2217, 2253–2254, 2279, 2291, 2411, 2428, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 4559, 5144, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6666–6667, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 119 | 97 | 1, 234–235, 238, 448, 484, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 120 | 96 | 1, 234–235, 238, 448, 484, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3531, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6807, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 121 | 41 | 1, 234–235, 238, 448, 484, 718, 721, 729, 732, 738, 1035, 1390, 1511–1514, 1523–1524, 1526, 1618, 4672, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6827, 6870–6871, 6873–6874, 6876, 6902, 6922, 6945 |
| 122 | 78 | 1, 234–235, 238, 448, 571, 605, 609, 718, 726, 729, 732, 738, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1770, 1820, 2184, 2211, 5707, 5739, 5930, 6375, 6666–6667, 6780, 6807, 6827, 6870, 6872–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 123 | 83 | 1, 234–235, 238, 448, 571, 718, 726, 729, 732, 738, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1593, 1598–1599, 1605–1606, 1614, 1618, 3366, 3396, 3534, 3537, 3841, 5081, 5475, 5707, 5739, 5930, 6343, 6375, 6666–6667, 6780–6782, 6807, 6827, 6870, 6872–6874, 6876, 6883, 6885, 6890, 6902, 6911, 6922, 6933, 6945 |
| 124 | 72 | 1, 234–235, 238, 448, 571, 718, 726, 729, 732, 738, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1590, 1593, 1598–1599, 1605–1606, 1614, 2738, 2743, 3841, 5707, 5739, 5930, 6343, 6375, 6666–6667, 6807, 6827, 6870, 6872–6874, 6876, 6883, 6885, 6902, 6911, 6922, 6933, 6945 |
| 125 | 80 | 1, 234–235, 238, 448, 571, 718, 726, 729, 738, 799, 838, 848–851, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1590, 1593, 1598–1599, 1605–1606, 1614, 1618, 1623, 2738, 2743, 3841, 4559, 5707, 5739, 6343, 6375, 6666–6667, 6807, 6827, 6870, 6872–6873, 6876, 6883, 6885, 6893, 6900, 6902, 6911, 6922, 6933, 6945 |
| 126 | 69 | 1, 234–235, 238, 448, 571, 718, 726, 729, 738, 1035, 1043, 1277, 1289, 1390, 1511–1517, 1520–1524, 1526–1527, 1530, 1533, 1535, 1542, 1568, 1578, 1584, 1586–1590, 1593, 1598–1599, 1605–1606, 1614, 3841, 5081, 5475, 5707, 5739, 6343, 6375, 6666–6667, 6807, 6827, 6870, 6872–6873, 6876, 6883, 6885, 6902, 6911, 6922, 6933, 6945 |
| 127 | 26 | 1, 467–468, 484, 718, 721, 1043, 1511–1514, 1523–1524, 1526, 1618, 5707, 5739, 5744–5745, 6781–6782, 6827, 6870–6871, 6902, 6945 |
| 128 | 32 | 1, 467, 484, 718, 721, 729, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 1618, 1623, 5707, 5739, 5744–5745, 6202, 6781–6782, 6827, 6870–6871, 6873, 6902, 6945 |
| 129 | 25 | 1, 467, 484, 718, 721, 1043, 1511–1514, 1523–1524, 1526, 1618, 5707, 5739, 5744–5745, 6781–6782, 6827, 6870–6871, 6902, 6945 |
| 130 | 23 | 1, 468, 484, 718, 721, 1043, 1511–1514, 1523–1524, 1526, 5739, 5744–5745, 6781–6782, 6827, 6870–6871, 6902, 6945 |
| 131 | 99 | 1, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1816, 1950, 2411, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 132 | 97 | 1, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 1816, 2411, 2439, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 133 | 93 | 1, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3524, 3528, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 134 | 89 | 1, 484, 514, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3429, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 135 | 88 | 1, 484, 514, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 1618, 1623, 1745, 2311, 2411, 2428, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 136 | 55 | 1, 484, 514, 718, 721, 729, 732, 738, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 2211, 2217, 2239, 2253–2255, 2311, 2314, 2411, 3534–3535, 5553, 5739, 5744–5745, 5930, 6375, 6780–6782, 6827, 6870–6871, 6873–6874, 6876, 6883, 6890, 6902, 6945 |
| 137 | 98 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3514, 3534–3535, 3537, 3570, 3841, 5081, 5475, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6883, 6890, 6893, 6900, 6902, 6945 |
| 138 | 107 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1641, 1704, 1745, 2411, 2738, 2741, 3303, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3812, 3841, 4450, 4549, 5085, 5205, 5475, 5543, 5553, 5630–5631, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 139 | 93 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1704, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3812, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6597, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 140 | 92 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1704, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3812, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 141 | 92 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 142 | 92 | 1, 484, 695, 697–698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3424, 3429, 3437–3455, 3534–3535, 3570, 3841, 5081, 5475, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 143 | 91 | 1, 484, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3416, 3419–3421, 3429, 3437–3455, 3528, 3534–3535, 3570, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 144 | 87 | 1, 484, 695, 698, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3429, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 145 | 85 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1584, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6885, 6890, 6893, 6900, 6902, 6945 |
| 146 | 86 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 2211, 2217, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 147 | 86 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 3350, 3366, 3396, 3437–3455, 3514, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6883, 6890, 6893, 6900, 6902, 6945 |
| 148 | 94 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 2057, 2204, 2216, 2239, 2314, 2347, 2411, 2428, 2433, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6883, 6890, 6893, 6900, 6902, 6945 |
| 149 | 93 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 2057, 2216, 2239, 2314, 2347, 2411, 2428, 2433, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6883, 6890, 6893, 6900, 6902, 6945 |
| 150 | 85 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 2216, 2411, 2433, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 151 | 84 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 2211, 2217, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 152 | 88 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1584, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3437–3455, 3534–3535, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6885, 6890, 6893, 6900, 6902, 6945 |
| 153 | 93 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1815, 1821, 1950, 2216–2217, 2253–2254, 2411, 2428, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 154 | 86 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1950, 2239, 2311, 2411, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 155 | 84 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 1745, 1950, 2411, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 156 | 81 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1737, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 157 | 92 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 1815, 2216–2217, 2253–2254, 2411, 2428, 2433, 2435, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 158 | 83 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 1745, 2411, 2439, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 159 | 86 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3437–3455, 3534–3535, 3568, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 160 | 85 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3437–3455, 3534–3535, 3574, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6780–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 161 | 83 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3419–3421, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 162 | 81 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3437–3455, 3534–3535, 3570, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 163 | 80 | 1, 484, 718, 721, 729, 732, 735, 738, 800, 863, 882, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 1623, 3350, 3366, 3396, 3437–3455, 3534–3535, 3841, 5553, 5707, 5739, 5744–5745, 5930, 6071, 6076, 6117, 6130, 6259, 6343, 6375, 6781–6782, 6794, 6827, 6870–6871, 6873–6876, 6890, 6893, 6900, 6902, 6945 |
| 164 | 39 | 1, 484, 718, 721, 729, 732, 738, 800, 863, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 4559, 5144, 5146, 5739, 5744–5745, 5930, 6375, 6780–6782, 6827, 6870–6871, 6873–6874, 6876, 6902, 6945 |
| 165 | 48 | 1, 484, 718, 721, 729, 732, 738, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 5226, 5739, 5741, 5930, 6375, 6666–6667, 6780–6782, 6827, 6870–6871, 6873–6874, 6876, 6885, 6890, 6902, 6911, 6945 |
| 166 | 33 | 1, 484, 718, 721, 729, 732, 738, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526, 5739, 5744–5745, 5930, 6375, 6780–6782, 6827, 6870–6871, 6873–6874, 6876, 6902, 6945 |
| 167 | 30 | 1, 484, 718, 721, 729, 732, 882, 1035, 1390, 1511–1514, 1523–1524, 1526, 1820, 2211, 5739, 5744–5745, 5930, 6780, 6827, 6870–6871, 6873–6874, 6902, 6945 |
| 168 | 35 | 1, 484, 718, 721, 729, 732, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1584, 1591–1593, 1614, 5739, 5930, 6827, 6870–6871, 6873–6874, 6883, 6885, 6890, 6902, 6945 |
| 169 | 38 | 1, 484, 718, 721, 729, 732, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1623, 5739, 5744–5745, 5930, 6780–6782, 6827, 6870–6871, 6873–6874, 6890, 6902, 6945 |
| 170 | 37 | 1, 484, 718, 721, 729, 732, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 2211, 2216–2217, 2239, 2433, 5739, 5744–5745, 5930, 6780–6782, 6827, 6870–6871, 6873–6874, 6902, 6945 |
| 171 | 28 | 1, 484, 718, 721, 729, 732, 1035, 1277, 1390, 1511–1514, 1523–1524, 1526, 5739, 5744–5745, 5930, 6780, 6827, 6870–6871, 6873–6874, 6902, 6945 |
| 172 | 32 | 1, 484, 718, 721, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 5739, 5930, 6780, 6827, 6870–6871, 6873–6874, 6883, 6890, 6902, 6945 |
| 173 | 27 | 1, 484, 718, 721, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 5739, 5930, 6827, 6870–6871, 6873–6874, 6890, 6902, 6945 |
| 174 | 24 | 1, 484, 718, 721, 729, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 5739, 6780, 6827, 6870–6871, 6873, 6902, 6945 |
| 175 | 30 | 1, 484, 718, 721, 729, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 1618, 1623, 5707, 5739, 5744–5745, 6202, 6781–6782, 6827, 6870–6871, 6873, 6902, 6945 |
| 176 | 28 | 1, 484, 718, 721, 732, 1043, 1511–1514, 1523–1524, 1526–1527, 1614, 5739, 5744–5745, 5930, 6780–6782, 6827, 6870–6871, 6874, 6902, 6945 |
| 177 | 23 | 1, 484, 718, 721, 732, 1511–1514, 1523–1524, 1526–1527, 1614, 5739, 5930, 6780, 6827, 6870–6871, 6874, 6902, 6945 |
| 178 | 23 | 1, 484, 718, 721, 1043, 1511–1514, 1523–1524, 1526, 5739, 5744–5745, 5977, 6781–6782, 6827, 6870–6871, 6902, 6945 |
| 179 | 37 | 1, 514, 718, 729, 732, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1584, 1591–1593, 1614, 5739, 5744–5745, 5930, 6780, 6827, 6870, 6873–6874, 6883, 6885, 6890, 6902, 6945 |
| 180 | 32 | 1, 514, 718, 729, 732, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1584, 1591–1593, 1614, 5739, 5930, 6870, 6873–6874, 6885, 6890, 6902, 6945 |
| 181 | 38 | 1, 514, 718, 729, 732, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 3534–3535, 5553, 5739, 5744–5745, 5930, 6780, 6827, 6870, 6873–6874, 6883, 6890, 6902, 6945 |
| 182 | 34 | 1, 514, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1591–1593, 1614, 3396, 3534–3535, 4559, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6900, 6902, 6945 |
| 183 | 31 | 1, 514, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1563, 1591–1593, 3396, 3534–3535, 3537, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 184 | 29 | 1, 514, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1563, 1591–1593, 3534–3535, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 185 | 32 | 1, 514, 718, 729, 1035, 1043, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1563, 1584, 1591–1593, 1614, 5739, 5744–5745, 6870, 6873, 6883, 6885, 6890, 6902, 6945 |
| 186 | 29 | 1, 708, 718, 729, 738, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526, 3145, 5739, 5744–5745, 6343, 6375, 6781–6782, 6827, 6870, 6873, 6876, 6902, 6945 |
| 187 | 50 | 1, 718, 729, 732, 738, 797–799, 819, 836, 846, 850–851, 859, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1584, 1591–1593, 1598–1599, 1605–1606, 1614, 5739, 5930, 6375, 6666–6667, 6827, 6870, 6873–6874, 6876, 6885, 6890, 6893, 6900, 6902, 6911, 6945 |
| 188 | 41 | 1, 718, 729, 732, 738, 1035, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1598–1599, 1605–1606, 2057, 2153, 2239, 2314, 2388, 5739, 5930, 6375, 6666–6667, 6827, 6870, 6873–6874, 6876, 6883, 6890, 6902, 6911, 6945 |
| 189 | 24 | 1, 718, 729, 732, 882, 1035, 1277, 1390, 1527, 1614, 1618, 2972, 3824, 3828, 5707, 5739, 5930, 6597, 6781–6782, 6870, 6873–6874, 6945 |
| 190 | 34 | 1, 718, 729, 732, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3396, 3534, 3537, 5739, 5930, 6780–6782, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 191 | 24 | 1, 718, 729, 732, 1035, 1277, 1390, 1527, 1614, 1618, 1623, 2972, 3824, 3828, 5707, 5739, 5930, 6597, 6781–6782, 6870, 6873–6874, 6945 |
| 192 | 25 | 1, 718, 729, 732, 1035, 1277, 1390, 1527, 1614, 1618, 2972, 3824, 3828, 5707, 5739, 5744–5745, 5930, 6597, 6781–6782, 6870, 6873–6874, 6945 |
| 193 | 23 | 1, 718, 729, 732, 1035, 1277, 1390, 1527, 1614, 1618, 2972, 3824, 3828, 5707, 5739, 5930, 6597, 6781–6782, 6870, 6873–6874, 6945 |
| 194 | 33 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 2216, 2411, 2433, 3396, 3534, 3537, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 195 | 32 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3396, 3534–3535, 5553, 5739, 5930, 6780, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 196 | 31 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3396, 3534, 3537, 5739, 5930, 6780, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 197 | 29 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 1623, 5739, 5744–5745, 5930, 6780–6782, 6827, 6870, 6873–6874, 6902, 6945 |
| 198 | 24 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 5739, 5930, 6780, 6827, 6870, 6873–6874, 6902, 6945 |
| 199 | 29 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1618, 5226, 5707, 5739, 5930, 6827, 6870, 6873–6874, 6883, 6890, 6902, 6945 |
| 200 | 31 | 1, 718, 729, 732, 1035, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1820, 2211, 2217, 2411, 2435, 5226, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 201 | 17 | 1, 718, 729, 732, 1035, 1390, 1527, 1614, 5739, 5744–5745, 5930, 6870, 6873–6874, 6902, 6945 |
| 202 | 28 | 1, 718, 729, 732, 1043, 1390, 1511–1514, 1523–1524, 1526, 1584, 1591–1593, 5226, 5739, 5930, 6827, 6870, 6873–6874, 6885, 6890, 6902, 6945 |
| 203 | 24 | 1, 718, 729, 732, 1043, 1390, 1511–1514, 1523–1524, 1526, 5739, 5930, 6780–6782, 6827, 6870, 6873–6874, 6902, 6945 |
| 204 | 35 | 1, 718, 729, 732, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3350, 3366, 3396, 3534–3535, 3841, 5553, 5739, 5930, 6343, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 205 | 34 | 1, 718, 729, 732, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3366, 3396, 3534–3535, 3841, 5553, 5739, 5930, 6343, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 206 | 27 | 1, 718, 729, 732, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 2216, 2239, 2433, 5739, 5930, 6780, 6827, 6870, 6873–6874, 6902, 6945 |
| 207 | 32 | 1, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 3396, 3534–3535, 4559, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6900, 6902, 6945 |
| 208 | 32 | 1, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1777, 1893, 2311, 2411, 3396, 3534–3535, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 209 | 30 | 1, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 2184, 2411, 3396, 3534–3535, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 210 | 27 | 1, 718, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 3534–3535, 5553, 5739, 5930, 6827, 6870, 6873–6874, 6890, 6902, 6945 |
| 211 | 36 | 1, 718, 729, 738, 1035, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1598–1599, 1605–1606, 2153, 2239, 2314, 5739, 6375, 6666–6667, 6827, 6870, 6873, 6876, 6883, 6890, 6902, 6911, 6945 |
| 212 | 36 | 1, 718, 729, 738, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 1598–1599, 1605–1606, 2153, 2239, 2251, 2314, 2388, 5739, 6375, 6666–6667, 6827, 6870, 6873, 6876, 6890, 6902, 6911, 6945 |
| 213 | 25 | 1, 718, 729, 1035, 1390, 1511–1514, 1523–1524, 1526, 1591–1593, 2314, 2388, 5739, 6827, 6870, 6873, 6883, 6890, 6902, 6945 |
| 214 | 21 | 1, 718, 729, 1035, 1390, 1511–1514, 1523–1524, 1526, 5739, 6780–6782, 6827, 6870, 6873, 6902, 6945 |
| 215 | 24 | 1, 718, 729, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1614, 1777, 2211, 2239, 5739, 6780, 6827, 6870, 6873, 6902, 6945 |
| 216 | 14 | 1, 718, 729, 1277, 1390, 1623, 5081, 5475, 5739, 5744–5745, 6870, 6873, 6945 |
| 217 | 20 | 1, 718, 729, 1390, 1511–1514, 1523–1524, 1526, 1618, 2738, 5707, 5739, 6827, 6870, 6873, 6902, 6945 |
| 218 | 26 | 1, 718, 732, 1035, 1043, 1511–1514, 1523–1524, 1526–1527, 1584, 1614, 5739, 5744–5745, 5930, 6827, 6870, 6874, 6883, 6885, 6902, 6945 |
| 219 | 22 | 1, 718, 732, 1035, 1511–1514, 1523–1524, 1526, 2239, 2411, 5226, 5739, 5930, 6827, 6870, 6874, 6883, 6902, 6945 |
| 220 | 30 | 1, 718, 738, 1035, 1511–1514, 1523–1524, 1526, 1593, 1598–1599, 1605–1606, 2153, 2239, 2314, 5739, 6375, 6666–6667, 6827, 6870, 6876, 6883, 6902, 6911, 6945 |
| 221 | 28 | 1, 718, 738, 1511–1514, 1523–1524, 1526, 1593, 1598–1599, 1605–1606, 2153, 2239, 2314, 5739, 6375, 6666–6667, 6827, 6870, 6876, 6902, 6911, 6945 |
| 222 | 17 | 1, 718, 799, 847, 849, 1043, 1584, 5739, 6071, 6076, 6117, 6130, 6781–6782, 6870, 6885, 6945 |
| 223 | 16 | 1, 718, 1035, 1511–1514, 1523–1524, 1526, 5739, 6780, 6827, 6870, 6902, 6945 |
| 224 | 20 | 233–235, 237–239, 242, 448, 454, 1035, 1277, 1754–1755, 5707, 6666–6667, 6807, 6839, 6922, 6945 |
| 225 | 19 | 233–235, 237–239, 242, 448, 454, 1035, 1754–1755, 5707, 6666–6667, 6807, 6839, 6922, 6945 |
| 226 | 48 | 234–236, 238, 242, 447–448, 450–451, 454, 798–799, 803, 810, 826, 853, 1035, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 1618, 1777, 1820, 2211, 2217, 2357, 2435, 3396, 4559, 5707, 5739, 6343, 6663, 6666–6667, 6801, 6837, 6843, 6857, 6900, 6945 |
| 227 | 46 | 234–236, 238, 242, 447–448, 450–451, 454, 798–799, 803, 810, 826, 853, 1277, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 1618, 1777, 2217, 2357, 2435, 3396, 4559, 5707, 5739, 6343, 6663, 6666–6667, 6801, 6837, 6843, 6857, 6900, 6945 |
| 228 | 53 | 234–235, 238, 448, 450–451, 454, 540, 617, 729, 732, 735, 1277, 1390, 1514–1517, 1523–1524, 1526, 1531, 3347, 3819, 3824, 3827–3828, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5930, 6259, 6597, 6599, 6601, 6666–6667, 6807, 6840, 6843, 6848–6849, 6856, 6873–6875, 6945 |
| 229 | 39 | 234–235, 238, 448, 454, 514, 617, 729, 732, 735, 1035, 1234, 1277, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 1728, 3137, 5378, 5707, 5930, 6259, 6343, 6666–6667, 6840, 6843, 6873–6875, 6945 |
| 230 | 53 | 234–235, 238, 448, 454, 514, 617, 729, 732, 735, 1035, 1277, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 1728, 3347, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5739, 5930, 6259, 6597, 6666–6667, 6781–6782, 6840, 6843, 6873–6875, 6945 |
| 231 | 31 | 234–235, 238, 448, 454, 514, 617, 729, 735, 1035, 1234, 1277, 1390, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6666–6667, 6840, 6843, 6873, 6875, 6945 |
| 232 | 29 | 234–235, 238, 448, 454, 514, 617, 729, 735, 1277, 1390, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6666–6667, 6840, 6843, 6873, 6875, 6945 |
| 233 | 30 | 234–235, 238, 448, 454, 514, 617, 732, 735, 1234, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 5930, 6259, 6666–6667, 6840, 6843, 6874–6875, 6945 |
| 234 | 29 | 234–235, 238, 448, 454, 514, 617, 732, 735, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 5930, 6259, 6666–6667, 6840, 6843, 6874–6875, 6945 |
| 235 | 28 | 234–235, 238, 448, 454, 514, 617, 735, 1035, 1234, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6666–6667, 6840, 6843, 6875, 6945 |
| 236 | 29 | 234–235, 238, 448, 454, 514, 617, 735, 1035, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5378, 5707, 6259, 6343, 6666–6667, 6840, 6843, 6875, 6945 |
| 237 | 27 | 234–235, 238, 448, 454, 514, 617, 735, 1035, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6666–6667, 6840, 6843, 6875, 6945 |
| 238 | 28 | 234–235, 238, 448, 454, 514, 617, 735, 1277, 1285, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6343, 6666–6667, 6840, 6843, 6875, 6945 |
| 239 | 26 | 234–235, 238, 448, 454, 514, 617, 735, 1277, 1514–1517, 1523–1524, 1526, 1531, 1728, 5707, 6259, 6666–6667, 6840, 6843, 6875, 6945 |
| 240 | 44 | 234–235, 238, 448, 454, 617, 699, 729, 1035, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 4230–4231, 4239–4241, 4245–4246, 4250, 4255, 4259, 4262, 4746, 5707, 5739, 5744–5745, 6071, 6130, 6666–6667, 6840, 6843, 6873, 6945 |
| 241 | 45 | 234–235, 238, 448, 454, 617, 729, 1035, 1277, 1390, 1514–1517, 1523–1524, 1526–1527, 1531, 1614, 3347, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5707, 5739, 6597, 6666–6667, 6781–6782, 6840, 6843, 6873, 6945 |
| 242 | 53 | 234–235, 238, 448, 484, 514, 721, 729, 732, 738, 800, 863, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6871, 6873–6874, 6876, 6883, 6890, 6902, 6922, 6945 |
| 243 | 52 | 234–235, 238, 448, 484, 514, 721, 729, 732, 738, 800, 863, 1035, 1043, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780–6782, 6807, 6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 244 | 50 | 234–235, 238, 448, 484, 514, 721, 729, 732, 738, 800, 863, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4616, 4672, 5144, 5146, 5218, 5336, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780, 6807, 6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 245 | 44 | 234–235, 238, 448, 484, 514, 721, 729, 732, 738, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 5930, 6375, 6780, 6807, 6871, 6873–6874, 6876, 6890, 6902, 6922, 6945 |
| 246 | 41 | 234–235, 238, 448, 484, 514, 721, 729, 738, 1035, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 6375, 6780, 6807, 6871, 6873, 6876, 6890, 6902, 6922, 6945 |
| 247 | 44 | 234–235, 238, 448, 484, 514, 721, 729, 738, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1618, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 6343, 6375, 6780–6782, 6807, 6871, 6873, 6876, 6890, 6902, 6922, 6945 |
| 248 | 41 | 234–235, 238, 448, 484, 514, 721, 729, 738, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 4559, 4672, 5218, 5345, 5707, 5739, 5744–5745, 6343, 6375, 6780, 6807, 6871, 6873, 6876, 6890, 6902, 6922, 6945 |
| 249 | 26 | 234–235, 238, 448, 484, 721, 729, 738, 1043, 1390, 1527, 1614, 4672, 5707, 5739, 5744–5745, 6375, 6781–6782, 6807, 6871, 6873, 6876, 6922, 6945 |
| 250 | 26 | 234–235, 238, 448, 729, 738, 800, 863, 1390, 1527, 1614, 4559, 5144, 5707, 5739, 5744–5745, 6375, 6781–6782, 6807, 6873, 6876, 6902, 6922, 6945 |
| 251 | 15 | 234–235, 238, 448, 1035, 1618, 4672, 5707, 5739, 5744–5745, 6781–6782, 6807, 6922 |
| 252 | 15 | 234–235, 238, 448, 1618, 4672, 5707, 5739, 5744–5745, 6781–6782, 6807, 6902, 6922 |
| 253 | 1 | 454 |
| 254 | 28 | 454, 699, 729, 735, 1035, 1277, 1390, 3347, 3816, 3819, 3824, 3827–3828, 4238–4239, 4250, 4254–4255, 4262, 4591, 5739, 5744–5745, 6259, 6597, 6873, 6875, 6945 |
| 255 | 28 | 454, 699, 729, 1035, 1277, 1390, 1527, 1614, 3347, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5739, 6597, 6781–6782, 6873, 6945 |
| 256 | 19 | 454, 699, 1035, 4230–4231, 4239–4241, 4245–4246, 4250, 4255, 4262, 4746, 5739, 5744–5745, 6071, 6130 |
| 257 | 27 | 454, 729, 1035, 1277, 1390, 1527, 1614, 3347, 3819, 3824, 3827–3828, 4234, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 5739, 6597, 6781–6782, 6873, 6945 |
| 258 | 10 | 454, 1277, 3347, 3819, 3824, 3827–3828, 4591, 6597, 6945 |
| 259 | 35 | 484, 721, 729, 732, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 1815, 1820, 2211, 2216–2217, 2253–2254, 2433, 2435, 5739, 5930, 6871, 6873–6874, 6890, 6902, 6945 |
| 260 | 12 | 484, 721, 1277, 1527, 1614, 5739, 5744–5745, 6781–6782, 6871, 6945 |
| 261 | 22 | 514, 729, 732, 1390, 1511–1514, 1523–1524, 1526, 1563, 1591–1593, 5739, 5930, 6873–6874, 6890, 6902, 6945 |
| 262 | 19 | 514, 729, 1390, 1511–1514, 1523–1524, 1526, 1563, 1591–1593, 5739, 6873, 6890, 6902, 6945 |
| 263 | 17 | 514, 732, 882, 1035, 1277, 1527, 1614, 3347, 3819, 3824, 3827–3828, 4591, 5930, 6597, 6874, 6945 |
| 264 | 16 | 695, 732, 1618, 4239, 4250, 4255, 4262, 4265, 5707, 5739, 5930, 6781–6782, 6874, 6902, 6945 |
| 265 | 16 | 699, 4230, 4239–4241, 4245–4246, 4250, 4255, 4262, 4597, 5739, 5744–5745, 6071, 6130 |
| 266 | 20 | 729, 732, 738, 1390, 1527, 1614, 1618, 1623, 5707, 5739, 5744–5745, 5930, 6375, 6781–6782, 6873–6874, 6876, 6945 |
| 267 | 23 | 729, 732, 1277, 1390, 1511–1514, 1523–1524, 1526–1527, 1591–1593, 1614, 5739, 5930, 6873–6874, 6890, 6902, 6945 |
| 268 | 20 | 732, 735, 738, 882, 1035, 1277, 1390, 1527, 1614, 5739, 5930, 6259, 6375, 6781–6782, 6874–6876, 6908, 6945 |
| 269 | 9 | 732, 1035, 2211, 2217, 5739, 5930, 6874, 6902, 6945 |
| 270 | 11 | 732, 1035, 2216–2217, 2433, 2435, 5739, 5930, 6874, 6902, 6945 |
| 271 | 13 | 732, 1277, 1527, 1614, 1777, 1820, 2184, 2211, 5739, 5930, 6874, 6902, 6945 |
| 272 | 14 | 732, 1527, 1614, 1618, 1623, 3396, 3534, 5707, 5739, 5744–5745, 5930, 6874, 6945 |
| 273 | 11 | 732, 4239, 4250, 4255, 4262, 4265, 5739, 5930, 6874, 6902, 6945 |
| 274 | 12 | 738, 882, 1618, 5707, 5739, 5744–5745, 6375, 6781–6782, 6876, 6945 |
| 275 | 13 | 738, 1035, 1277, 1527, 1614, 5739, 5744–5745, 6375, 6781–6782, 6876, 6945 |
| 276 | 5 | 1035, 1043, 5739, 6781–6782 |
| 277 | 11 | 1035, 1527, 1614, 1618, 3396, 4559, 5707, 5739, 6883, 6900, 6902 |
| 278 | 3 | 1035, 1754, 6945 |
| 279 | 6 | 1035, 1755, 5739, 6781–6782, 6945 |
| 280 | 3 | 1035, 1755, 6945 |
| 281 | 5 | 1035, 2239, 5739, 6883, 6902 |
| 282 | 4 | 1035, 5739, 5744–5745 |
| 283 | 6 | 1043, 1584, 3396, 5739, 6885, 6902 |
| 284 | 6 | 1043, 1754, 5739, 6781–6782, 6945 |
| 285 | 10 | 1277, 1527, 1614, 1618, 5707, 5739, 5744–5745, 6902, 6945 |
| 286 | 5 | 1277, 1527, 1614, 2738, 6945 |
| 287 | 16 | 1277, 3347, 3819, 3824, 3827–3828, 4238–4239, 4250–4251, 4254–4255, 4262, 4591, 6597, 6945 |
| 288 | 9 | 1277, 3347, 3819, 3824, 3827–3828, 4591, 6597, 6945 |
| 289 | 4 | 1769, 2239, 5739, 6902 |
| 290 | 7 | 3347, 3824, 3827–3828, 4591, 6597, 6945 |
| 291 | 4 | 3816, 3824, 3828, 6597 |
| 292 | 3 | 3828, 6597, 6945 |
| 293 | 1 | 4230 |
| 294 | 3 | 4746, 6599, 6601 |
| 295 | 1 | 6945 |

### G definition names

**provenance: ai** · Each entry gives the originating kernel module. Lib row IDs use the matching table's own labels and distinguish declaration matches from mentions in its definitions column.

| Constant ID | Definition | Module | Lib row IDs |
|---:|---|---|---|
| 1 | `Add.add` | `Init.Prelude` | — |
| 225 | `Array.empty` | `Init.Prelude` | — |
| 226 | `Array.emptyWithCapacity` | `Init.Prelude` | — |
| 228 | `Array.push` | `Init.Prelude` | — |
| 229 | `Array.size` | `Init.Prelude` | — |
| 230 | `Array.toList` | `Init.Prelude` | — |
| 233 | `Bool.Internal.and.match_1` | `Init.Prelude` | — |
| 234 | `Bool.Reflects` | `Init.Prelude` | — |
| 235 | `Bool.Reflects.match_1` | `Init.Prelude` | — |
| 236 | `Bool.and` | `Init.Prelude` | — |
| 237 | `Bool.beq` | `Init.Prelude` | — |
| 238 | `Bool.casesOn` | `Init.Prelude` | — |
| 239 | `Bool.decEq` | `Init.Prelude` | — |
| 242 | `Bool.not` | `Init.Prelude` | — |
| 243 | `Bool.or` | `Init.Prelude` | — |
| 245 | `Bool.toNat` | `Init.Data.Bool` | — |
| 254 | `ByteArray.casesOn` | `Init.Prelude` | — |
| 257 | `ByteArray.size` | `Init.Prelude` | — |
| 258 | `ByteArray.size.match_1` | `Init.Prelude` | — |
| 280 | `Classical.choose` | `Init.Classical` | — |
| 282 | `Classical.epsilon` | `Init.Classical` | — |
| 283 | `Classical.indefiniteDescription` | `Init.Classical` | — |
| 285 | `Classical.propDecidable` | `Init.Classical` | — |
| 287 | `Classical.strongIndefiniteDescription` | `Init.Classical` | — |
| 447 | `Decidable.casesOn` | `Init.Prelude` | — |
| 448 | `Decidable.decide` | `Init.Prelude` | — |
| 450 | `Decidable.isFalse` | `Init.Prelude` | — |
| 451 | `Decidable.isTrue` | `Init.Prelude` | — |
| 454 | `DecidableEq` | `Init.Prelude` | — |
| 455 | `DecidablePred` | `Init.Prelude` | — |
| 456 | `DecidableRel` | `Init.Prelude` | — |
| 467 | `DirichletLNonvanishingRightOfHalf` | `Statements` | — |
| 468 | `DirichletLZerosOnLine` | `Statements` | — |
| 484 | `Div.div` | `Init.Prelude` | — |
| 514 | `Dvd.dvd` | `Init.Prelude` | — |
| 538 | `EmptyCollection.emptyCollection` | `Init.Core` | — |
| 540 | `Eq.ndrec` | `Init.Prelude` | — |
| 541 | `Eq.ndrec_symm` | `Init.Prelude` | — |
| 567 | `Exists.choose` | `Init.Classical` | — |
| 571 | `False.elim` | `Init.Prelude` | — |
| 595 | `Fin.casesOn` | `Init.Prelude` | — |
| 596 | `Fin.castAdd` | `Init.Data.Fin.Basic` | — |
| 597 | `Fin.castLE` | `Init.Data.Fin.Basic` | — |
| 599 | `Fin.castSucc` | `Init.Data.Fin.Basic` | — |
| 600 | `Fin.decLt` | `Init.Prelude` | — |
| 605 | `Fin.instOfNat` | `Init.Data.Fin.Basic` | — |
| 607 | `Fin.last` | `Init.Data.Fin.Basic` | — |
| 609 | `Fin.ofNat` | `Init.Data.Fin.Basic` | — |
| 612 | `Fin.rev` | `Init.Data.Fin.Basic` | — |
| 615 | `Fin.succ` | `Init.Data.Fin.Basic` | — |
| 616 | `Fin.succ.match_1` | `Init.Data.Fin.Basic` | — |
| 617 | `Fin.val` | `Init.Prelude` | — |
| 695 | `Function.Injective` | `Init.Data.Function` | — |
| 697 | `Function.LeftInverse` | `Init.Data.Function` | — |
| 698 | `Function.Surjective` | `Init.Data.Function` | — |
| 699 | `Function.comp` | `Init.Prelude` | — |
| 700 | `Function.const` | `Init.Prelude` | — |
| 708 | `GE.ge` | `Init.Prelude` | — |
| 709 | `GT.gt` | `Init.Prelude` | — |
| 718 | `HAdd.hAdd` | `Init.Prelude` | — |
| 721 | `HDiv.hDiv` | `Init.Prelude` | — |
| 726 | `HMod.hMod` | `Init.Prelude` | — |
| 729 | `HMul.hMul` | `Init.Prelude` | — |
| 732 | `HPow.hPow` | `Init.Prelude` | — |
| 735 | `HSMul.hSMul` | `Init.Prelude` | — |
| 738 | `HSub.hSub` | `Init.Prelude` | — |
| 793 | `Insert.insert` | `Init.Core` | — |
| 797 | `Int.add` | `Init.Data.Int.Basic` | — |
| 798 | `Int.add.match_1` | `Init.Data.Int.Basic` | — |
| 799 | `Int.casesOn` | `Init.Data.Int.Basic` | — |
| 800 | `Int.cast` | `Init.Data.Int.Basic` | — |
| 803 | `Int.decEq` | `Init.Data.Int.Basic` | — |
| 810 | `Int.decEq.match_1` | `Init.Data.Int.Basic` | — |
| 811 | `Int.decLe` | `Init.Data.Int.Basic` | — |
| 812 | `Int.decLt` | `Init.Data.Int.Basic` | — |
| 813 | `Int.decNonneg` | `Init.Data.Int.Basic` | — |
| 815 | `Int.divExact` | `Init.Data.Int.DivMod.Basic` | — |
| 816 | `Int.ediv` | `Init.Data.Int.DivMod.Basic` | — |
| 817 | `Int.ediv.match_1` | `Init.Data.Int.DivMod.Basic` | — |
| 819 | `Int.instAdd` | `Init.Data.Int.Basic` | — |
| 826 | `Int.instDecidableEq` | `Init.Data.Int.Basic` | — |
| 827 | `Int.instDiv` | `Init.Data.Int.DivMod.Basic` | — |
| 828 | `Int.instDvd` | `Init.Data.Int.Basic` | — |
| 830 | `Int.instLEInt` | `Init.Data.Int.Basic` | — |
| 831 | `Int.instLTInt` | `Init.Data.Int.Basic` | — |
| 833 | `Int.instMax` | `Init.Data.Int.Basic` | — |
| 834 | `Int.instMin` | `Init.Data.Int.Basic` | — |
| 836 | `Int.instMul` | `Init.Data.Int.Basic` | — |
| 837 | `Int.instNatPow` | `Init.Data.Int.Basic` | — |
| 838 | `Int.instNegInt` | `Init.Data.Int.Basic` | — |
| 842 | `Int.instSub` | `Init.Data.Int.Basic` | — |
| 844 | `Int.le` | `Init.Data.Int.Basic` | — |
| 845 | `Int.lt` | `Init.Data.Int.Basic` | — |
| 846 | `Int.mul` | `Init.Data.Int.Basic` | — |
| 847 | `Int.natAbs` | `Init.Data.Int.Basic` | — |
| 848 | `Int.neg` | `Init.Data.Int.Basic` | — |
| 849 | `Int.neg.match_1` | `Init.Data.Int.Basic` | — |
| 850 | `Int.negOfNat` | `Init.Data.Int.Basic` | — |
| 851 | `Int.negOfNat.match_1` | `Init.Data.Int.Basic` | — |
| 853 | `Int.noConfusionType` | `Init.Data.Int.Basic` | — |
| 855 | `Int.pow` | `Init.Data.Int.Basic` | — |
| 856 | `Int.pow.match_1` | `Init.Data.Int.Basic` | — |
| 858 | `Int.sub` | `Init.Data.Int.Basic` | — |
| 859 | `Int.subNatNat` | `Init.Data.Int.Basic` | — |
| 860 | `Int.toNat` | `Init.Data.Int.Basic` | — |
| 861 | `Int.toNat.match_1` | `Init.Data.Int.Basic` | — |
| 863 | `IntCast.intCast` | `Init.Data.Int.Basic` | — |
| 866 | `Inter.inter` | `Init.Core` | — |
| 882 | `Inv.inv` | `Init.Prelude` | — |
| 884 | `InvImage` | `Init.Core` | — |
| 1035 | `LE.le` | `Init.Prelude` | — |
| 1043 | `LT.lt` | `Init.Prelude` | — |
| 1051 | `Lean.Name.mkStr1` | `Init.Prelude` | — |
| 1052 | `Lean.Name.mkStr2` | `Init.Prelude` | — |
| 1053 | `Lean.Name.mkStr3` | `Init.Prelude` | — |
| 1054 | `Lean.Name.mkStr4` | `Init.Prelude` | — |
| 1063 | `Lean.SyntaxNodeKind` | `Init.Prelude` | — |
| 1064 | `Lean.mkAtom` | `Init.Prelude` | — |
| 1136 | `List.below` | `Init.Prelude` | — |
| 1137 | `List.brecOn` | `Init.Prelude` | — |
| 1138 | `List.brecOn.go` | `Init.Prelude` | — |
| 1139 | `List.casesOn` | `Init.Prelude` | — |
| 1140 | `List.concat` | `Init.Prelude` | — |
| 1141 | `List.concat._f` | `Init.Prelude` | — |
| 1142 | `List.concat.match_1` | `Init.Prelude` | — |
| 1144 | `List.foldr` | `Init.Data.List.Basic` | — |
| 1145 | `List.foldr._f` | `Init.Data.List.Basic` | — |
| 1146 | `List.getLast?.match_1` | `Init.Data.List.Basic` | — |
| 1147 | `List.instMembership` | `Init.Data.List.Basic` | — |
| 1148 | `List.length` | `Init.Prelude` | — |
| 1149 | `List.length._f` | `Init.Prelude` | — |
| 1150 | `List.map` | `Init.Prelude` | — |
| 1151 | `List.map._f` | `Init.Prelude` | — |
| 1153 | `List.prod` | `Init.Data.List.Basic` | — |
| 1155 | `List.sum` | `Init.Data.List.Basic` | — |
| 1234 | `Max.max` | `Init.Prelude` | — |
| 1277 | `Membership.mem` | `Init.Prelude` | — |
| 1285 | `Min.min` | `Init.Prelude` | — |
| 1289 | `Mod.mod` | `Init.Prelude` | — |
| 1390 | `Mul.mul` | `Init.Prelude` | — |
| 1506 | `Nat.Coprime` | `Init.Data.Nat.Coprime` | — |
| 1511 | `Nat.add` | `Init.Prelude` | — |
| 1512 | `Nat.add._f` | `Init.Prelude` | — |
| 1513 | `Nat.add.match_1` | `Init.Prelude` | — |
| 1514 | `Nat.below` | `Init.Prelude` | — |
| 1515 | `Nat.beq` | `Init.Prelude` | — |
| 1516 | `Nat.beq._f` | `Init.Prelude` | — |
| 1517 | `Nat.beq.match_1` | `Init.Prelude` | — |
| 1518 | `Nat.bitwise` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1519 | `Nat.bitwise._unary` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1520 | `Nat.ble` | `Init.Prelude` | — |
| 1521 | `Nat.ble._f` | `Init.Prelude` | — |
| 1522 | `Nat.ble.match_1` | `Init.Prelude` | — |
| 1523 | `Nat.brecOn` | `Init.Prelude` | — |
| 1524 | `Nat.brecOn.go` | `Init.Prelude` | — |
| 1526 | `Nat.casesOn` | `Init.Prelude` | — |
| 1527 | `Nat.cast` | `Init.Data.Cast` | — |
| 1530 | `Nat.ctorIdx` | `Init.Prelude` | — |
| 1531 | `Nat.decEq` | `Init.Prelude` | — |
| 1533 | `Nat.decLe` | `Init.Prelude` | — |
| 1535 | `Nat.decLt` | `Init.Prelude` | — |
| 1537 | `Nat.decidable_dvd` | `Init.Data.Nat.Dvd` | — |
| 1539 | `Nat.div` | `Init.Prelude` | — |
| 1540 | `Nat.div.go` | `Init.Prelude` | — |
| 1541 | `Nat.div.go._f` | `Init.Prelude` | — |
| 1542 | `Nat.div.go.match_1` | `Init.Prelude` | — |
| 1543 | `Nat.divExact` | `Init.Data.Nat.Div.Basic` | — |
| 1549 | `Nat.gcd` | `Init.Data.Nat.Gcd` | — |
| 1550 | `Nat.gcd._unary` | `Init.Data.Nat.Gcd` | — |
| 1551 | `Nat.hasNotBit` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1559 | `Nat.instDecidableCoprime` | `Init.Data.Nat.Coprime` | — |
| 1562 | `Nat.instDiv` | `Init.Prelude` | — |
| 1563 | `Nat.instDvd` | `Init.Data.Nat.Div.Basic` | — |
| 1567 | `Nat.instMax` | `Init.Data.Nat.Basic` | — |
| 1568 | `Nat.instMod` | `Init.Prelude` | — |
| 1576 | `Nat.land` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1578 | `Nat.le.casesOn` | `Init.Prelude` | — |
| 1584 | `Nat.lt` | `Init.Prelude` | — |
| 1586 | `Nat.mod` | `Init.Prelude` | — |
| 1587 | `Nat.mod.match_1` | `Init.Prelude` | — |
| 1588 | `Nat.modCore` | `Init.Prelude` | — |
| 1589 | `Nat.modCore.go` | `Init.Prelude` | — |
| 1590 | `Nat.modCore.go._f` | `Init.Prelude` | — |
| 1591 | `Nat.mul` | `Init.Prelude` | — |
| 1592 | `Nat.mul._f` | `Init.Prelude` | — |
| 1593 | `Nat.mul.match_1` | `Init.Prelude` | — |
| 1596 | `Nat.pow` | `Init.Prelude` | — |
| 1597 | `Nat.pow._f` | `Init.Prelude` | — |
| 1598 | `Nat.pow.match_1` | `Init.Prelude` | — |
| 1599 | `Nat.pred` | `Init.Prelude` | — |
| 1602 | `Nat.shiftLeft.match_1` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1603 | `Nat.shiftRight` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1604 | `Nat.shiftRight._f` | `Init.Data.Nat.Bitwise.Basic` | — |
| 1605 | `Nat.sub` | `Init.Prelude` | — |
| 1606 | `Nat.sub._f` | `Init.Prelude` | — |
| 1614 | `NatCast.natCast` | `Init.Data.Cast` | — |
| 1617 | `NatPow.pow` | `Init.Prelude` | — |
| 1618 | `Ne` | `Init.Core` | — |
| 1623 | `Neg.neg` | `Init.Prelude` | — |
| 1629 | `New.AlgForm` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | definition column R60, R158 |
| 1631 | `New.AlgHeckeChar` | `Lib.ClassField.Local.ArtinMap` | definition column R27, R204, R235 |
| 1632 | `New.AlgHeckeChar.avatar` | `Lib.PadicHodge.Characters` | — |
| 1639 | `New.AlgHeckeChar.character` | `Lib.ClassField.Local.ArtinMap` | — |
| 1640 | `New.AlgHeckeChar.infinityType` | `Lib.ClassField.Local.ArtinMap` | — |
| 1641 | `New.AutChar` | `Lib.ClassField.HeckeCharacter.Basic` | definition column R30, R60, R76, R83, R91, R110, R111, R115, R125, R148, R149, R150, R158, R185, R216 |
| 1643 | `New.AutChar.HasWeight.toAlgebraic` | `Lib.ClassField.Avatar.HeckeBaseChange` | — |
| 1650 | `New.AutChar.L` | `Lib.ClassField.Avatar.HeckeBaseChange` | — |
| 1655 | `New.AutChar.baseChange` | `Lib.ClassField.HeckeCharacter.Basic` | — |
| 1661 | `New.AutChar.frobValue` | `Lib.Weil.Unramified.HeckeTransfer` | definition column R115, R148, R185 |
| 1662 | `New.AutChar.spaceChar` | `Lib.Weil.DualPair.Defs` | definition column R111 |
| 1665 | `New.B2` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 1668 | `New.BasisTableau` | `Lib.GLn.SchurModule.Basic` | — |
| 1670 | `New.BesselIndex.level` | `Lib.General.Groups.BesselGroups` | — |
| 1672 | `New.BesselSystem.Index` | `New.Spanning.Bessel.Basic` | — |
| 1673 | `New.BesselSystem.besselFn` | `New.Spanning.Bessel.Basic` | — |
| 1674 | `New.BesselSystem.decEq` | `New.Spanning.Bessel.Basic` | — |
| 1675 | `New.BesselSystem.deg` | `New.Spanning.Bessel.Basic` | — |
| 1676 | `New.BesselSystem.fintype` | `New.Spanning.Bessel.Basic` | — |
| 1677 | `New.BesselSystem.rep` | `New.Spanning.Bessel.Basic` | — |
| 1678 | `New.BlockIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1679 | `New.BlockIndex._f` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1680 | `New.BlockIndex.equivSum` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1683 | `New.BlockIndex.match_1` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1685 | `New.CMBase.toCMType` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 1686 | `New.CMBase.v₀` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 1689 | `New.CMFieldWithRoot5040.toEmbeddedNumberField` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 1692 | `New.CMLattice.a₁` | `Lib.CM.Sigma.Basic` | — |
| 1694 | `New.CMLattice.galConjugate` | `Lib.CM.ConjugateCurve` | — |
| 1696 | `New.CMLattice.latticeModule` | `Lib.CM.GoodReduction` | definition column R19, R28, R41, R90, R121, R147, R186, R187, R188, R189, R209, R213 |
| 1698 | `New.CMLattice.periodPair` | `Lib.CM.Sigma.Basic` | — |
| 1699 | `New.CMLattice.Λ` | `Lib.CM.Sigma.Basic` | — |
| 1704 | `New.CMType.toPlaceEmbedding` | `Lib.Adelic.Adeles.Basic` | — |
| 1705 | `New.ClosurePlace` | `Lib.ClassField.Places.GaloisDefs` | definition column R58, R79, R88, R136, R190 |
| 1706 | `New.CoeffRing` | `Lib.General.NumberTheory.CoefficientRings` | — |
| 1712 | `New.CoeffRing.instPadicIntegerRingSubtypePadicAlgClMemSubalgebraPadicIntValSetRangeFiniteGaloisIntermediateFieldPadicMinMkIntegerNNRealValuationRestrictScalars` | `Lib.General.NumberTheory.PadicLimitsValuation` | — |
| 1717 | `New.CoeffRing.normLength` | `Lib.General.NumberTheory.PadicLimitsValuation` | — |
| 1720 | `New.CoeffRing.uniformizer` | `Lib.General.NumberTheory.PadicLimitsValuation` | — |
| 1723 | `New.Cohomology.centrePrime` | `Lib.ClassField.Places.ValuationSubrings` | — |
| 1726 | `New.Cohomology.classOfInvariant` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 1728 | `New.ColengthDvd` | `New.Reduction.Lattices.Colength` | — |
| 1737 | `New.Core.numInfPlaces` | `Lib.General.NumberTheory.EmbeddingsAndDifferent` | definition column R46, R182 |
| 1740 | `New.Data.ChainTensor` | `New.UpperBound.Objects.Columns` | — |
| 1741 | `New.Data.ChosenPlace` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1745 | `New.Data.E` | `New.Reduction.Data.AdmissibleData` | — |
| 1746 | `New.Data.FormX` | `New.UpperBound.Objects.Columns` | definition column R100 |
| 1747 | `New.Data.FormY` | `New.UpperBound.Objects.RowChain` | — |
| 1748 | `New.Data.GridIndex` | `New.UpperBound.Objects.Parameters` | — |
| 1754 | `New.Data.HasLogLower` | `New.Reduction.Data.Magnitudes` | — |
| 1755 | `New.Data.HasLogUpper` | `New.Reduction.Data.Magnitudes` | — |
| 1757 | `New.Data.InitIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1761 | `New.Data.IsChosen` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1763 | `New.Data.IsScalingAt` | `New.UpperBound.Size.ShortColumns` | — |
| 1768 | `New.Data.LevelReductionsY` | `New.UpperBound.Objects.Rows` | — |
| 1769 | `New.Data.LiftIndex` | `New.Reduction.Data.LevelAndTwists` | definition column R126 |
| 1770 | `New.Data.M` | `New.Reduction.Data.AdmissibleData` | — |
| 1775 | `New.Data.MFoldTwist.toTwist` | `New.Reduction.Data.LevelAndTwists` | — |
| 1777 | `New.Data.N` | `New.Reduction.Data.AdmissibleData` | — |
| 1780 | `New.Data.RowIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | definition column R126 |
| 1781 | `New.Data.SourceForm` | `New.UpperBound.Objects.Columns` | definition column R100 |
| 1789 | `New.Data.TameChar.Q` | `New.Reduction.Data.LevelAndTwists` | — |
| 1791 | `New.Data.TameChar.invAvatar` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 1801 | `New.Data.TameChar.normQ` | `New.Reduction.Data.LevelAndTwists` | — |
| 1802 | `New.Data.TameChar.one` | `New.Reduction.Data.LevelAndTwists` | definition column R100 |
| 1803 | `New.Data.TameChar.pow` | `New.Reduction.Data.LevelAndTwists` | — |
| 1807 | `New.Data.TameChar.tamePart` | `New.Reduction.Data.LevelAndTwists` | — |
| 1808 | `New.Data.TameChar.toAutChar` | `New.Reduction.Data.LevelAndTwists` | — |
| 1809 | `New.Data.Translations` | `New.UpperBound.Objects.Columns` | definition column R30, R100 |
| 1812 | `New.Data.Twist.toTameChar` | `New.Reduction.Data.LevelAndTwists` | — |
| 1813 | `New.Data.X` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1814 | `New.Data.Y` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1815 | `New.Data.a` | `New.Reduction.Data.AdmissibleData` | — |
| 1816 | `New.Data.aPlaces` | `New.Reduction.Data.AdmissibleData` | — |
| 1820 | `New.Data.b` | `New.Reduction.Data.AdmissibleData` | — |
| 1821 | `New.Data.bPlaces` | `New.Reduction.Data.AdmissibleData` | — |
| 1823 | `New.Data.basisNumber` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1824 | `New.Data.besselForm` | `New.Spanning.Unfolding.SeriesPeriod` | — |
| 1826 | `New.Data.besselPeriod` | `New.UpperBound.Objects.PoincareMap` | — |
| 1838 | `New.Data.besselPoint` | `New.Spanning.Unfolding.SeriesPeriod` | — |
| 1854 | `New.Data.borderU` | `New.UpperBound.Objects.Columns` | — |
| 1858 | `New.Data.branchExponent` | `New.UpperBound.Objects.Weights` | — |
| 1859 | `New.Data.branching` | `New.UpperBound.Objects.Columns` | — |
| 1867 | `New.Data.centralRep` | `New.UpperBound.Size.ShortColumns` | — |
| 1868 | `New.Data.chainChar` | `New.Reduction.Data.LevelAndTwists` | — |
| 1869 | `New.Data.chainDeterminant` | `New.Determinant.Chain.NormOfChain` | — |
| 1871 | `New.Data.chainOfTensor` | `New.UpperBound.Objects.Columns` | — |
| 1872 | `New.Data.chainTamePart` | `New.UpperBound.Objects.Rows` | — |
| 1873 | `New.Data.chiM` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1875 | `New.Data.chiMLocal` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1876 | `New.Data.chiMLocalRoot` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1877 | `New.Data.chiZero` | `New.Derivatives.Field.ChosenPlaces` | — |
| 1879 | `New.Data.chosenGL` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1880 | `New.Data.chosenGroupOrder` | `New.UpperBound.Objects.LiftChains` | — |
| 1881 | `New.Data.chosenIdele` | `New.UpperBound.Objects.Rows` | — |
| 1884 | `New.Data.chosenLevel` | `New.UpperBound.Objects.LiftChains` | — |
| 1885 | `New.Data.chosenPlace` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1890 | `New.Data.columnCount` | `New.UpperBound.Objects.Weights` | — |
| 1891 | `New.Data.columnsY` | `New.UpperBound.Objects.Weights` | — |
| 1892 | `New.Data.compositeLift` | `New.UpperBound.Objects.Columns` | definition column R30, R100 |
| 1893 | `New.Data.cyclotomicConductor` | `New.Reduction.Data.AdmissibleData` | — |
| 1894 | `New.Data.datumY` | `New.UpperBound.Objects.RowChain` | — |
| 1904 | `New.Data.denominatorBudget` | `New.Determinant.Twist.FitTwists` | — |
| 1905 | `New.Data.descentPair` | `New.UpperBound.Objects.Rows` | — |
| 1908 | `New.Data.directionAmount` | `New.Reduction.Data.AdmissibleData` | — |
| 1910 | `New.Data.divisibilityError` | `New.Reduction.ShortAndEnough` | — |
| 1927 | `New.Data.eigenPart` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 1929 | `New.Data.entrySign` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1930 | `New.Data.entrySign._f` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1931 | `New.Data.entrySign._sparseCasesOn_1` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1932 | `New.Data.entrySign.match_1` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1933 | `New.Data.errorUnit` | `New.Reduction.Data.AdmissibleData` | definition column R100 |
| 1948 | `New.Data.e₀` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 1950 | `New.Data.f` | `New.Reduction.Data.AdmissibleData` | — |
| 1954 | `New.Data.filling` | `New.Spanning.Bessel.FillingData` | — |
| 1955 | `New.Data.filling._aux_1` | `New.Spanning.Bessel.FillingData` | — |
| 2007 | `New.Data.firstRowExcess` | `New.UpperBound.Objects.Weights` | — |
| 2009 | `New.Data.gain` | `New.UpperBound.Size.ShortColumns` | — |
| 2010 | `New.Data.gainExponent` | `New.Reduction.ShortAndEnough` | — |
| 2011 | `New.Data.gap` | `New.Reduction.Data.AdmissibleData` | — |
| 2012 | `New.Data.gluedDoubleLiftDatum` | `New.UpperBound.Objects.Columns` | — |
| 2013 | `New.Data.gluedTensor` | `New.UpperBound.Objects.Columns` | — |
| 2014 | `New.Data.gluedVacuum` | `New.UpperBound.Objects.Columns` | — |
| 2015 | `New.Data.goodForms` | `New.UpperBound.Objects.Rows` | — |
| 2019 | `New.Data.goodIdempotentAbove` | `New.Spanning.SecondMoment.SpanningTheorem` | — |
| 2021 | `New.Data.goodLift` | `New.Determinant.Twist.FitTwists` | — |
| 2023 | `New.Data.goodPoincare` | `New.Spanning.SecondMoment.SpanningTheorem` | — |
| 2030 | `New.Data.goodProjTranslate` | `New.Spanning.Unfolding.FillingAdmissible` | — |
| 2038 | `New.Data.goodTupleFamilies` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2040 | `New.Data.gradingY` | `New.UpperBound.Seesaw.EdgePairEvaluation` | — |
| 2041 | `New.Data.gradingY._auto_1` | `New.UpperBound.Seesaw.EdgePairEvaluation` | — |
| 2049 | `New.Data.gridBlockEquiv` | `New.UpperBound.Objects.Parameters` | — |
| 2050 | `New.Data.gridNumber` | `New.UpperBound.Objects.Parameters` | — |
| 2051 | `New.Data.gridNumber.match_1` | `New.UpperBound.Objects.Parameters` | — |
| 2052 | `New.Data.gridParam` | `New.UpperBound.Objects.Parameters` | — |
| 2053 | `New.Data.gridParam.match_1` | `New.UpperBound.Objects.Parameters` | — |
| 2054 | `New.Data.gridParam.match_3` | `New.UpperBound.Objects.Parameters` | — |
| 2055 | `New.Data.gridSigns` | `New.UpperBound.Objects.Parameters` | — |
| 2056 | `New.Data.gridWeight` | `New.UpperBound.Objects.Parameters` | — |
| 2057 | `New.Data.halfGap` | `New.Reduction.Data.AdmissibleData` | — |
| 2058 | `New.Data.harmonicY` | `New.UpperBound.Objects.RowChain` | — |
| 2066 | `New.Data.heckeAlgebra` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 2078 | `New.Data.heckeOperator` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 2083 | `New.Data.homX` | `New.UpperBound.Objects.Columns` | — |
| 2085 | `New.Data.ideleA` | `New.UpperBound.Objects.Rows` | — |
| 2089 | `New.Data.inclY` | `New.UpperBound.Objects.Rows` | — |
| 2090 | `New.Data.indexEquivY` | `New.UpperBound.Objects.Rows` | — |
| 2092 | `New.Data.indexEquivY.match_1` | `New.UpperBound.Objects.Rows` | — |
| 2095 | `New.Data.indicatorDatum` | `New.Derivatives.Sharpness.BoundAttained` | — |
| 2101 | `New.Data.instDecidableEqRowIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2104 | `New.Data.instFintypeChosenPlace` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2106 | `New.Data.instFintypeRowIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2111 | `New.Data.instOneMFoldTwist` | `New.Reduction.Data.LevelAndTwists` | — |
| 2113 | `New.Data.instOneTwist` | `New.Reduction.Data.LevelAndTwists` | — |
| 2124 | `New.Data.integralRamified` | `New.Reduction.ShortAndEnough` | — |
| 2128 | `New.Data.integralSourceForms` | `New.UpperBound.Divisibility.MarkedPrimes` | — |
| 2141 | `New.Data.invGainFactor` | `New.Reduction.ShortAndEnough` | — |
| 2150 | `New.Data.jetSize` | `New.Reduction.Data.AdmissibleData` | — |
| 2153 | `New.Data.k` | `New.Reduction.Data.AdmissibleData` | — |
| 2157 | `New.Data.keptColumns` | `New.UpperBound.Objects.Weights` | — |
| 2158 | `New.Data.lRatioProd` | `New.Determinant.Chain.Moduli` | — |
| 2165 | `New.Data.lastEntry` | `New.UpperBound.Objects.Weights` | — |
| 2166 | `New.Data.lastIndexEquiv` | `New.UpperBound.Objects.Columns` | — |
| 2168 | `New.Data.lastLevel` | `New.UpperBound.Objects.RowChain` | — |
| 2169 | `New.Data.lastLevelChar` | `New.UpperBound.Objects.RowChain` | — |
| 2172 | `New.Data.lastResidueLevel` | `New.UpperBound.Objects.RowChain` | — |
| 2173 | `New.Data.lastResidueLevel.match_1` | `New.UpperBound.Objects.RowChain` | — |
| 2174 | `New.Data.latticeScale` | `New.UpperBound.Objects.Rows` | — |
| 2182 | `New.Data.levelPlaces` | `New.UpperBound.Objects.Rows` | — |
| 2184 | `New.Data.levelPrime` | `New.Reduction.Data.AdmissibleData` | — |
| 2187 | `New.Data.levelRepresentation` | `New.Spanning.SecondMoment.SpanningTheorem` | — |
| 2189 | `New.Data.levelX` | `New.UpperBound.Objects.Columns` | — |
| 2193 | `New.Data.levelY` | `New.UpperBound.Objects.Rows` | — |
| 2194 | `New.Data.liftChar` | `New.Reduction.Data.LevelAndTwists` | — |
| 2195 | `New.Data.liftDeterminant` | `New.Determinant.Chain.NormOfChain` | — |
| 2200 | `New.Data.liftKernel` | `New.UpperBound.Objects.Columns` | — |
| 2203 | `New.Data.liftTamePart` | `New.Reduction.Data.LevelAndTwists` | — |
| 2204 | `New.Data.liftWeight` | `New.Reduction.Data.AdmissibleData` | — |
| 2205 | `New.Data.liftY` | `New.UpperBound.Objects.RowChain` | — |
| 2208 | `New.Data.localPrimeSum` | `New.UpperBound.Size.ShortColumns` | — |
| 2210 | `New.Data.localPrimeSumTotal` | `New.UpperBound.Size.ShortColumns` | — |
| 2211 | `New.Data.logB` | `New.Reduction.Data.AdmissibleData` | — |
| 2212 | `New.Data.logLevelTarget` | `New.Reduction.Data.LevelAndTwists` | — |
| 2216 | `New.Data.logX` | `New.Reduction.Data.AdmissibleData` | — |
| 2217 | `New.Data.logX₁` | `New.Reduction.Data.AdmissibleData` | — |
| 2226 | `New.Data.lowerChain` | `New.UpperBound.Objects.RowChain` | definition column R30 |
| 2229 | `New.Data.lowerChainAtLevel` | `New.UpperBound.Objects.RowChain` | — |
| 2235 | `New.Data.lowerChainUpTo` | `New.UpperBound.Objects.RowChain` | — |
| 2239 | `New.Data.m` | `New.Reduction.Data.AdmissibleData` | — |
| 2243 | `New.Data.mainAmount` | `New.Reduction.PrimeSums` | definition column R100 |
| 2245 | `New.Data.mainPrimeSum` | `New.Reduction.PrimeSums` | — |
| 2251 | `New.Data.n` | `New.Reduction.Data.AdmissibleData` | — |
| 2253 | `New.Data.natB` | `New.Reduction.Data.AdmissibleData` | — |
| 2254 | `New.Data.natX` | `New.Reduction.Data.AdmissibleData` | — |
| 2255 | `New.Data.natX₁` | `New.Reduction.Data.AdmissibleData` | — |
| 2261 | `New.Data.normalizedPoincare` | `New.Reduction.ShortAndEnough` | — |
| 2266 | `New.Data.offLevelGroup` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 2267 | `New.Data.offWeight` | `New.Reduction.Data.AdmissibleData` | — |
| 2268 | `New.Data.paramW` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2269 | `New.Data.paramX` | `New.UpperBound.Objects.Weights` | — |
| 2270 | `New.Data.paramY` | `New.UpperBound.Objects.Parameters` | — |
| 2271 | `New.Data.piM` | `New.Derivatives.Field.ChosenPlaces` | — |
| 2272 | `New.Data.piMBar` | `New.Reduction.Data.AdmissibleData` | — |
| 2273 | `New.Data.piN` | `New.Reduction.Data.AdmissibleData` | — |
| 2274 | `New.Data.piNIdele` | `New.UpperBound.Objects.Rows` | — |
| 2276 | `New.Data.piNPlaces` | `New.UpperBound.Objects.Columns` | — |
| 2279 | `New.Data.placeOfInt` | `New.Reduction.Data.AdmissibleData` | — |
| 2280 | `New.Data.poincare` | `New.Spanning.Unfolding.SeriesPeriod` | — |
| 2281 | `New.Data.poincareAt` | `New.UpperBound.Objects.PoincareMap` | definition column R30 |
| 2283 | `New.Data.poincareScale` | `New.Spanning.SecondMoment.SpanningTheorem` | — |
| 2284 | `New.Data.pointDatumY` | `New.UpperBound.Objects.Rows` | — |
| 2289 | `New.Data.posRank` | `New.Reduction.Data.AdmissibleData` | — |
| 2291 | `New.Data.primeSum` | `New.Reduction.Data.AdmissibleData` | — |
| 2295 | `New.Data.principalForms` | `New.UpperBound.Objects.Rows` | — |
| 2300 | `New.Data.principalHeckeSplit` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 2304 | `New.Data.principalRep` | `New.UpperBound.Objects.Rows` | — |
| 2308 | `New.Data.projectedPoincare` | `New.Reduction.ShortAndEnough` | — |
| 2310 | `New.Data.quotientRatio` | `New.Determinant.Chain.Moduli` | — |
| 2311 | `New.Data.q₁` | `New.Reduction.Data.AdmissibleData` | — |
| 2314 | `New.Data.r` | `New.Reduction.Data.AdmissibleData` | — |
| 2318 | `New.Data.ramifiedSourceForms` | `New.UpperBound.Size.ShortColumns` | definition column R30 |
| 2325 | `New.Data.reducedHalfGap` | `New.Reduction.Data.AdmissibleData` | — |
| 2326 | `New.Data.restrictToY` | `New.UpperBound.Objects.Columns` | — |
| 2331 | `New.Data.restrictToYOfEq` | `New.UpperBound.Objects.Columns` | — |
| 2332 | `New.Data.rootDisc` | `New.Reduction.Data.AdmissibleData` | — |
| 2334 | `New.Data.scaledInclusion` | `New.Reduction.ShortAndEnough` | — |
| 2338 | `New.Data.scaledPoincare` | `New.Spanning.SecondMoment.SpanningTheorem` | — |
| 2341 | `New.Data.scalingGenerator` | `New.UpperBound.Size.ShortColumns` | — |
| 2342 | `New.Data.seesawConst` | `New.Reduction.ShortAndEnough` | — |
| 2346 | `New.Data.shape` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2347 | `New.Data.shiftedWeight` | `New.Reduction.Data.AdmissibleData` | — |
| 2349 | `New.Data.signsW` | `New.UpperBound.Objects.LabelsAndIndexTypes` | definition column R126 |
| 2350 | `New.Data.signsY` | `New.UpperBound.Objects.Parameters` | definition column R30 |
| 2351 | `New.Data.singleLift` | `New.Determinant.Norms.AdjointThetaLift` | — |
| 2357 | `New.Data.smallNonsplitPrimes` | `New.UpperBound.Size.Estimates` | definition column R100 |
| 2359 | `New.Data.sortedParamY` | `New.UpperBound.Objects.Weights` | — |
| 2360 | `New.Data.sourceFormCoords` | `New.Spanning.Unfolding.FillingAdmissible` | — |
| 2371 | `New.Data.spaceW` | `New.UpperBound.Objects.Rows` | — |
| 2376 | `New.Data.spaceY` | `New.UpperBound.Objects.Rows` | — |
| 2380 | `New.Data.sphericalAlgebra` | `New.Spanning.Multiplicities.HeckeEigensystems` | — |
| 2388 | `New.Data.t` | `New.Reduction.Data.AdmissibleData` | — |
| 2389 | `New.Data.targetDim` | `New.UpperBound.Objects.Rows` | — |
| 2393 | `New.Data.targetForms` | `New.UpperBound.Objects.Rows` | — |
| 2394 | `New.Data.targetLattice` | `New.Reduction.IntegralTargetForms` | — |
| 2405 | `New.Data.targetParameter` | `New.Reduction.Data.LevelAndTwists` | — |
| 2408 | `New.Data.thetaKernelY` | `New.UpperBound.Objects.Rows` | — |
| 2409 | `New.Data.totalRemainder` | `New.Reduction.PrimeSums` | definition column R44, R97, R100, R179, R241 |
| 2411 | `New.Data.towerExp` | `New.Reduction.Data.AdmissibleData` | — |
| 2412 | `New.Data.translateDatum` | `New.UpperBound.Objects.Columns` | — |
| 2414 | `New.Data.turnRatio` | `New.Determinant.AuxiliaryForms.Turns` | — |
| 2420 | `New.Data.twelveSpace` | `New.Derivatives.Sharpness.BoundAttained` | — |
| 2421 | `New.Data.twelveTaylor` | `New.Derivatives.Sharpness.BoundAttained` | — |
| 2422 | `New.Data.twistModulus` | `New.UpperBound.Objects.Rows` | — |
| 2423 | `New.Data.unitarySignFrameY` | `New.Spanning.Bessel.FillingData` | — |
| 2425 | `New.Data.untwistedLiftChar` | `New.Reduction.Data.LevelAndTwists` | — |
| 2428 | `New.Data.weight` | `New.Reduction.Data.AdmissibleData` | — |
| 2429 | `New.Data.weightX` | `New.UpperBound.Objects.Weights` | — |
| 2430 | `New.Data.weightY` | `New.UpperBound.Objects.Weights` | — |
| 2433 | `New.Data.x` | `New.Reduction.Data.AdmissibleData` | — |
| 2435 | `New.Data.x₁` | `New.Reduction.Data.AdmissibleData` | — |
| 2437 | `New.Data.Θ` | `New.Determinant.Chain.NormOfChain` | — |
| 2439 | `New.Data.Φ` | `New.Reduction.Data.AdmissibleData` | — |
| 2440 | `New.Data.ϱ` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 2443 | `New.DescentPair.FormV` | `New.UpperBound.Objects.AuxiliaryPair` | definition column R126, R184 |
| 2444 | `New.DescentPair.HasLiftHeckePolynomial` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2445 | `New.DescentPair.IsOrthogonalToFalseLifts` | `New.OneLift.TestedForms` | — |
| 2447 | `New.DescentPair.W` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2448 | `New.DescentPair.blockDatum` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2454 | `New.DescentPair.charV` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2455 | `New.DescentPair.charW` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2456 | `New.DescentPair.chosenGLRep` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2464 | `New.DescentPair.colsMinus` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2465 | `New.DescentPair.colsPlus` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2466 | `New.DescentPair.columnCount` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2467 | `New.DescentPair.detExp` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2468 | `New.DescentPair.falseLiftsAt` | `New.OneLift.TestedForms` | — |
| 2469 | `New.DescentPair.fockDatum` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2475 | `New.DescentPair.fockPoly` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2477 | `New.DescentPair.formAction` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2481 | `New.DescentPair.groupAlgAction` | `New.OneLift.TestedForms` | — |
| 2484 | `New.DescentPair.heckePolyOnForms` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2486 | `New.DescentPair.incl` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2488 | `New.DescentPair.levelChar` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2490 | `New.DescentPair.liftHeckeRoot` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2492 | `New.DescentPair.numbering` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2493 | `New.DescentPair.pairThetaKernel` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2494 | `New.DescentPair.paramV` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2495 | `New.DescentPair.rankDiff` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2496 | `New.DescentPair.residueBlockDatum` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2497 | `New.DescentPair.residueLevelChar` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2501 | `New.DescentPair.signs` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2502 | `New.DescentPair.tamePart` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2503 | `New.DescentPair.tensorPoly` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2504 | `New.DescentPair.thetaLift` | `New.Determinant.Norms.AdjointThetaLift` | definition column R126, R184 |
| 2510 | `New.DescentPair.toLevelPlaces` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2511 | `New.DescentPair.u1Char` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 2514 | `New.DiscreteSeries.SignFrame.matrix` | `Lib.Weil.Periods.Grading` | — |
| 2516 | `New.DiscreteSeries.UnitarySignFrame.toSignFrame` | `New.Spanning.Bessel.LargeFunction` | — |
| 2517 | `New.DiscreteSeries.besselAverage` | `New.Spanning.Bessel.Average` | — |
| 2518 | `New.DiscreteSeries.besselBallVolume` | `New.Spanning.Bessel.LargeFunction` | — |
| 2521 | `New.DiscreteSeries.besselIntegrand` | `New.Spanning.Bessel.Average` | — |
| 2525 | `New.DiscreteSeries.besselPairHom` | `New.Spanning.Bessel.LargeFunction` | — |
| 2532 | `New.DiscreteSeries.besselValueRep` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 2541 | `New.DiscreteSeries.frameEquiv` | `Lib.Weil.Periods.Grading` | — |
| 2546 | `New.DiscreteUnits` | `Lib.ClassField.Places.GaloisDefs` | definition column R58, R190 |
| 2547 | `New.DiscreteUnits.ofBase` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 2551 | `New.DoubleCosets` | `Lib.Adelic.Hecke.Basic` | — |
| 2554 | `New.EmbeddedNumberField.toAlgebra` | `Lib.ClassField.Places.DecompositionCompletion` | — |
| 2556 | `New.Exchange.IsConjKernelPair` | `Lib.Weil.Seesaw` | — |
| 2557 | `New.Exchange.IsEdgeFamily` | `Lib.Weil.Seesaw` | definition column R150 |
| 2560 | `New.Exchange.IsTameFor` | `Lib.ClassField.HeckeCharacter.TameModulus` | definition column R149, R150 |
| 2562 | `New.Exchange.lValueProd` | `Lib.SiegelWeil.Tower.FiniteTateIntegral` | definition column R149 |
| 2563 | `New.Exchange.modLift` | `Lib.Weil.Seesaw` | — |
| 2570 | `New.Exchange.modTransposedLift` | `Lib.Weil.Seesaw` | — |
| 2571 | `New.Exchange.negCount` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R76, R91, R216 |
| 2573 | `New.Exponents` | `New.UpperBound.ElementaryDivisors.TwistingData` | definition column R37, R72, R99 |
| 2575 | `New.Filling.BesselCoord` | `New.Spanning.Unfolding.Setup` | — |
| 2576 | `New.Filling.CharsAgree` | `New.Spanning.Unfolding.Terms` | — |
| 2578 | `New.Filling.Classes` | `New.Spanning.Unfolding.Setup` | — |
| 2582 | `New.Filling.Fits.cutBessel` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2585 | `New.Filling.Fits.finiteEquiv` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2589 | `New.Filling.Fits.poincareMap` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2596 | `New.Filling.Fits.realHomeomorph` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2599 | `New.Filling.Fits.sourceFormCoords` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2608 | `New.Filling.Fits.weylBesselEquiv` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2610 | `New.Filling.FrameVector` | `New.Spanning.Unfolding.Climbing` | — |
| 2611 | `New.Filling.G` | `New.Spanning.Unfolding.Setup` | — |
| 2612 | `New.Filling.GFin` | `New.Spanning.Unfolding.Setup` | — |
| 2615 | `New.Filling.HasAmplitudeBlocks` | `New.Spanning.Unfolding.Moments` | — |
| 2622 | `New.Filling.IsOpenElement` | `New.Spanning.Unfolding.Climbing` | — |
| 2624 | `New.Filling.M` | `New.Spanning.Unfolding.Setup` | — |
| 2626 | `New.Filling.N` | `New.Spanning.Unfolding.Setup` | — |
| 2627 | `New.Filling.ResidueGL` | `New.Spanning.Unfolding.Setup` | — |
| 2628 | `New.Filling.adelicToFin` | `New.Spanning.Unfolding.Setup` | — |
| 2632 | `New.Filling.adelicToInf` | `New.Spanning.Unfolding.Setup` | — |
| 2639 | `New.Filling.amplitude` | `New.Spanning.Unfolding.Setup` | — |
| 2640 | `New.Filling.amplitudeSum` | `New.Spanning.Unfolding.Setup` | — |
| 2641 | `New.Filling.b` | `New.Spanning.Unfolding.Setup` | — |
| 2642 | `New.Filling.basisScale` | `New.Spanning.Unfolding.Setup` | — |
| 2643 | `New.Filling.basisScaleGL` | `New.Spanning.Unfolding.Setup` | — |
| 2645 | `New.Filling.besselDegree` | `New.Spanning.Unfolding.Setup` | — |
| 2646 | `New.Filling.besselFn` | `New.Spanning.Unfolding.Setup` | — |
| 2647 | `New.Filling.besselKernel` | `New.Spanning.Unfolding.Setup` | — |
| 2648 | `New.Filling.besselSystem` | `New.Spanning.Unfolding.Setup` | — |
| 2649 | `New.Filling.chosenPlaces` | `New.Spanning.Unfolding.Setup` | — |
| 2653 | `New.Filling.classCutoff` | `New.Spanning.Unfolding.Setup` | — |
| 2656 | `New.Filling.classRep` | `New.Spanning.Unfolding.Setup` | — |
| 2657 | `New.Filling.classUnipotent` | `New.Spanning.Unfolding.Setup` | — |
| 2659 | `New.Filling.classUnipotent₀` | `New.Spanning.Unfolding.Setup` | — |
| 2661 | `New.Filling.deltaE` | `New.Spanning.Unfolding.Setup` | — |
| 2662 | `New.Filling.fintypeChosen` | `New.Spanning.Unfolding.Setup` | — |
| 2663 | `New.Filling.fixer` | `New.Spanning.Unfolding.Climbing` | — |
| 2665 | `New.Filling.frameProducts` | `New.Spanning.Unfolding.Setup` | — |
| 2668 | `New.Filling.frameScaleProd` | `New.Spanning.Unfolding.Setup` | — |
| 2669 | `New.Filling.frameScaleSq` | `New.Spanning.Unfolding.Setup` | — |
| 2672 | `New.Filling.idOrInvAdjoint` | `New.Spanning.Unfolding.BesselLevelStructure` | — |
| 2673 | `New.Filling.ideleM` | `New.Spanning.Unfolding.Setup` | — |
| 2675 | `New.Filling.identitySecondMoment` | `New.Spanning.Unfolding.Setup` | — |
| 2676 | `New.Filling.inclHFin` | `New.Spanning.Unfolding.Setup` | — |
| 2678 | `New.Filling.instFintypeClasses` | `New.Spanning.Unfolding.Setup` | — |
| 2680 | `New.Filling.instFintypeResidueGL` | `New.Spanning.Unfolding.AmplitudeSums` | — |
| 2682 | `New.Filling.invAdjoint` | `New.Spanning.Unfolding.BesselLevelStructure` | — |
| 2684 | `New.Filling.isotropicSpan` | `New.Spanning.Unfolding.Link` | — |
| 2685 | `New.Filling.latticeMiddle` | `New.Spanning.Unfolding.Setup` | — |
| 2686 | `New.Filling.latticeStabilizer` | `New.Spanning.Unfolding.Setup` | — |
| 2687 | `New.Filling.levelPrime` | `New.Spanning.Unfolding.Setup` | — |
| 2688 | `New.Filling.linkSecondMoment` | `New.Spanning.RemainingTerms.Size` | — |
| 2692 | `New.Filling.mainSecondMoment` | `New.Spanning.Unfolding.Setup` | — |
| 2694 | `New.Filling.piN` | `New.Spanning.Unfolding.Setup` | — |
| 2695 | `New.Filling.principalLevel` | `New.Spanning.Unfolding.Setup` | — |
| 2696 | `New.Filling.ratMiddle` | `New.Spanning.Unfolding.Setup` | — |
| 2697 | `New.Filling.ratToAdelic` | `New.Spanning.Unfolding.Setup` | — |
| 2700 | `New.Filling.ratToFin` | `New.Spanning.Unfolding.Setup` | — |
| 2701 | `New.Filling.ratToInf` | `New.Spanning.Unfolding.Setup` | — |
| 2703 | `New.Filling.ratTriangle` | `New.Spanning.Unfolding.Setup` | — |
| 2704 | `New.Filling.realM` | `New.Spanning.Unfolding.Setup` | — |
| 2706 | `New.Filling.reducedImage` | `New.Spanning.Unfolding.Setup` | — |
| 2707 | `New.Filling.reducedIndicator` | `New.Spanning.Unfolding.Setup` | — |
| 2709 | `New.Filling.reducedPoints` | `New.Spanning.Unfolding.Setup` | — |
| 2710 | `New.Filling.reduction` | `New.Spanning.Unfolding.Setup` | — |
| 2713 | `New.Filling.remainingTerms` | `New.Spanning.Unfolding.TermStructure` | — |
| 2714 | `New.Filling.scaleAt` | `Lib.General.Groups.BesselGroups` | — |
| 2715 | `New.Filling.secondMoment` | `New.Spanning.RemainingTerms.Size` | — |
| 2717 | `New.Filling.selfDualChar` | `New.Spanning.Unfolding.Setup` | — |
| 2718 | `New.Filling.sourceDim` | `New.Spanning.Unfolding.Setup` | — |
| 2719 | `New.Filling.sourceLevel` | `New.Spanning.Unfolding.Setup` | — |
| 2720 | `New.Filling.stdPrincipalLevel` | `New.Spanning.Unfolding.PoincareSeries` | — |
| 2722 | `New.Filling.termDisc` | `New.Spanning.Unfolding.Setup` | — |
| 2725 | `New.Filling.termsOver` | `New.Spanning.Unfolding.Setup` | — |
| 2726 | `New.Filling.toLatticeBasis` | `New.Spanning.Unfolding.Setup` | — |
| 2728 | `New.Filling.translateByClassReps` | `New.Spanning.Unfolding.Setup` | — |
| 2729 | `New.Filling.unipotentChar` | `New.Spanning.Unfolding.Setup` | — |
| 2730 | `New.Filling.unipotentCovolume` | `New.Spanning.Unfolding.Setup` | — |
| 2731 | `New.Filling.vectorFixer` | `New.Spanning.Unfolding.Climbing` | — |
| 2736 | `New.FinComplexSpace.toNormedAddCommGroup` | `Lib.Shimura.ComplexTheta.AppellHumbertData` | — |
| 2737 | `New.FinComplexSpace.toNormedSpace` | `Lib.Shimura.ComplexTheta.AppellHumbertData` | — |
| 2738 | `New.FinPlace` | `Lib.Adelic.Adeles.Basic` | definition column R27, R38, R60, R68, R89, R110, R115, R125, R148, R150, R151, R153, R158, R163, R185, R194, R204, R221, R223, R224, R226, L-New.FinPlace.exists_natCast_mem, L-New.QuadField.prime_inert_or_eq_mul, L-New.QuadField.q_eq_iff_chiK_ne_neg_one |
| 2739 | `New.FinPlace.IsSplit` | `Lib.Adelic.Adeles.Basic` | definition column R68, R100, R115, R148, R185 |
| 2740 | `New.FinPlace.below` | `Lib.Adelic.Adeles.Basic` | — |
| 2741 | `New.FinPlace.comap` | `Lib.Adelic.Adeles.Basic` | — |
| 2743 | `New.FinPlace.q` | `Lib.Adelic.Adeles.Basic` | — |
| 2745 | `New.FitsRanks` | `Lib.GLn.SchurModule.Basic` | definition column R96, R113, R132 |
| 2746 | `New.Floors.FloorGroups.floorOf` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | — |
| 2747 | `New.Floors.FloorGroups.floorOf._sparseCasesOn_1` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | — |
| 2748 | `New.Floors.FloorGroups.floorOf.match_1` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | — |
| 2749 | `New.Floors.hyperbolicGram` | `Lib.General.Groups.BesselGroups` | — |
| 2750 | `New.Fock.blockMatrix` | `Lib.Weil.Fock.Basic` | — |
| 2752 | `New.Fock.blockU` | `Lib.Weil.Fock.Basic` | — |
| 2757 | `New.Fock.fockSpace` | `Lib.Weil.Fock.Basic` | definition column R110 |
| 2760 | `New.Fock.holomorphicCoord` | `Lib.Weil.Fock.Basic` | — |
| 2778 | `New.Fock.normalizedVolume` | `Lib.General.Analysis.GaussianIntegral` | — |
| 2780 | `New.Fock.pairHom` | `Lib.Weil.Fock.OscillatorPair` | — |
| 2783 | `New.Fock.polyVector` | `Lib.Weil.Fock.Basic` | definition column R67, R87, R138 |
| 2786 | `New.Fock.posProj` | `Lib.Weil.Fock.Basic` | — |
| 2787 | `New.Fock.realAction` | `Lib.Weil.Fock.Basic` | — |
| 2793 | `New.Fock.realHeisenberg` | `Lib.Weil.Fock.Basic` | — |
| 2800 | `New.Fock.realMultiplier` | `Lib.Weil.Fock.Basic` | definition column R229 |
| 2802 | `New.Fock.realVac` | `Lib.Weil.Fock.Basic` | — |
| 2803 | `New.Fock.realWeil` | `Lib.Weil.Fock.Basic` | — |
| 2806 | `New.Fock.vacVector` | `Lib.Weil.Fock.Basic` | — |
| 2809 | `New.FockDualPair.std` | `Lib.DiscreteSeries.Theta.FockDualPair` | — |
| 2811 | `New.FrobeniusCycle.P` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2812 | `New.FrobeniusCycle.defectConditions` | `New.UpperBound.ElementaryDivisors.TwistingData` | definition column R37, R72, R99 |
| 2813 | `New.FrobeniusCycle.defectWeight` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2814 | `New.FrobeniusCycle.embedding` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2815 | `New.FrobeniusCycle.frobExp` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2817 | `New.FrobeniusCycle.isEven` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2818 | `New.FrobeniusCycle.letterMatrix` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2821 | `New.FrobeniusCycle.letterRep` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2824 | `New.FrobeniusCycle.p` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2825 | `New.FrobeniusCycle.q` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2826 | `New.FrobeniusCycle.rootVar` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2827 | `New.FrobeniusCycle.translatesIn` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 2832 | `New.FullOrCut.casesOn` | `New.Spanning.Bessel.Basic` | — |
| 2836 | `New.FullOrCut.select` | `New.Spanning.Bessel.Basic` | — |
| 2837 | `New.FullOrCut.select.match_1` | `New.Spanning.Bessel.Basic` | — |
| 2838 | `New.G` | `Lib.Adelic.Unitary.Defs` | definition column R126 |
| 2839 | `New.G.adeleMatrix` | `Lib.Adelic.Unitary.Defs` | definition column R83 |
| 2840 | `New.G.det` | `Lib.Weil.DualPair.Defs` | — |
| 2842 | `New.G.onHom` | `Lib.Weil.DualPair.Defs` | — |
| 2847 | `New.G.toUnitary` | `Lib.Adelic.Unitary.Defs` | — |
| 2861 | `New.GInf` | `Lib.Adelic.Unitary.Defs` | definition column R24, R30, R47, R53, R81, R82, R94, R95, R109, R125, R126, R144, R150, R150, R152, R161, R170, R202, R234 |
| 2863 | `New.GL.MixedCartanEmbedding.matrix` | `Lib.GLn.Dual` | — |
| 2864 | `New.GL.alternant` | `Lib.GLn.SchurModule.Basic` | — |
| 2865 | `New.GL.nablaCombination` | `Lib.GLn.SchurModule.Basic` | — |
| 2866 | `New.GalRep` | `Lib.GaloisRep.Main.LocalConditions` | definition column R160 |
| 2868 | `New.GaloisRep.Attached._auto_1` | `Lib.GaloisRep.Main.AttachedRepresentations` | — |
| 2869 | `New.GaloisRep.IsGoodAt` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2871 | `New.GaloisRep.IsSphericalAbove` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2872 | `New.GaloisRep.IsSplitPrimeToDisc` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 2873 | `New.GaloisRep.JumpsRelAt` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2882 | `New.GaloisRep.OccursIn` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2884 | `New.GaloisRep.PadicPlaceEmbedding.e` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2885 | `New.GaloisRep.PadicPlaceEmbedding.toOverGp` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2886 | `New.GaloisRep.PolyKillsAt` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2887 | `New.GaloisRep.decompRep` | `Lib.GaloisRep.Main.LocalConditions` | — |
| 2888 | `New.GaugeLe` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 2889 | `New.Gf` | `Lib.Adelic.Unitary.Defs` | — |
| 2890 | `New.Gf.atPlace` | `Lib.Adelic.Unitary.Defs` | definition column R68 |
| 2891 | `New.Gf.supportedOn` | `Lib.Adelic.Unitary.Defs` | definition column R125 |
| 2892 | `New.Gf.trivialOn` | `Lib.Adelic.Unitary.Defs` | — |
| 2893 | `New.Gp` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 2895 | `New.Grading.besselGroup` | `Lib.Weil.Periods.Grading` | definition column R30 |
| 2897 | `New.Grading.besselMeasure` | `Lib.Weil.Periods.BesselIntegral` | definition column R30 |
| 2904 | `New.Grading.genericConst` | `Lib.Weil.Periods.Grading` | — |
| 2905 | `New.Grading.gradeOf` | `Lib.Weil.Periods.Grading` | — |
| 2906 | `New.Grading.inclX` | `Lib.Weil.Periods.Grading` | — |
| 2914 | `New.Grading.indexEquiv` | `Lib.Weil.Periods.Grading` | — |
| 2915 | `New.Grading.leviPart` | `Lib.Weil.Periods.Equivariant` | — |
| 2919 | `New.Grading.ratBessel` | `Lib.Weil.Periods.Grading` | — |
| 2920 | `New.Grading.shift` | `Lib.Weil.Periods.Grading` | — |
| 2921 | `New.Grading.sourceFn` | `Lib.Weil.Periods.Equivariant` | — |
| 2926 | `New.Grading.unipotent` | `Lib.Weil.Periods.Grading` | — |
| 2927 | `New.Grading.unipotentChar` | `Lib.Weil.Periods.Equivariant` | — |
| 2929 | `New.H2` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 2930 | `New.HCParam` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R18, R67, R85, R105, R106, R127, R138, R181 |
| 2932 | `New.HCParam.HasLargeGap` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R106 |
| 2933 | `New.HCParam.dsCoeff` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R106 |
| 2934 | `New.HCParam.dsCoeffInFrame` | `Lib.Weil.Periods.Grading` | — |
| 2935 | `New.HCParam.dsKernel` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 2936 | `New.HCParam.flenstedJensen` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 2937 | `New.HCParam.formalDegree` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 2938 | `New.HCParam.kTypeNormSq` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 2939 | `New.HCParam.lowestKType` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R106, R181 |
| 2940 | `New.Hall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2941 | `New.Hall.brauerLift` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2943 | `New.Hall.constOne` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2944 | `New.Hall.evalGL` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2947 | `New.Hall.greenCuspidal` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2948 | `New.Hall.moebius` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2949 | `New.Hall.mulMoebius` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2950 | `New.Hall.rankPart` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 2952 | `New.HasHeckePolyAt` | `Lib.GaloisRep.Main.Defs` | definition column R60, R158 |
| 2954 | `New.HasHeckePolynomial` | `Lib.Weil.Unramified.SplitHecke` | — |
| 2961 | `New.HasNormalForm` | `New.Derivatives.Divisibility.NormalForm` | — |
| 2965 | `New.HasQuadSubfield.toAlgebra` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 2967 | `New.HeckeChar` | `Lib.ClassField.HeckeCharacter.Basic` | definition column R111 |
| 2968 | `New.HeckeChar.atUniformizer` | `Lib.ClassField.HeckeCharacter.Basic` | — |
| 2969 | `New.HeckeChar.finPart` | `Lib.ClassField.HeckeCharacter.Basic` | definition column R115, R148, R185 |
| 2972 | `New.HeightLe` | `New.Reduction.Lattices.Heights` | definition column R45, R92 |
| 2987 | `New.Heisenberg.IsVacuum.Model` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 2988 | `New.Heisenberg.IsVacuum.heisenbergOp` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 2989 | `New.Heisenberg.IsVacuum.heisenbergRep` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3011 | `New.Heisenberg.IsVacuum.kernelIntegral` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3021 | `New.Heisenberg.IsVacuum.modelSubmodule` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3025 | `New.Heisenberg.IsVacuum.toL1` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3036 | `New.Heisenberg.IsVacuum.vacElem` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3038 | `New.Heisenberg.IsVacuum.weilOp` | `Lib.Weil.Construction.WeilOperators` | — |
| 3047 | `New.Heisenberg.IsVacuum.weilRep` | `Lib.Weil.Construction.WeilOperators` | — |
| 3052 | `New.Heisenberg.MultiplierAction.Δ` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3054 | `New.Heisenberg.OrthogonalSum.equiv` | `Lib.Weil.Construction.WeilOperators` | — |
| 3057 | `New.Heisenberg.Rep.integrated` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3060 | `New.Heisenberg.Rep.left` | `Lib.Weil.Construction.WeilOperators` | — |
| 3065 | `New.Heisenberg.Rep.moveBy` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3069 | `New.Heisenberg.Rep.ρ` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3070 | `New.Heisenberg.instAddCommGroupModel` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3071 | `New.Heisenberg.instAddCommGroupModel._aux_1` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3072 | `New.Heisenberg.instAddCommGroupModel._aux_12` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3073 | `New.Heisenberg.instAddCommGroupModel._aux_14` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3074 | `New.Heisenberg.instAddCommGroupModel._aux_16` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3075 | `New.Heisenberg.instAddCommGroupModel._aux_3` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3076 | `New.Heisenberg.instAddCommGroupModel._aux_8` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3088 | `New.Heisenberg.instModuleComplexModel` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3089 | `New.Heisenberg.instModuleComplexModel._aux_1` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3096 | `New.Heisenberg.instNormedAddCommGroupModel` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3099 | `New.Heisenberg.instNormedSpaceComplexModel` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3102 | `New.Heisenberg.β` | `Lib.Weil.Construction.HeisenbergModel` | — |
| 3103 | `New.IsAllowedPolynomial` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 3104 | `New.IsAuxiliary` | `New.Congruences.Selmer.AuxiliaryPrimes` | — |
| 3106 | `New.IsBadPrime` | `Lib.Analytic.QuadraticTwist` | definition column R62, R159, L-New.zero_density_quadTwist |
| 3107 | `New.IsCentralProj` | `Lib.General.Groups.CharacterTheory` | — |
| 3108 | `New.IsClassFunction` | `Lib.General.Groups.CharacterTheory` | — |
| 3109 | `New.IsClassOfInvariant` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3110 | `New.IsComplexConj` | `Lib.ClassField.Places.GaloisDefs` | — |
| 3114 | `New.IsCutoff` | `Lib.Adelic.QuotientMeasure.Basic` | definition column R52, R93, R137 |
| 3115 | `New.IsDualFamily.quotMeasurableSpace` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 3117 | `New.IsEigenform` | `Lib.GaloisRep.Main.Defs` | — |
| 3118 | `New.IsFrob` | `Lib.ClassField.Places.GaloisDefs` | definition column R58, R175, R190, R207, R219 |
| 3120 | `New.IsHCParam` | `Lib.GLn.SchurModule.SchurOrthogonality` | definition column R102, R114, R139 |
| 3121 | `New.IsHeckeOfType` | `Lib.ClassField.HeckeL.EulerProduct` | definition column R153, R163, R224, R226 |
| 3122 | `New.IsHeckeOfType.toAlgebraic` | `Lib.ClassField.HeckeCharacter.AlgebraicValues` | — |
| 3131 | `New.IsLabel` | `Lib.LocalGL.Green.TauFunctions` | — |
| 3133 | `New.IsLiftWeight` | `Lib.Weil.CompactLift.ThetaKernelDefs` | definition column R102, R114, R139 |
| 3134 | `New.IsLocalArtin` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3135 | `New.IsNearIsometry` | `New.Spanning.SecondMoment.FewTranslates` | definition column R238, R239 |
| 3137 | `New.IsOntoUpToColength` | `New.Reduction.Lattices.Colength` | — |
| 3142 | `New.IsPlaceOver` | `Lib.ClassField.Places.GaloisDefs` | — |
| 3144 | `New.IsPlaceOver.tameGenerator` | `Lib.ClassField.Local.ArtinMap` | definition column R160, R182 |
| 3145 | `New.IsPolar` | `Lib.Analytic.EntireLFunction` | definition column L-New.IsPolar.landau |
| 3149 | `New.IsPrimitivePolynomial` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 3152 | `New.IsSaturating` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 3153 | `New.IsShort` | `New.UpperBound.Size.ShortColumns` | — |
| 3154 | `New.IsSpread` | `New.Spanning.SecondMoment.FewTranslates` | definition column R238, R239 |
| 3156 | `New.IsTableauBasis` | `Lib.GLn.SchurModule.Basic` | — |
| 3158 | `New.IsUniformiser` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3161 | `New.Kernel.jetMap` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 3162 | `New.Kernel.lift` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 3174 | `New.Kernel.ω` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 3180 | `New.LevelPlaces.ChosenGL` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 3181 | `New.LevelPlaces.ChosenIndex` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3182 | `New.LevelPlaces.LevelForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3183 | `New.LevelPlaces.LevelForm.ValueIndex` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3189 | `New.LevelPlaces.LevelForm.innerAt` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3200 | `New.LevelPlaces.LevelForm.integralForms` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3204 | `New.LevelPlaces.LevelForm.normSqAt` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3206 | `New.LevelPlaces.LevelForm.toSmoothForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3207 | `New.LevelPlaces.LevelForm.valueCoord` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3208 | `New.LevelPlaces.LevelForm.valueMetric` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3209 | `New.LevelPlaces.TwistIndex` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3210 | `New.LevelPlaces.chosenPlace` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3211 | `New.LevelPlaces.fintypeChosen` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3212 | `New.LevelPlaces.fintypeTwist` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3213 | `New.LevelPlaces.instAddCommGroupLevelForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3214 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_1` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3215 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_12` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3216 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_14` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3217 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_16` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3218 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_3` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3219 | `New.LevelPlaces.instAddCommGroupLevelForm._aux_8` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3231 | `New.LevelPlaces.instInnerProductSpaceComplexLevelForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3232 | `New.LevelPlaces.instModuleComplexLevelForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3233 | `New.LevelPlaces.instModuleComplexLevelForm._aux_1` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3240 | `New.LevelPlaces.instNormedAddCommGroupLevelForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3246 | `New.LevelPlaces.levelModulus` | `Lib.General.Algebra.LevelModulus` | — |
| 3251 | `New.LevelPlaces.placeAt` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3252 | `New.LevelPlaces.places` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3253 | `New.LevelPlaces.twistPlace` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3255 | `New.Lift.GalLattice.Carrier` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3256 | `New.Lift.GalLattice.addCommGroup` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3259 | `New.Lift.GalLattice.moduleO` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3260 | `New.Lift.GalLattice.moduleZp` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3261 | `New.Lift.GalLattice.tateDual` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3268 | `New.Lift.GalLattice.tensor` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3274 | `New.Lift.GalLattice.ρ` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3275 | `New.Lift.InClass` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3282 | `New.Lift.IsTameType` | `New.Congruences.Lifting.CupOrthogonalityBounds` | — |
| 3284 | `New.Lift.Pairing.IsCupCoboundary` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3286 | `New.Lift.Pairing.exponent` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3287 | `New.Lift.Pairing.integralForm` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3288 | `New.Lift.Pairing.modPairing` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3297 | `New.Lift.Pairing.toZp` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3298 | `New.Lift.cupOrthogonal` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3302 | `New.Lift.dualDefect` | `Lib.ClassField.LocalDuality.CrystallineDuality` | — |
| 3303 | `New.LocField` | `Lib.Adelic.Adeles.Basic` | definition column R38, R68, R223 |
| 3304 | `New.LocInt` | `Lib.Adelic.Adeles.Basic` | — |
| 3305 | `New.LocProd` | `Lib.Adelic.Adeles.LocalFactors` | — |
| 3306 | `New.MatrixPoly` | `Lib.GLn.SchurModule.Basic` | — |
| 3309 | `New.Modulus.ResidueRing` | `Lib.Weil.DualPair.Defs` | definition column R126, R149, R150, R150 |
| 3310 | `New.Modulus.charOfTamePart` | `Lib.ClassField.HeckeCharacter.TameModulus` | — |
| 3316 | `New.Modulus.generator` | `Lib.Weil.DualPair.Defs` | — |
| 3317 | `New.Modulus.ideal` | `Lib.Weil.DualPair.Defs` | — |
| 3318 | `New.Modulus.instDecidableEqResidueRing` | `Lib.Weil.DualPair.Defs` | — |
| 3319 | `New.Modulus.instFintypeResidueRing` | `Lib.Weil.DualPair.Defs` | — |
| 3321 | `New.Modulus.liftFn` | `Lib.Weil.DualPair.Defs` | — |
| 3325 | `New.Modulus.places` | `Lib.Weil.DualPair.Defs` | — |
| 3326 | `New.Modulus.reduction` | `Lib.Weil.DualPair.Defs` | — |
| 3330 | `New.Monomials` | `Lib.GLn.SchurModule.Basic` | — |
| 3331 | `New.OC` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 3336 | `New.PadicField.toNormedAlgebra` | `Lib.General.Algebra.AdicCompletion` | — |
| 3339 | `New.PadicIntegerRing.toAlgebra` | `Lib.General.Algebra.FittingIdealsAndLengths` | — |
| 3341 | `New.PadicIso.ιℓ` | `Lib.General.Algebra.AdicCompletion` | — |
| 3344 | `New.PadicPlace.ofIso` | `New.OneLift.TestedForms` | — |
| 3347 | `New.PadicPlace.ιₚ` | `Lib.General.Algebra.AdicCompletion` | — |
| 3348 | `New.PairFock` | `Lib.Weil.DualPair.WeilAction` | definition column R76, R91, R216 |
| 3350 | `New.Parameters.E` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3364 | `New.Parameters.IsSparse` | `New.Reduction.Data.AdmissibleData` | — |
| 3366 | `New.Parameters.K` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3368 | `New.Parameters.areaScale` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3370 | `New.Parameters.betaKInE` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3372 | `New.Parameters.bigOmega` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3378 | `New.Parameters.chowlaSelbergUnit` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3386 | `New.Parameters.cmCurve` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3388 | `New.Parameters.cmPeriod` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3391 | `New.Parameters.constantBound` | `New.Reduction.Data.AdmissibleData` | — |
| 3396 | `New.Parameters.d` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3398 | `New.Parameters.deltaE` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3399 | `New.Parameters.differentGenPhase` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3416 | `New.Parameters.galOfPlace` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3419 | `New.Parameters.instAlgebraSubtypeComplexMemIntermediateFieldRatKE` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3420 | `New.Parameters.instAlgebraSubtypeComplexMemIntermediateFieldRatKE._aux_1` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3421 | `New.Parameters.instAlgebraSubtypeComplexMemIntermediateFieldRatKE._aux_3` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3424 | `New.Parameters.instCMTypeE` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3429 | `New.Parameters.instCommGroupΦ` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3437 | `New.Parameters.instFieldE` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3438 | `New.Parameters.instFieldE._aux_1` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3439 | `New.Parameters.instFieldE._aux_13` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3440 | `New.Parameters.instFieldE._aux_15` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3441 | `New.Parameters.instFieldE._aux_20` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3442 | `New.Parameters.instFieldE._aux_28` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3443 | `New.Parameters.instFieldE._aux_3` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3444 | `New.Parameters.instFieldE._aux_32` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3445 | `New.Parameters.instFieldE._aux_34` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3446 | `New.Parameters.instFieldE._aux_36` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3447 | `New.Parameters.instFieldE._aux_43` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3448 | `New.Parameters.instFieldE._aux_48` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3449 | `New.Parameters.instFieldE._aux_50` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3450 | `New.Parameters.instFieldE._aux_52` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3451 | `New.Parameters.instFieldE._aux_59` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3452 | `New.Parameters.instFieldE._aux_61` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3453 | `New.Parameters.instFieldE._aux_66` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3454 | `New.Parameters.instFieldE._aux_70` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3455 | `New.Parameters.instFieldE._aux_8` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3498 | `New.Parameters.instWeilDataE` | `New.Derivatives.Field.WeilData` | — |
| 3509 | `New.Parameters.intVacuum` | `New.Derivatives.Vacuum.IntegralVacuum` | — |
| 3513 | `New.Parameters.jetScale` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3514 | `New.Parameters.logLevelMin` | `New.Reduction.Data.AdmissibleData` | — |
| 3520 | `New.Parameters.partner` | `New.Derivatives.FormalGroup.ThetaProducts` | — |
| 3521 | `New.Parameters.periodFactor` | `New.Derivatives.Vacuum.TightFrames` | — |
| 3524 | `New.Parameters.placeClass` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3528 | `New.Parameters.placeMulEquiv` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3531 | `New.Parameters.placeOfInt` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3534 | `New.Parameters.q₀` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3535 | `New.Parameters.q₁` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3537 | `New.Parameters.q₂` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3539 | `New.Parameters.relDifferentGen` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3542 | `New.Parameters.sqrtNegDInE` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3545 | `New.Parameters.toCycloField` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3559 | `New.Parameters.vacuumBoundConst` | `New.Derivatives.Vacuum.IntegralVacuum` | — |
| 3565 | `New.Parameters.vacuumRoot` | `New.Derivatives.Field.WeilData` | — |
| 3566 | `New.Parameters.vacuumScale` | `New.Derivatives.Vacuum.IntegralVacuum` | — |
| 3568 | `New.Parameters.zetaInt` | `New.Derivatives.Field.PrimeDecomposition` | — |
| 3570 | `New.Parameters.Φ` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3571 | `New.Parameters.α` | `New.Derivatives.Field.WeilData` | — |
| 3574 | `New.Parameters.ζ` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 3575 | `New.Period.Ainf` | `Lib.PadicHodge.PeriodRings.Ainf` | definition column R39, R141, R142, R143 |
| 3576 | `New.Period.Amax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3577 | `New.Period.Amax.xiDivP` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3579 | `New.Period.BPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | definition column R141 |
| 3580 | `New.Period.Bmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3581 | `New.Period.Dpcris` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3582 | `New.Period.FrobGal` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3583 | `New.Period.FrobGal.galAct` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3584 | `New.Period.HasJumps` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3585 | `New.Period.IsAdmissible` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3588 | `New.Period.IsCrystalline` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3589 | `New.Period.IsKilledBy` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3590 | `New.Period.IsPotentiallyCrystalline` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3591 | `New.Period.IsWeilPair` | `Lib.PadicHodge.Crystalline.Basic` | definition column R79 |
| 3592 | `New.Period.OFlat` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3596 | `New.Period.OverGp.toGp` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3598 | `New.Period.PadicRep.Index` | `Lib.PadicHodge.Limit.CrystallineLimit` | — |
| 3599 | `New.Period.PadicRep.decEqIndex` | `Lib.PadicHodge.Limit.CrystallineLimit` | — |
| 3600 | `New.Period.PadicRep.fintypeIndex` | `Lib.PadicHodge.Limit.CrystallineLimit` | — |
| 3601 | `New.Period.PadicRep.rep` | `Lib.PadicHodge.Limit.CrystallineLimit` | — |
| 3602 | `New.Period.actAmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3607 | `New.Period.actBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3609 | `New.Period.actBmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3611 | `New.Period.actOFlat` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3615 | `New.Period.coeffEnd` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3623 | `New.Period.crysCocycles` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3627 | `New.Period.epsPow` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3635 | `New.Period.epsRoot` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3636 | `New.Period.epsTilt` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3637 | `New.Period.fixedPeriods` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3638 | `New.Period.hodgeTateMaps` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3645 | `New.Period.instAlgebraAinfAmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3646 | `New.Period.instAlgebraAinfAmax._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3647 | `New.Period.instAlgebraAinfAmax._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3650 | `New.Period.instAlgebraAinfBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3651 | `New.Period.instAlgebraAinfBPlus._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3652 | `New.Period.instAlgebraAinfBPlus._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3655 | `New.Period.instAlgebraAmaxBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3656 | `New.Period.instAlgebraAmaxBPlus._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3657 | `New.Period.instAlgebraAmaxBPlus._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3660 | `New.Period.instAlgebraBmaxOfBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3661 | `New.Period.instAlgebraBmaxOfBPlus._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3662 | `New.Period.instAlgebraBmaxOfBPlus._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3665 | `New.Period.instAlgebraPadicIntAmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3666 | `New.Period.instAlgebraPadicIntAmax._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3667 | `New.Period.instAlgebraPadicIntAmax._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3670 | `New.Period.instAlgebraPadicIntBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3671 | `New.Period.instAlgebraPadicIntBPlus._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3672 | `New.Period.instAlgebraPadicIntBPlus._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3675 | `New.Period.instAlgebraPadicIntWittVector_lib` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3679 | `New.Period.instCommRingAmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3680 | `New.Period.instCommRingAmax._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3681 | `New.Period.instCommRingAmax._aux_13` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3682 | `New.Period.instCommRingAmax._aux_15` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3683 | `New.Period.instCommRingAmax._aux_20` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3684 | `New.Period.instCommRingAmax._aux_28` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3685 | `New.Period.instCommRingAmax._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3686 | `New.Period.instCommRingAmax._aux_32` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3687 | `New.Period.instCommRingAmax._aux_34` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3688 | `New.Period.instCommRingAmax._aux_36` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3689 | `New.Period.instCommRingAmax._aux_43` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3690 | `New.Period.instCommRingAmax._aux_8` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3716 | `New.Period.instCommRingBPlus` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3717 | `New.Period.instCommRingBPlus._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3718 | `New.Period.instCommRingBPlus._aux_13` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3719 | `New.Period.instCommRingBPlus._aux_15` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3720 | `New.Period.instCommRingBPlus._aux_20` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3721 | `New.Period.instCommRingBPlus._aux_28` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3722 | `New.Period.instCommRingBPlus._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3723 | `New.Period.instCommRingBPlus._aux_32` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3724 | `New.Period.instCommRingBPlus._aux_34` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3725 | `New.Period.instCommRingBPlus._aux_36` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3726 | `New.Period.instCommRingBPlus._aux_43` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3727 | `New.Period.instCommRingBPlus._aux_8` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3753 | `New.Period.instCommRingBmax` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3754 | `New.Period.instCommRingBmax._aux_1` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3755 | `New.Period.instCommRingBmax._aux_13` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3756 | `New.Period.instCommRingBmax._aux_15` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3757 | `New.Period.instCommRingBmax._aux_20` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3758 | `New.Period.instCommRingBmax._aux_28` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3759 | `New.Period.instCommRingBmax._aux_3` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3760 | `New.Period.instCommRingBmax._aux_32` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3761 | `New.Period.instCommRingBmax._aux_34` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3762 | `New.Period.instCommRingBmax._aux_36` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3763 | `New.Period.instCommRingBmax._aux_43` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3764 | `New.Period.instCommRingBmax._aux_8` | `Lib.PadicHodge.PeriodRings.CrystallineRings` | — |
| 3790 | `New.Period.instCommRingOFlat` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3792 | `New.Period.jump` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3793 | `New.Period.linearFrob` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3796 | `New.Period.matrixRep` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3798 | `New.Period.mu` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3799 | `New.Period.nearOne` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3800 | `New.Period.tensorAction` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3802 | `New.Period.xi` | `Lib.PadicHodge.PeriodRings.Ainf` | — |
| 3803 | `New.Period.zmodPowToUnits` | `Lib.PadicHodge.BlochKato` | — |
| 3809 | `New.Period.χ` | `Lib.PadicHodge.Crystalline.Basic` | — |
| 3812 | `New.PlaceEmbedding.Φ` | `Lib.Adelic.Adeles.Basic` | — |
| 3816 | `New.PrimePadicIso.conj` | `New.Reduction.Lattices.TwistedLattice` | — |
| 3819 | `New.PrimePadicIso.integers` | `New.Reduction.Lattices.TwistedLattice` | — |
| 3824 | `New.PrimePadicIso.iso` | `New.Reduction.Lattices.Heights` | — |
| 3827 | `New.PrimePadicIso.place` | `New.Reduction.Lattices.TwistedLattice` | — |
| 3828 | `New.PrimePadicIso.prime` | `New.Reduction.Lattices.Heights` | — |
| 3831 | `New.PrincipalCompletion` | `Lib.General.Algebra.AdicCompletion` | — |
| 3832 | `New.QZ` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3833 | `New.QZ.carry` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3834 | `New.QZ.fracRep` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3836 | `New.QZChar` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3837 | `New.QZChar.abelianLift` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3839 | `New.QZChar.toHom` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 3841 | `New.QuadField` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | definition column R19, R28, R41, R54, R61, R90, R121, R122, R147, R186, R187, R188, R189, R209, R213, L-New.QuadField.absNorm_span_eq_mul_star, L-New.QuadField.prime_inert_or_eq_mul, L-New.QuadField.q_eq_iff_chiK_ne_neg_one |
| 3843 | `New.QuadField.betaK` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 3849 | `New.QuadField.embOfPrimitiveRoot` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 3852 | `New.QuadField.embOfSqrt` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 3862 | `New.QuadField.scaledIdeal` | `Lib.CM.GoodReduction` | definition column R19, R28, R41, R90, R121, R147, R209, R213 |
| 3865 | `New.QuadField.sqrtNegD` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 3866 | `New.QuadField.sqrtNegDInt` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 3867 | `New.QuotSpan` | `Lib.General.Algebra.FittingIdealsAndLengths` | definition column R58, R88, R136, R190 |
| 3868 | `New.RealPlace.UpperEntries` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3869 | `New.RealPlace.embedH` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3873 | `New.RealPlace.liftUnitriangular` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3875 | `New.RealPlace.unipotentOf` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3879 | `New.RealPlace.unitriangularMatrix` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3880 | `New.ResField` | `Lib.Adelic.Adeles.Basic` | definition column R150, R160 |
| 3881 | `New.Rows.evalForm` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 3884 | `New.Rows.levelResidueAt` | `Lib.General.Algebra.LevelModulus` | — |
| 3886 | `New.Rows.modulusResidue` | `Lib.Weil.DualPair.KernelDecay` | — |
| 3889 | `New.Seesaw.doubleLiftGluing` | `New.UpperBound.Objects.Columns` | — |
| 3891 | `New.Seesaw.poleColumn` | `New.UpperBound.Objects.Columns` | — |
| 3892 | `New.Seesaw.poleRow` | `New.UpperBound.Objects.Columns` | — |
| 3895 | `New.Selmer.AbsGal` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3896 | `New.Selmer.DenominatorLe` | `New.OneLift.TestedForms` | — |
| 3898 | `New.Selmer.HasLiftTrace` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3899 | `New.Selmer.IsAuxTwist` | `New.Congruences.FirstOrder.EvenClasses` | — |
| 3900 | `New.Selmer.IsCompletionGroup` | `Lib.ClassField.Places.DecompositionCompletion` | — |
| 3902 | `New.Selmer.IsMainSummand` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3909 | `New.Selmer.IsTameGeneratorFamily` | `New.Congruences.FirstOrder.EvenClasses` | — |
| 3913 | `New.Selmer.badPlaces` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3915 | `New.Selmer.clearingBound` | `New.Congruences.FirstOrder.TraceRelations` | — |
| 3916 | `New.Selmer.coefficientEmbedding` | `New.Congruences.LocalLoss.Basic` | — |
| 3926 | `New.Selmer.complexEmbeddingOf` | `New.Congruences.LocalLoss.Basic` | — |
| 3927 | `New.Selmer.crystallineLoss` | `New.Congruences.LocalLoss.Basic` | — |
| 3928 | `New.Selmer.cyclotomicInv` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 3929 | `New.Selmer.defectBound` | `New.Congruences.LocalLoss.Basic` | — |
| 3931 | `New.Selmer.denominatorError` | `New.Congruences.FirstOrder.TraceRelations` | — |
| 3937 | `New.Selmer.instCMFieldWithRoot5040E` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3945 | `New.Selmer.localDefectBound` | `New.Congruences.FirstOrder.TraceRelations` | — |
| 3947 | `New.Selmer.normalisedRep` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3948 | `New.Selmer.normalizingAvatar` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3950 | `New.Selmer.oddClassBound` | `New.Congruences.FirstOrder.TraceRelations` | — |
| 3954 | `New.Selmer.shaLocalSet` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 3955 | `New.Selmer.shaOdd` | `Lib.GaloisRep.Main.SelmerModules` | definition column R29, R55 |
| 3960 | `New.Selmer.tateTwist` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 3961 | `New.Selmer.twistError` | `New.Congruences.GaloisRepresentations.SelmerHypotheses` | — |
| 3966 | `New.Shape.BesselIndex` | `Lib.General.Groups.BesselGroups` | definition column R14, R212, R230, R233 |
| 3967 | `New.Shape.Form` | `Lib.General.Groups.BesselGroups` | — |
| 3968 | `New.Shape.Form.G` | `Lib.General.Groups.BesselGroups` | — |
| 3969 | `New.Shape.Form.besselFixer` | `Lib.General.Groups.BesselGroups` | — |
| 3971 | `New.Shape.Form.besselS` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | — |
| 3972 | `New.Shape.Form.besselU` | `Lib.General.Groups.BesselGroups` | — |
| 3973 | `New.Shape.Form.besselU0` | `Lib.General.Groups.BesselGroups` | — |
| 3974 | `New.Shape.Form.frameGram` | `Lib.General.Groups.BesselGroups` | definition column R14, R230, R233 |
| 3975 | `New.Shape.Form.partialUnitriangularGroup` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | definition column R14, R230, R233 |
| 3977 | `New.Shape.Form.splitGram` | `Lib.General.Groups.BesselGroups` | — |
| 3978 | `New.Shape.FrameMatrix` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3979 | `New.Shape.G₁` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3980 | `New.Shape.J₁` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3981 | `New.Shape.MiddleIndex` | `Lib.General.Groups.BesselGroups` | — |
| 3982 | `New.Shape.UnipotentParams` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 3983 | `New.Shape.besselFrame` | `Lib.General.Groups.BesselGroups` | — |
| 3984 | `New.Shape.besselGraph` | `New.Spanning.Bessel.Average` | — |
| 3987 | `New.Shape.besselGraphChart` | `New.Spanning.Bessel.Average` | — |
| 3996 | `New.Shape.besselGraphMeasure` | `New.Spanning.Bessel.Average` | — |
| 3998 | `New.Shape.besselHaar` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4000 | `New.Shape.besselHaar₀` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4001 | `New.Shape.besselIndexEquiv` | `New.UpperBound.Objects.Rows` | — |
| 4006 | `New.Shape.decEqIndex` | `Lib.General.Groups.BesselGroups` | — |
| 4007 | `New.Shape.definiteCols` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4008 | `New.Shape.dualCols` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4009 | `New.Shape.fintypeIndex` | `Lib.General.Groups.BesselGroups` | — |
| 4010 | `New.Shape.indexX₀` | `Lib.General.Groups.BesselGroups` | — |
| 4011 | `New.Shape.isotropicCols` | `Lib.DiscreteSeries.Bessel.Basic` | definition column R47, R94, R95, R161, R170, R202, R234 |
| 4012 | `New.Shape.k` | `Lib.General.Groups.BesselGroups` | — |
| 4013 | `New.Shape.k₀` | `Lib.General.Groups.BesselGroups` | — |
| 4014 | `New.Shape.middleGram` | `Lib.General.Groups.BesselGroups` | — |
| 4016 | `New.Shape.n` | `Lib.General.Groups.BesselGroups` | — |
| 4017 | `New.Shape.r` | `Lib.General.Groups.BesselGroups` | — |
| 4018 | `New.Shape.top` | `Lib.General.Groups.BesselGroups` | — |
| 4019 | `New.Shape.z` | `Lib.General.Groups.BesselGroups` | — |
| 4020 | `New.Shape.zCol` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4021 | `New.Shape.κ` | `Lib.General.Groups.BesselGroups` | — |
| 4022 | `New.Shape.ϱ` | `Lib.General.Groups.BesselGroups` | — |
| 4023 | `New.SiegelWeil.qPochhammer` | `Lib.General.Combinatorics` | definition column R115, R148, R185 |
| 4024 | `New.SimClass` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4027 | `New.SimClass.charpoly` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4031 | `New.SimClass.dim` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4032 | `New.SmoothForm` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 4034 | `New.Space.Form` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4038 | `New.Space.IsRapid` | `Lib.Adelic.Reduction.FirstMinimumShortBases` | definition column R30 |
| 4039 | `New.Space.IsRatInvariant` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4041 | `New.Space.IsThetaFunctional` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4042 | `New.Space.J` | `Lib.Adelic.Unitary.Defs` | — |
| 4043 | `New.Space.archCoords` | `Lib.Adelic.Reduction.FirstMinimumShortBases` | definition column R46 |
| 4048 | `New.Space.baseLattice` | `Lib.Adelic.Unitary.Defs` | definition column R46 |
| 4052 | `New.Space.embFin` | `Lib.Adelic.Unitary.Defs` | — |
| 4054 | `New.Space.finHeisenbergOp` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4058 | `New.Space.finitePart` | `Lib.Weil.Construction.VacuumProjections` | definition column R172, R210, R240 |
| 4059 | `New.Space.firstMinimum` | `Lib.Adelic.Reduction.FirstMinimumShortBases` | definition column R47, R94, R95, R161, R170, R202, R234 |
| 4060 | `New.Space.formRep` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4061 | `New.Space.formSubmodule` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4064 | `New.Space.forms` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 4066 | `New.Space.height` | `Lib.Adelic.Reduction.FirstMinimumShortBases` | — |
| 4067 | `New.Space.heisenbergCombination` | `Lib.Weil.MixedModel.NamedData` | — |
| 4074 | `New.Space.heisenbergFinPart` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 4075 | `New.Space.heisenbergRep` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4076 | `New.Space.hom` | `Lib.Weil.DualPair.Defs` | — |
| 4082 | `New.Space.instAddCommGroupForm` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4083 | `New.Space.instAddCommGroupForm._aux_1` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4084 | `New.Space.instAddCommGroupForm._aux_12` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4085 | `New.Space.instAddCommGroupForm._aux_14` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4086 | `New.Space.instAddCommGroupForm._aux_16` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4087 | `New.Space.instAddCommGroupForm._aux_3` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4088 | `New.Space.instAddCommGroupForm._aux_8` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4101 | `New.Space.instFunLike𝒮Forall𝔸Complex` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4103 | `New.Space.instInnerProductSpaceComplexForm` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4104 | `New.Space.instModuleComplexForm` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4105 | `New.Space.instModuleComplexForm._aux_1` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4112 | `New.Space.instNormedAddCommGroupForm` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4113 | `New.Space.integrated` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4118 | `New.Space.jetSeries` | `Lib.Weil.Construction.ThetaJets` | — |
| 4129 | `New.Space.lift` | `Lib.Weil.DualPair.ThetaLiftConvergence` | — |
| 4133 | `New.Space.move` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4135 | `New.Space.petersson` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4136 | `New.Space.peterssonCore` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4142 | `New.Space.projOn` | `Lib.Weil.Construction.AdelicRepresentation` | definition column R115, R125, R148, R185 |
| 4143 | `New.Space.quotMeasure` | `Lib.Adelic.Reduction.FiniteVolume` | — |
| 4144 | `New.Space.rapidFunctions` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4148 | `New.Space.ratCoordMatrix` | `Lib.Weil.Periods.Grading` | — |
| 4154 | `New.Space.ratEmbed` | `Lib.Adelic.Unitary.Defs` | — |
| 4161 | `New.Space.ratVectors` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4162 | `New.Space.rawTheta` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4165 | `New.Space.schrodingerOp` | `Lib.Weil.MixedModel.NamedData` | definition column R110 |
| 4167 | `New.Space.toAlgForm` | `Lib.Adelic.AutomorphicForms.AutomorphicAsAlgebraic` | — |
| 4169 | `New.Space.toRatCoords` | `Lib.Adelic.Unitary.Defs` | — |
| 4172 | `New.Space.vacElem` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4173 | `New.Space.vecAtPoint` | `Lib.Adelic.Unitary.Defs` | — |
| 4177 | `New.Space.weightRep` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | definition column R103 |
| 4182 | `New.Space.x` | `Lib.Adelic.Unitary.Defs` | — |
| 4183 | `New.Space.xFin` | `Lib.Adelic.Adeles.StrongApproximation` | — |
| 4186 | `New.Space.Γ` | `Lib.Adelic.Unitary.Defs` | — |
| 4187 | `New.Space.Γf` | `Lib.Adelic.Unitary.Defs` | — |
| 4188 | `New.Space.θ` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4189 | `New.Space.ω` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4191 | `New.Space.ϱ` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4192 | `New.SplitIndex` | `Lib.General.Groups.BesselGroups` | — |
| 4194 | `New.SplittingChar.υ` | `Lib.Weil.Construction.WeilData` | — |
| 4195 | `New.StableSubspace` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4196 | `New.StableSubspace.endOnQuot` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4197 | `New.StableSubspace.endOnSub` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4199 | `New.StdClasses` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 4200 | `New.Tableau` | `Lib.GLn.SchurModule.Basic` | — |
| 4201 | `New.TensorChain` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4202 | `New.TensorChain._f` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4203 | `New.TensorChain.lift` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4204 | `New.TensorChain.lift._f` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4205 | `New.TensorChain.liftInPairs` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4212 | `New.TensorChain.pure` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4218 | `New.ThetaKernel.liftBilin` | `Lib.Weil.DualPair.ThetaLiftConvergence` | — |
| 4224 | `New.ThetaKernel.swap` | `Lib.Weil.DualPair.ThetaLiftConvergence` | — |
| 4227 | `New.ThetaKernel.θ` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4228 | `New.ThetaKernel.ω` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4230 | `New.TwistedLattice.Coord` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4231 | `New.TwistedLattice.CovolumeLe` | `New.Reduction.Lattices.TwistedLattice` | definition column R50, R154 |
| 4234 | `New.TwistedLattice.IndexLe` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4238 | `New.TwistedLattice.IsAllowed` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4239 | `New.TwistedLattice.Space` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4240 | `New.TwistedLattice.conjCoord` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4241 | `New.TwistedLattice.coord` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4245 | `New.TwistedLattice.fintypeCoord` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4246 | `New.TwistedLattice.gramMatrix` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4250 | `New.TwistedLattice.innerProductSpace` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4251 | `New.TwistedLattice.integralVectors` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4254 | `New.TwistedLattice.lattice` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4255 | `New.TwistedLattice.lift` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4259 | `New.TwistedLattice.normSqAt` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4262 | `New.TwistedLattice.normedAddCommGroup` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4265 | `New.TwistedLattice.volume` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4268 | `New.U` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4270 | `New.U.block` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4275 | `New.U.blockSumOne` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4277 | `New.U.conj` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4286 | `New.U.det` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4292 | `New.U.kroneckerHom` | `Lib.Weil.DualPair.Kronecker` | — |
| 4297 | `New.U.map` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4298 | `New.U.map._auto_1` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4299 | `New.U.map._auto_3` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4304 | `New.U.of` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4306 | `New.U.reindex` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4309 | `New.U.sum` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4313 | `New.USign` | `Lib.General.Groups.CongruenceSubgroups` | definition column R16, R87, R107, R229 |
| 4315 | `New.ValuativeArc.genericPt_eq._autoParam` | `Lib.Shimura.Uniformisation.HolomorphicFamilies` | — |
| 4318 | `New.Variety.GU` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4321 | `New.Variety.GUPlus` | `Lib.Shimura.Uniformisation.AdelicFrames` | definition column R171, R173 |
| 4324 | `New.Variety.IsFrameFor` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4326 | `New.Variety.IsLieRoot` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4327 | `New.Variety.IsNeat` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4328 | `New.Variety.IsNullHecke` | `Lib.Shimura.Transfer.Lefschetz` | — |
| 4335 | `New.Variety.IsRegularHecke` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4336 | `New.Variety.IsSafe` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4339 | `New.Variety.IsScalarFrame` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4340 | `New.Variety.IsSignedFrame` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4341 | `New.Variety.IsSignedFrameFor` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4347 | `New.Variety.MarkedTriple` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4350 | `New.Variety.OccursInWeight` | `Lib.Shimura.Transfer.Lefschetz` | — |
| 4353 | `New.Variety.SafePlace` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4354 | `New.Variety.SplitFinPlace` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4355 | `New.Variety.centralScalar` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4356 | `New.Variety.conjAtSplit` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4358 | `New.Variety.cosetFn` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4361 | `New.Variety.countTerm` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4367 | `New.Variety.countTerm.match_1` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4368 | `New.Variety.eigenReflection` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4369 | `New.Variety.fixedToEigen` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4377 | `New.Variety.heckeAlgebra` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4381 | `New.Variety.heckeCosetFn` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4382 | `New.Variety.heckeSum` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4384 | `New.Variety.instAlgebraComplex_lib` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4385 | `New.Variety.instMulActionGeneralLinearGroupMarkedTriple` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4387 | `New.Variety.invAutInFrame` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4388 | `New.Variety.invHeckeIsogeny` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4389 | `New.Variety.levelGU` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4391 | `New.Variety.lieRoots` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4392 | `New.Variety.localTerm` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4394 | `New.Variety.numberedRoots` | `Lib.Shimura.HeckeTower.HeckeData` | definition column R24, R82, R109, R144, R152 |
| 4396 | `New.Variety.ratConj` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4397 | `New.Variety.spanOn` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4398 | `New.Variety.tauHecke` | `Lib.Shimura.HeckeTower.Model` | — |
| 4399 | `New.Variety.tiltMap` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 4403 | `New.Variety.toFinGL` | `Lib.Shimura.Uniformisation.AdelicFrames` | — |
| 4404 | `New.Variety.uniformizerNorm` | `Lib.Shimura.HeckeTower.HeckeData` | — |
| 4407 | `New.Weight` | `Lib.GaloisRep.Main.Defs` | definition column R103, R151, R160 |
| 4408 | `New.Weil.normNegOne` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4415 | `New.WeilData.j` | `Lib.Weil.Construction.WeilData` | — |
| 4417 | `New.WeilData.scaleIdele` | `Lib.Weil.Construction.WeilData` | — |
| 4423 | `New.WeilData.toSplittingChar` | `Lib.Weil.Construction.WeilData` | — |
| 4424 | `New.WeilData.traceOne` | `Lib.Weil.Construction.WeilData` | — |
| 4425 | `New.WeilData.upsilonU1` | `Lib.Weil.DualPair.Defs` | definition column R126, R149 |
| 4428 | `New.WeilData.α` | `Lib.Weil.Construction.WeilData` | — |
| 4429 | `New.WeylIndex` | `Lib.GLn.SchurModule.Basic` | definition column R30, R60, R103, R158 |
| 4430 | `New.WeylIndexFamily` | `Lib.GLn.SchurModule.Basic` | — |
| 4431 | `New.Z1` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4435 | `New.Z2` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4440 | `New.actionOfHoms` | `Lib.General.Algebra.AdicCompletion` | — |
| 4447 | `New.actionRep` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4448 | `New.adeleAlgebra` | `Lib.Adelic.Adeles.Basic` | — |
| 4449 | `New.adeleExtension` | `Lib.ClassField.Places.ValuationSubrings` | — |
| 4450 | `New.adeleMap` | `Lib.Adelic.Adeles.Basic` | — |
| 4453 | `New.adeleNorm` | `Lib.Adelic.Adeles.IdeleModulus` | — |
| 4454 | `New.adeleOfLocal` | `Lib.Adelic.Adeles.SemilocalProducts` | — |
| 4463 | `New.adelicAction` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4470 | `New.adelicHeisenberg` | `Lib.Weil.Construction.WeilData` | — |
| 4476 | `New.adelicSum` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4487 | `New.agreeWithOneOn` | `Lib.General.Groups.BesselGroups` | — |
| 4490 | `New.algFormCentralRep` | `New.UpperBound.Size.ShortColumns` | — |
| 4498 | `New.algFormCoeff` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 4500 | `New.algFormRep` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 4501 | `New.algHeckeChars` | `Lib.ClassField.Local.ArtinMap` | — |
| 4506 | `New.artinAt` | `Lib.ClassField.Local.ArtinMap` | — |
| 4511 | `New.artinMap` | `Lib.ClassField.Local.ArtinMap` | — |
| 4513 | `New.basicCosetRep` | `Lib.Weil.Unramified.HeckeGL` | — |
| 4514 | `New.basicDoubleCoset` | `Lib.Adelic.Unitary.Defs` | — |
| 4515 | `New.besselCut` | `New.Spanning.Bessel.CutTailBound` | — |
| 4517 | `New.besselCutoff` | `New.Spanning.Bessel.CutTailBound` | — |
| 4519 | `New.besselLatticeBasis` | `New.Spanning.Bessel.Basic` | — |
| 4522 | `New.besselLength` | `New.Spanning.Bessel.Basic` | — |
| 4523 | `New.besselQuotMeasure` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4525 | `New.blockDiagPart` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 4526 | `New.blockGL` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 4535 | `New.blockHom` | `Lib.General.Groups.BesselGroups` | — |
| 4538 | `New.blockNumber` | `New.UpperBound.Objects.RowChain` | — |
| 4539 | `New.blockNumber._f` | `New.UpperBound.Objects.RowChain` | — |
| 4540 | `New.blockNumber.match_1` | `New.UpperBound.Objects.RowChain` | — |
| 4541 | `New.boxIndicator` | `Lib.Weil.MixedModel.SchwartzBruhat` | — |
| 4542 | `New.boxes` | `Lib.Weil.Construction.ThetaJets` | — |
| 4544 | `New.cayleyChart` | `Lib.DiscreteSeries.Haar.CayleyChart` | — |
| 4546 | `New.cayleyDenom` | `Lib.DiscreteSeries.Haar.CayleyChart` | — |
| 4548 | `New.cayleyDensity` | `Lib.DiscreteSeries.Haar.CayleyChart` | — |
| 4549 | `New.charsTrivialOnPrincipal` | `Lib.ClassField.HeckeCharacter.Basic` | — |
| 4555 | `New.chiAdelic` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 4558 | `New.chiFin` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 4559 | `New.chiK` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | definition column R32, R33, R34, R84, L-New.QuadField.q_eq_iff_chiK_ne_neg_one, L-New.chiK_eq_legendreSym |
| 4561 | `New.chosenCutoff` | `Lib.Adelic.QuotientMeasure.Basic` | definition column R52, R93, R137 |
| 4563 | `New.chosenRoot` | `Lib.LocalGL.Green.TauFunctions` | — |
| 4565 | `New.chowlaSelbergConst` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | definition column R19, R28 |
| 4567 | `New.classAut` | `Lib.Adelic.Hecke.Basic` | — |
| 4568 | `New.classIntegral` | `Lib.Adelic.Hecke.ClassSums` | — |
| 4569 | `New.classSum` | `Lib.Adelic.Hecke.Basic` | — |
| 4570 | `New.cmConj` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 4572 | `New.cocycleRelations` | `Lib.General.Algebra.FittingIdealsAndLengths` | definition column R218 |
| 4574 | `New.colSpan` | `Lib.Adelic.Witt.WittTheorem` | — |
| 4579 | `New.compUpTo` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4580 | `New.compUpTo._f` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4581 | `New.compUpTo.match_1` | `Lib.General.LinearAlgebra.TensorChains` | — |
| 4583 | `New.completionAction` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 4591 | `New.complexToCp` | `Lib.ClassField.Places.ValuationSubrings` | definition column R206 |
| 4594 | `New.congruenceGL` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4597 | `New.conjAut` | `New.Reduction.Lattices.TwistedLattice` | — |
| 4598 | `New.conjGal` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 4608 | `New.conjWeylMatrix` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4611 | `New.conjWeylRep` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4615 | `New.convolve` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4616 | `New.countError` | `New.Reduction.Zeros.PrimeNumberTheorem` | — |
| 4617 | `New.coupling` | `New.Derivatives.Divisibility.NormalForm` | — |
| 4624 | `New.couplingSum` | `New.Derivatives.Divisibility.NormalForm` | — |
| 4625 | `New.cyclicClass` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4634 | `New.cycloField` | `Lib.ClassField.Places.DecompositionCyclotomic` | definition column R29, R55, R182 |
| 4636 | `New.cycloGalGroup` | `Lib.ClassField.Places.DecompositionCyclotomic` | definition column R58, R190 |
| 4638 | `New.cyclotomicChar` | `Lib.ClassField.Places.GaloisDefs` | definition column R182 |
| 4640 | `New.cyclotomicCharIn` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4641 | `New.cyclotomicCharMod` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | definition column R58, R190 |
| 4644 | `New.cyclotomicGp` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 4645 | `New.decEqBlockIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 4646 | `New.decEqBlockIndex._f` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 4647 | `New.decompGroup` | `Lib.ClassField.Places.GaloisDefs` | definition column R58, R79, R190 |
| 4648 | `New.decreasingPosition` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4649 | `New.deltaForm` | `Lib.Adelic.AutomorphicForms.HeckeEigenforms` | — |
| 4652 | `New.deltaFun` | `Lib.Adelic.AutomorphicForms.HeckeEigenforms` | — |
| 4654 | `New.descentResidueLevel` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 4655 | `New.detPow` | `Lib.GLn.SchurModule.Basic` | — |
| 4656 | `New.diagGL` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4657 | `New.diagonalAtPlaces` | `New.Derivatives.Field.WeilData` | — |
| 4660 | `New.diagramWeight` | `Lib.GLn.SchurModule.Basic` | definition column R86, R101, R130, R131 |
| 4661 | `New.divStar` | `Lib.ClassField.HeckeCharacter.Basic` | — |
| 4667 | `New.eStar` | `Lib.General.Groups.BesselGroups` | — |
| 4668 | `New.ellVal` | `Lib.GaloisRep.Main.SelmerModules` | definition column R48 |
| 4669 | `New.embValRing` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 4672 | `New.entireL` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | definition column R122, L-New.LSeriesHasSum_mul_vonMangoldt, L-New.analyticOrderNatAt_entireL_eq_zero_iff, L-New.entireL_ne_zero, L-New.eventually_norm_logDeriv_entireL_le, L-New.exists_entireL_quadTwist_ne_zero, L-New.norm_logDeriv_entireL_le, L-New.tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt |
| 4674 | `New.entryMask` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 4686 | `New.eulerProd` | `Lib.ClassField.HeckeL.EulerProduct` | definition column R122, R153, R163, R224, R226 |
| 4687 | `New.evalAt` | `Lib.Adelic.Adeles.Basic` | — |
| 4689 | `New.evalClassReps` | `Lib.Adelic.AutomorphicForms.HeckeEigenforms` | — |
| 4691 | `New.evalInf` | `Lib.Adelic.Unitary.Defs` | — |
| 4719 | `New.expSubst` | `Lib.General.Algebra.IntegralPowerSeries` | definition column R32, R33, R34, R84 |
| 4721 | `New.exponentOf` | `Lib.GLn.SchurModule.Basic` | — |
| 4724 | `New.extendAction` | `Lib.General.Algebra.AdicCompletion` | — |
| 4727 | `New.extendGL` | `Lib.General.LinearAlgebra.BlockEmbeddings` | — |
| 4730 | `New.faithfulChar` | `Lib.LocalGL.Green.TauFunctions` | — |
| 4732 | `New.finAdeleIncl` | `Lib.Adelic.Adeles.Basic` | — |
| 4733 | `New.finIdeleAbs` | `Lib.Adelic.Adeles.IdeleModulus` | definition column R153, R163, R224, R226 |
| 4734 | `New.finIdeleIncl` | `Lib.ClassField.Places.Ideles` | — |
| 4735 | `New.finMultiplier` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 4736 | `New.finRightRep` | `Lib.Adelic.AutomorphicForms.Basic` | — |
| 4738 | `New.finVec` | `Lib.Weil.Construction.AdelicRepresentation` | definition column R237 |
| 4739 | `New.firstBlockHom` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 4740 | `New.firstBlockHom.match_1` | `New.UpperBound.Objects.AuxiliaryPair` | — |
| 4741 | `New.fixedFieldOf` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4744 | `New.fockLetters` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 4746 | `New.formGram` | `Lib.General.LinearAlgebra.GramDeterminant` | — |
| 4747 | `New.formLift` | `Lib.Weil.Lift` | — |
| 4753 | `New.frameDisc` | `New.Spanning.Bessel.Basic` | — |
| 4754 | `New.frameImage` | `Lib.General.Groups.BesselGroups` | — |
| 4755 | `New.framePair` | `New.Spanning.Bessel.Basic` | — |
| 4756 | `New.frameVector` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 4758 | `New.freeLevelEquiv` | `Lib.Adelic.AutomorphicForms.HeckeEigenforms` | — |
| 4764 | `New.gapThreshold` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 4765 | `New.glMultiplier` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 4766 | `New.goodTuples` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 4767 | `New.gradedBlocks` | `Lib.Weil.Periods.Grading` | — |
| 4768 | `New.gradedGram` | `Lib.Weil.Periods.Grading` | — |
| 4769 | `New.gradedLatticeBasis` | `New.UpperBound.Seesaw.AdmissibleCombinations` | — |
| 4770 | `New.gramForm` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4780 | `New.gramSchmidtMatrix` | `New.Spanning.Bessel.Basic` | — |
| 4783 | `New.greenTau` | `Lib.LocalGL.Green.TauFunctions` | — |
| 4785 | `New.groupAlgElem` | `Lib.General.Groups.CharacterTheory` | — |
| 4786 | `New.haarK` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 4790 | `New.haarU` | `Lib.DiscreteSeries.Haar.CayleyChart` | — |
| 4791 | `New.hcParameter` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4792 | `New.heckeCoeff` | `Lib.ClassField.HeckeL.EulerProduct` | definition column R60, R153, R158, R163, R224, R226 |
| 4793 | `New.heckeFun` | `Lib.Adelic.Hecke.Basic` | — |
| 4795 | `New.heckeGL` | `Lib.Adelic.Unitary.Defs` | definition column R38, R223 |
| 4796 | `New.heckePoly` | `Lib.GaloisRep.Main.Defs` | definition column R38, R223 |
| 4797 | `New.heckePolyEval` | `Lib.Weil.Unramified.SplitHecke` | — |
| 4798 | `New.heckePolyOp` | `Lib.Weil.Unramified.SplitHecke` | definition column R115, R148, R185 |
| 4800 | `New.heckeSplit` | `Lib.Weil.Unramified.SplitHecke` | — |
| 4801 | `New.heightOneColumns` | `New.Derivatives.Divisibility.Count` | — |
| 4802 | `New.highestPoly` | `Lib.GLn.SchurModule.Basic` | — |
| 4804 | `New.highestVector` | `Lib.GLn.SchurModule.SchurOrthogonality` | — |
| 4805 | `New.hilbertSchmidtNorm` | `New.Spanning.SecondMoment.FewTranslates` | definition column R238, R239 |
| 4806 | `New.hilbertSchmidtVector` | `New.Spanning.SecondMoment.FewTranslates` | — |
| 4810 | `New.homSigns` | `Lib.Weil.DualPair.Defs` | definition column R67, R110, R138 |
| 4812 | `New.ideleAbs` | `Lib.Adelic.Adeles.IdeleModulus` | definition column R15, R21, R73, R135 |
| 4816 | `New.ideleAt` | `Lib.ClassField.Places.Ideles` | — |
| 4817 | `New.idem` | `Lib.Adelic.Adeles.Basic` | — |
| 4819 | `New.inclMatrix` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 4820 | `New.inertiaAbove` | `Lib.ClassField.Local.ArtinMap` | — |
| 4821 | `New.inertiaGroup` | `Lib.ClassField.Places.GaloisDefs` | definition column R58, R88, R136, R175, R190, R207, R219 |
| 4825 | `New.instAddCommGroupH2` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4826 | `New.instAddCommGroupHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4827 | `New.instAddCommGroupHall._aux_1` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4828 | `New.instAddCommGroupHall._aux_12` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4829 | `New.instAddCommGroupHall._aux_14` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4830 | `New.instAddCommGroupHall._aux_16` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4831 | `New.instAddCommGroupHall._aux_3` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4832 | `New.instAddCommGroupHall._aux_8` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4844 | `New.instAddCommGroupQZ` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4845 | `New.instAddCommGroupQZ._aux_1` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4846 | `New.instAddCommGroupQZ._aux_12` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4847 | `New.instAddCommGroupQZ._aux_14` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4848 | `New.instAddCommGroupQZ._aux_16` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4849 | `New.instAddCommGroupQZ._aux_3` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4850 | `New.instAddCommGroupQZ._aux_8` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 4862 | `New.instAlgebraComplexHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4865 | `New.instAlgebraRingOfIntegersResField` | `Lib.Adelic.Adeles.Basic` | — |
| 4866 | `New.instAlgebraRingOfIntegersSubtype𝔸fMemSubringÔ` | `Lib.Adelic.Adeles.Basic` | — |
| 4871 | `New.instCommRingHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 4895 | `New.instDecidableEqBasisTableau` | `Lib.GLn.SchurModule.Basic` | — |
| 4896 | `New.instDecidableEqBasisTableau._aux_1` | `Lib.GLn.SchurModule.Basic` | — |
| 4897 | `New.instDecidableEqInfinitePlace_lib` | `Lib.Adelic.Adeles.Basic` | — |
| 4898 | `New.instDecidablePredNatMemSetPartnerExponents` | `Lib.CM.FormalGroup.PrimeNotation` | — |
| 4900 | `New.instDecidablePredNatMemSetPositivePartnerExponents` | `Lib.CM.FormalGroup.PrimeNotation` | — |
| 4904 | `New.instDistribMulActionGForall𝔸` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 4907 | `New.instEmbeddedNumberFieldOfNumberFieldOfAlgebraΩ` | `Lib.ClassField.Places.DecompositionCompletion` | — |
| 4910 | `New.instFieldResField` | `Lib.Adelic.Adeles.Basic` | — |
| 4911 | `New.instFieldResField._aux_1` | `Lib.Adelic.Adeles.Basic` | — |
| 4912 | `New.instFieldResField._aux_11` | `Lib.Adelic.Adeles.Basic` | — |
| 4913 | `New.instFieldResField._aux_13` | `Lib.Adelic.Adeles.Basic` | — |
| 4914 | `New.instFieldResField._aux_18` | `Lib.Adelic.Adeles.Basic` | — |
| 4915 | `New.instFieldResField._aux_22` | `Lib.Adelic.Adeles.Basic` | — |
| 4916 | `New.instFieldResField._aux_3` | `Lib.Adelic.Adeles.Basic` | — |
| 4917 | `New.instFieldResField._aux_5` | `Lib.Adelic.Adeles.Basic` | — |
| 4928 | `New.instFieldΩ` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4929 | `New.instFieldΩ._aux_1` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4930 | `New.instFieldΩ._aux_13` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4931 | `New.instFieldΩ._aux_15` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4932 | `New.instFieldΩ._aux_20` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4933 | `New.instFieldΩ._aux_28` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4934 | `New.instFieldΩ._aux_3` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4935 | `New.instFieldΩ._aux_32` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4936 | `New.instFieldΩ._aux_34` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4937 | `New.instFieldΩ._aux_36` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4938 | `New.instFieldΩ._aux_43` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4939 | `New.instFieldΩ._aux_48` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4940 | `New.instFieldΩ._aux_50` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4941 | `New.instFieldΩ._aux_52` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4942 | `New.instFieldΩ._aux_59` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4943 | `New.instFieldΩ._aux_61` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4944 | `New.instFieldΩ._aux_66` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4945 | `New.instFieldΩ._aux_70` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4946 | `New.instFieldΩ._aux_8` | `Lib.ClassField.Places.GaloisDefs` | — |
| 4983 | `New.instFinComplexSpaceComplex` | `Lib.Shimura.ComplexTheta.AppellHumbertData` | — |
| 4985 | `New.instFinComplexSpaceForallOfFintype` | `Lib.Shimura.ComplexTheta.AppellHumbertData` | — |
| 4989 | `New.instFintypeBasisTableau` | `Lib.GLn.SchurModule.Basic` | — |
| 4990 | `New.instFintypeBasisTableau._aux_1` | `Lib.GLn.SchurModule.Basic` | — |
| 4992 | `New.instFintypeBlockIndex` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 4993 | `New.instFintypeBlockIndex._f` | `New.UpperBound.Objects.LabelsAndIndexTypes` | — |
| 4994 | `New.instFintypeStdClasses` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 4996 | `New.instFintypeSubmoduleResFieldForall` | `Lib.Weil.Unramified.HeckeGL` | — |
| 4998 | `New.instGroupGf` | `Lib.Adelic.Unitary.Defs` | — |
| 4999 | `New.instInvolutiveStarFinPlace` | `Lib.Adelic.Adeles.Basic` | — |
| 5011 | `New.instMeasurableSpaceGf` | `Lib.Adelic.Unitary.Defs` | — |
| 5012 | `New.instMeasurableSpaceMatrix_lib` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 5013 | `New.instMeasurableSpace𝔸f` | `Lib.Adelic.Adeles.Basic` | — |
| 5014 | `New.instMeasureSpaceGf` | `Lib.Adelic.Unitary.Defs` | — |
| 5016 | `New.instMeasureSpaceMatrixOfFintype_lib` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 5017 | `New.instModuleComplexHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 5018 | `New.instModuleComplexHall._aux_1` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 5024 | `New.instMulHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 5027 | `New.instMulSemiringActionGpOC` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 5029 | `New.instNormedAddCommGroup𝒮` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5030 | `New.instNormedAddCommGroup𝒮._aux_1` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5031 | `New.instNormedAddCommGroup𝒮._aux_10` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5032 | `New.instNormedAddCommGroup𝒮._aux_14` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5033 | `New.instNormedAddCommGroup𝒮._aux_16` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5034 | `New.instNormedAddCommGroup𝒮._aux_18` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5035 | `New.instNormedAddCommGroup𝒮._aux_26` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5036 | `New.instNormedAddCommGroup𝒮._aux_3` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5037 | `New.instNormedAddCommGroup𝒮._aux_31` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5038 | `New.instNormedAddCommGroup𝒮._aux_34` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5039 | `New.instNormedAddCommGroup𝒮._aux_39` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5040 | `New.instNormedAddCommGroup𝒮._aux_45` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5041 | `New.instNormedAddCommGroup𝒮._aux_5` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5068 | `New.instNormedSpaceComplex𝒮` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5069 | `New.instNormedSpaceComplex𝒮._aux_1` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5077 | `New.instOneHall` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 5078 | `New.instPadicFieldPadicAlgCl` | `Lib.General.Algebra.AdicCompletion` | — |
| 5079 | `New.instPadicFieldPadicComplex` | `Lib.General.Algebra.AdicCompletion` | — |
| 5081 | `New.instStarRingRingOfIntegers_lib` | `Lib.Adelic.Adeles.Basic` | — |
| 5084 | `New.instStarRingSubtype𝔸fMemSubringÔ` | `Lib.Adelic.Adeles.Basic` | — |
| 5085 | `New.instStarRing𝔸f` | `Lib.Adelic.Adeles.Basic` | — |
| 5087 | `New.instTopologicalSpaceDiscreteUnits` | `Lib.ClassField.Places.GaloisDefs` | — |
| 5088 | `New.instTopologicalSpaceGf` | `Lib.Adelic.Unitary.Defs` | — |
| 5089 | `New.instTopologicalSpaceQZ` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 5092 | `New.instValuativeArcComplex` | `Lib.Shimura.Uniformisation.HolomorphicFamilies` | — |
| 5095 | `New.intGL` | `Lib.General.Groups.CongruenceSubgroups` | definition column R123, R222 |
| 5096 | `New.intGL.map` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 5101 | `New.intGL.toMatrix` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 5103 | `New.intQpBar` | `Lib.PadicHodge.PeriodRings.AxTheorem` | — |
| 5104 | `New.intVectors` | `Lib.General.LinearAlgebra.IntegralLattices` | — |
| 5108 | `New.integralBox` | `Lib.Weil.MixedModel.SchwartzBruhat` | — |
| 5109 | `New.integralFormsAt` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 5119 | `New.invTransposeGL` | `Lib.General.LinearAlgebra.IntegralLattices` | — |
| 5126 | `New.isotropicFramePair` | `New.Spanning.Bessel.Basic` | — |
| 5128 | `New.jet` | `Lib.GLn.SchurModule.Basic` | — |
| 5131 | `New.jointHarmonic` | `Lib.Weil.Lift` | definition column R150 |
| 5132 | `New.jointHarmonicAt` | `Lib.Weil.Lift` | — |
| 5134 | `New.kroneckerGL` | `Lib.Weil.DualPair.Kronecker` | — |
| 5137 | `New.kroneckerPi` | `Lib.General.Groups.BesselGroups` | — |
| 5138 | `New.labelChar` | `Lib.LocalGL.Green.TauFunctions` | — |
| 5143 | `New.labelIdem` | `Lib.LocalGL.Green.TauFunctions` | — |
| 5144 | `New.lambdaKResidueClass` | `New.Reduction.Zeros.PrimeError` | definition column R66 |
| 5146 | `New.lambdaKSum` | `New.Reduction.Zeros.PrimeError` | — |
| 5147 | `New.latticeMeasure` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5151 | `New.latticeMiddleGram` | `New.Spanning.Bessel.Basic` | — |
| 5152 | `New.leadingMinor` | `Lib.General.Groups.BesselGroups` | definition column R14, R230, R233 |
| 5153 | `New.letterPoly` | `Lib.Adelic.AutomorphicForms.PAdicGauge` | — |
| 5155 | `New.levelAlgebra` | `Lib.Adelic.TraceFormula.LevelAlgebra` | — |
| 5164 | `New.levelOf` | `Lib.Adelic.Unitary.CongruenceLevels` | — |
| 5165 | `New.levelOf.reduction` | `Lib.Adelic.Unitary.CongruenceLevels` | — |
| 5171 | `New.levelRep` | `Lib.Adelic.Unitary.CongruenceLevels` | — |
| 5178 | `New.levelSpace` | `Lib.Adelic.Hecke.Basic` | definition column R38, R223 |
| 5183 | `New.levi` | `Lib.General.Groups.BesselGroups` | — |
| 5186 | `New.liftResidue` | `Lib.Adelic.Unitary.CongruenceLevels` | — |
| 5187 | `New.linSubst` | `Lib.GLn.SchurModule.Basic` | definition column R53, R87, R125 |
| 5188 | `New.lineTheta` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5194 | `New.link` | `New.Spanning.Bessel.Basic` | — |
| 5196 | `New.linkMatrix` | `New.Spanning.Bessel.Basic` | — |
| 5197 | `New.locAction` | `Lib.General.Algebra.AdicCompletion` | — |
| 5200 | `New.locConst` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 5204 | `New.locIdele` | `Lib.ClassField.Places.Ideles` | — |
| 5205 | `New.locMap` | `Lib.Adelic.Adeles.Basic` | — |
| 5212 | `New.localArtin` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 5217 | `New.localIntGL` | `Lib.Adelic.Unitary.Defs` | definition column R38, R223 |
| 5218 | `New.logDerivMean` | `New.Reduction.Zeros.PrimeError` | definition column R66 |
| 5224 | `New.lowBoxCount` | `New.Derivatives.Divisibility.Count` | — |
| 5225 | `New.lowColumnCount` | `New.Derivatives.Divisibility.Count` | — |
| 5226 | `New.l₀` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 5228 | `New.mass` | `Lib.Adelic.Unitary.Defs` | — |
| 5230 | `New.maxCompactAt` | `Lib.Weil.Unramified.SplitHecke` | — |
| 5231 | `New.maxCompactU` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | definition column R16, R107 |
| 5232 | `New.measureSpaceU` | `Lib.DiscreteSeries.Haar.CayleyChart` | — |
| 5234 | `New.middleInclusionMatrix` | `New.Spanning.Bessel.Basic` | — |
| 5235 | `New.minor` | `Lib.GLn.SchurModule.Basic` | — |
| 5236 | `New.minorProd` | `New.Derivatives.Divisibility.Count` | — |
| 5238 | `New.mixedCartan` | `Lib.GLn.Dual` | — |
| 5239 | `New.mixedWeight` | `Lib.GLn.Dual` | — |
| 5240 | `New.mkAdelicGL` | `Lib.Adelic.Unitary.Defs` | — |
| 5244 | `New.modDatum` | `Lib.Weil.DualPair.Defs` | — |
| 5252 | `New.monicsOfDegree` | `Lib.LocalGL.Green.TauFunctions` | — |
| 5255 | `New.mulActionSubgroupSelf` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 5259 | `New.nablaBasis` | `Lib.GLn.SchurModule.Basic` | — |
| 5263 | `New.normNegOneIdele` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 5267 | `New.obeying` | `Lib.General.Algebra.FittingIdealsAndLengths` | — |
| 5269 | `New.ofAlgForm` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 5272 | `New.ofSplitPlace` | `Lib.Adelic.Unitary.Defs` | — |
| 5276 | `New.orbitMeasure` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 5277 | `New.ordRat` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | definition column R58, R190 |
| 5279 | `New.orthoFrame` | `New.Spanning.Bessel.Basic` | — |
| 5280 | `New.orthoProj` | `New.Spanning.SecondMoment.FewTranslates` | — |
| 5282 | `New.pairChar` | `Lib.Weil.DualPair.Defs` | — |
| 5283 | `New.pairHomInf` | `Lib.Weil.DualPair.WeilAction` | definition column R53, R125 |
| 5287 | `New.pairSign` | `Lib.DiscreteSeries.Theta.FockDualPair` | — |
| 5288 | `New.pairThetaKer` | `Lib.Weil.DualPair.WeilAction` | — |
| 5293 | `New.pairWeil` | `Lib.Weil.DualPair.Defs` | definition column R83 |
| 5299 | `New.pairWeilFinite` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 5307 | `New.parabolic` | `Lib.General.Groups.BesselGroups` | — |
| 5311 | `New.parahoric` | `Lib.General.Groups.BesselGroups` | — |
| 5312 | `New.paramAddRho` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 5313 | `New.partnerExponents` | `Lib.CM.FormalGroup.PrimeNotation` | definition column R32, R33, R34, R84 |
| 5314 | `New.permArray` | `Lib.GLn.SchurModule.Basic` | — |
| 5315 | `New.piPrimeValuation` | `Lib.CM.FormalGroup.PrimeNotation` | — |
| 5317 | `New.piTensorElem` | `Lib.General.Groups.CharacterTheory` | — |
| 5321 | `New.placeOfEmb` | `Lib.ClassField.Places.ValuationSubrings` | — |
| 5327 | `New.placeOfEmbExtension` | `Lib.ClassField.Places.ValuationSubrings` | — |
| 5328 | `New.placeOver` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | — |
| 5330 | `New.placesDividing` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 5331 | `New.positivePartnerExponents` | `Lib.CM.FormalGroup.PrimeNotation` | — |
| 5333 | `New.predictedDivisibility` | `New.Derivatives.Divisibility.Count` | — |
| 5335 | `New.primeNorm` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | — |
| 5336 | `New.primeRemainder` | `New.Reduction.Zeros.PrimeError` | definition column R169 |
| 5341 | `New.principalIdele` | `Lib.ClassField.Places.Ideles` | definition column R235 |
| 5342 | `New.principalMinor` | `Lib.General.LinearAlgebra.HermitianMatrices` | definition column R53, R87, R106, R125 |
| 5345 | `New.quadTwist` | `Lib.General.NumberTheory.ImaginaryQuadraticField` | definition column R122, L-New.exists_entireL_quadTwist_ne_zero, L-New.quadTwist_apply, L-New.quadTwist_ne_one |
| 5348 | `New.quotMean` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 5352 | `New.rangeParabolic` | `Lib.General.LinearAlgebra.BlockEmbeddings` | — |
| 5353 | `New.rankAt` | `Lib.GLn.SchurModule.Basic` | definition column R86, R101, R130, R131 |
| 5354 | `New.rankTwist` | `Lib.Weil.DualPair.Defs` | — |
| 5357 | `New.realPairWeil` | `Lib.Weil.DualPair.WeilAction` | — |
| 5369 | `New.realSigns` | `Lib.Weil.Construction.AdelicRepresentation` | definition column R67, R110, R138 |
| 5370 | `New.reduceAt` | `Lib.Adelic.Adeles.Basic` | — |
| 5374 | `New.regularL` | `Lib.Analytic.PrimeNumberTheorem.LFunctionGrowth` | definition column L-New.div_pow_le_norm_regularL, L-New.eventually_le_norm_regularL, L-New.norm_deriv_regularL_le, L-New.norm_logDeriv_entireL_le, L-New.norm_logDeriv_regularL_le |
| 5375 | `New.reindexGL` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 5376 | `New.relEval` | `Lib.General.Algebra.FittingIdealsAndLengths` | — |
| 5378 | `New.relLength` | `Lib.General.Algebra.FittingIdealsAndLengths` | — |
| 5379 | `New.residueCard` | `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | definition column R175, R207, R219 |
| 5382 | `New.residueKer` | `Lib.Weil.Unramified.HeckeGL` | — |
| 5383 | `New.residueOrZero` | `Lib.Weil.Unramified.HeckeGL` | — |
| 5384 | `New.residueOverN` | `New.UpperBound.Objects.LiftLawsModuloN` | — |
| 5385 | `New.rieszMap` | `New.UpperBound.Objects.PoincareMap` | — |
| 5391 | `New.rightRegular` | `Lib.Adelic.Hecke.Basic` | definition column R60, R158 |
| 5394 | `New.rightStabilizer` | `Lib.Adelic.Hecke.ClassSums` | — |
| 5399 | `New.rootPowHom` | `Lib.ClassField.Places.DecompositionCyclotomic` | — |
| 5405 | `New.rowSubst` | `Lib.GLn.SchurModule.Basic` | — |
| 5407 | `New.saturatingElem` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5409 | `New.scalarFin` | `Lib.Weil.DualPair.FiniteAction` | — |
| 5412 | `New.schrodingerAct` | `Lib.Weil.MixedModel.SchwartzBruhat` | — |
| 5416 | `New.schrodingerCombination` | `Lib.Weil.MixedModel.SchwartzBruhat` | — |
| 5417 | `New.schur` | `Lib.GLn.SchurModule.Basic` | — |
| 5419 | `New.schurDetExp` | `Lib.GLn.SchurModule.Basic` | definition column R96, R113, R132 |
| 5420 | `New.schurJet` | `Lib.Weil.Construction.ThetaJets` | — |
| 5426 | `New.selmerModule` | `Lib.GaloisRep.Main.SelmerModules` | — |
| 5427 | `New.seriesToCp` | `Lib.General.Algebra.IntegralPowerSeries` | definition column R32, R33, R34, R84, R140 |
| 5433 | `New.signMatrix` | `Lib.General.Groups.CongruenceSubgroups` | definition column R16, R107 |
| 5434 | `New.signedSpace` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | definition column R126 |
| 5438 | `New.simClassOf` | `Lib.LocalGL.Green.HallAlgebra` | — |
| 5444 | `New.simpleRootSum` | `Lib.DiscreteSeries.Bruhat.FloorGroups` | — |
| 5445 | `New.singleAdele` | `Lib.Adelic.Adeles.Basic` | — |
| 5451 | `New.singleGL` | `Lib.Adelic.Unitary.Defs` | — |
| 5455 | `New.skewOfReal` | `Lib.General.LinearAlgebra.HermitianMatrices` | — |
| 5459 | `New.smoothFormRep` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 5461 | `New.smoothFunctions` | `Lib.Adelic.Hecke.ClassSums` | — |
| 5465 | `New.smoothPairing` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | definition column R103 |
| 5470 | `New.smulSubgroupSelf` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 5471 | `New.specMap` | `Lib.General.Geometry.LineBundles` | — |
| 5472 | `New.sphereDensity` | `Lib.DiscreteSeries.Haar.CayleyChart` | definition column R17, R193 |
| 5473 | `New.sphericalAt` | `Lib.Weil.Unramified.SplitHecke` | definition column R60, R115, R148, R158, R185 |
| 5475 | `New.starRingOfInvolution` | `Lib.Adelic.Adeles.Basic` | — |
| 5480 | `New.stdAddChar` | `Lib.Adelic.Adeles.AdditiveCharacter` | definition column R180, R231 |
| 5483 | `New.stdEmbFin` | `Lib.Adelic.Unitary.Defs` | — |
| 5484 | `New.stdForm` | `Lib.Adelic.Unitary.Defs` | — |
| 5487 | `New.stdLattice` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5489 | `New.stdLattice.finHeisenberg` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5495 | `New.stdLattice.finVac` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5496 | `New.stdLattice.half` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5500 | `New.stdLattice.selfDualAddChar` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5503 | `New.stdLattice.semichar` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5504 | `New.stdLattice.traceOneAdele` | `Lib.Weil.Construction.FiniteMultiplier` | — |
| 5505 | `New.stdLevel` | `Lib.Adelic.Unitary.Defs` | definition column R149 |
| 5506 | `New.stdLevel.map` | `Lib.Adelic.Unitary.Defs` | — |
| 5510 | `New.stdLevel.reduceAt` | `Lib.Adelic.Unitary.Defs` | — |
| 5511 | `New.stdLevel.reduceFamily` | `Lib.Adelic.Unitary.CongruenceLevels` | — |
| 5513 | `New.stdLevelIndex` | `Lib.Adelic.Unitary.Defs` | — |
| 5514 | `New.stdRatPoints` | `Lib.Adelic.Unitary.Defs` | — |
| 5515 | `New.stdSpace` | `Lib.Adelic.Unitary.Defs` | definition column R46, R60, R158 |
| 5517 | `New.strongIntegral` | `Lib.General.Analysis.HolomorphicIntegrals` | — |
| 5523 | `New.symPowMatrix` | `Lib.GLn.SchurModule.Basic` | — |
| 5526 | `New.tableauPoly` | `Lib.GLn.SchurModule.Basic` | — |
| 5531 | `New.thetaChar` | `Lib.LocalGL.Green.TauFunctions` | — |
| 5532 | `New.thetaExponent` | `Lib.LocalGL.Green.TauFunctions` | — |
| 5534 | `New.thetaKernel` | `Lib.Weil.CompactLift.ThetaKernelDefs` | — |
| 5543 | `New.toAdele` | `Lib.Adelic.Adeles.Basic` | — |
| 5544 | `New.toBesselH` | `Lib.DiscreteSeries.Bessel.Basic` | — |
| 5551 | `New.toHCParam` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 5552 | `New.toPoly` | `Lib.GLn.SchurModule.Basic` | — |
| 5553 | `New.towerDeg` | `New.Reduction.Data.FieldsAndPlaces` | — |
| 5554 | `New.transporter` | `Lib.Adelic.AutomorphicForms.HeckeEigenforms` | — |
| 5556 | `New.transposeGL` | `Lib.General.Groups.CongruenceSubgroups` | — |
| 5559 | `New.tupleIdem` | `Lib.LocalGL.Green.LabelCharacters` | — |
| 5561 | `New.twiceBlockEntry` | `New.UpperBound.Objects.Weights` | — |
| 5562 | `New.twistByChar` | `Lib.GaloisRep.Pseudocharacter.SemisimpleRepresentations` | — |
| 5566 | `New.twoBlock` | `New.UpperBound.ElementaryDivisors.TwistingData` | — |
| 5567 | `New.twoRho` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 5568 | `New.typeKernel` | `Lib.Adelic.AutomorphicForms.Basic` | definition column R184 |
| 5569 | `New.uniformizer` | `Lib.Adelic.Adeles.Basic` | — |
| 5572 | `New.unitriangular` | `Lib.General.Groups.BesselGroups` | — |
| 5574 | `New.unitsMapNonUnital` | `Lib.General.Measure.HaarModulus` | — |
| 5577 | `New.unitsRep` | `Lib.ClassField.Places.GaloisDefs` | — |
| 5578 | `New.universalLevelAlgebra` | `Lib.Adelic.TraceFormula.LevelAlgebra` | — |
| 5579 | `New.vacuumFn` | `Lib.Weil.Construction.WeilData` | — |
| 5580 | `New.vacuumMeasure` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5582 | `New.valRingBelow` | `Lib.ClassField.Places.GaloisDefs` | definition column R175, R207, R219 |
| 5583 | `New.valRingCp` | `Lib.General.Algebra.AdicCompletion` | definition column R32, R33, R34, R84, R140 |
| 5584 | `New.valuationVia` | `Lib.ClassField.Places.GaloisDefs` | — |
| 5585 | `New.varpiValuation` | `Lib.CM.FormalGroup.PrimeNotation` | definition column R32, R33, R34, R84 |
| 5586 | `New.vecToMatrix` | `Lib.Weil.DualPair.Defs` | definition column R110 |
| 5587 | `New.volU` | `Lib.DiscreteSeries.Haar.CayleyChart` | definition column R211 |
| 5588 | `New.volÔ` | `Lib.Adelic.Adeles.AdditiveCharacter` | — |
| 5590 | `New.wave` | `Lib.General.Groups.BesselGroups` | — |
| 5591 | `New.weightEmbedding` | `Lib.ClassField.Places.ValuationSubrings` | — |
| 5594 | `New.weightMinors` | `Lib.DiscreteSeries.FlenstedJensen.Defs` | — |
| 5595 | `New.weilMultiplier` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5596 | `New.weylEval` | `Lib.GLn.SchurModule.Basic` | definition column R86, R101, R130, R131 |
| 5597 | `New.weylGauge` | `Lib.Adelic.AutomorphicForms.SmoothAlgebraicForms` | — |
| 5604 | `New.weylGram` | `Lib.GLn.SchurModule.Basic` | definition column R96, R113, R132 |
| 5607 | `New.weylGramOver` | `Lib.GLn.SchurModule.Basic` | definition column R96, R113, R132 |
| 5608 | `New.weylKernel` | `Lib.GLn.SchurModule.Basic` | — |
| 5609 | `New.weylNormSq` | `Lib.GLn.SchurModule.GramMatrix` | definition column R100 |
| 5610 | `New.weylRep` | `Lib.GLn.SchurModule.SchurMatrix` | — |
| 5613 | `New.wittAction` | `Lib.General.Algebra.AdicCompletion` | — |
| 5619 | `New.Ô` | `Lib.Adelic.Adeles.Basic` | — |
| 5620 | `New.Ω` | `Lib.ClassField.Places.GaloisDefs` | — |
| 5621 | `New.ψf` | `Lib.Adelic.Adeles.AdditiveCharacter` | — |
| 5626 | `New.𝒮` | `Lib.Weil.Construction.AdelicRepresentation` | — |
| 5630 | `New.𝔸` | `Lib.Adelic.Adeles.Basic` | — |
| 5631 | `New.𝔸f` | `Lib.Adelic.Adeles.Basic` | — |
| 5707 | `Not` | `Init.Prelude` | — |
| 5739 | `OfNat.ofNat` | `Init.Prelude` | — |
| 5741 | `OfScientific.ofScientific` | `Init.Data.OfScientific.Basic` | — |
| 5744 | `One.one` | `Init.Prelude` | — |
| 5745 | `One.toOfNat1` | `Init.Data.Zero` | — |
| 5756 | `Option.casesOn` | `Init.Prelude` | — |
| 5757 | `Option.decidableEqNone` | `Init.Data.Option.Basic` | — |
| 5758 | `Option.elim` | `Init.Data.Option.Basic` | — |
| 5759 | `Option.elim.match_1` | `Init.Data.Option.Basic` | — |
| 5762 | `Option.instDecidableEq.match_1` | `Init.Data.Option.Basic` | — |
| 5763 | `Option.noConfusionType` | `Init.Prelude` | — |
| 5795 | `PSigma.casesOn` | `Init.Core` | — |
| 5822 | `PeriodPair.area` | `Lib.CM.Sigma.Basic` | — |
| 5930 | `Pow.pow` | `Init.Prelude` | — |
| 5977 | `PrimitiveDirichletLZerosOnLine` | `Statements` | — |
| 5981 | `Prod.casesOn` | `Init.Prelude` | — |
| 5983 | `Prod.fst` | `Init.Prelude` | — |
| 6012 | `Prod.snd` | `Init.Prelude` | — |
| 6013 | `Prod.swap` | `Init.Data.Prod` | — |
| 6032 | `Quotient` | `Init.Core` | — |
| 6035 | `Quotient.mk` | `Init.Core` | — |
| 6063 | `Rat.add` | `Init.Data.Rat.Basic` | — |
| 6070 | `Rat.blt` | `Init.Data.Rat.Basic` | — |
| 6071 | `Rat.cast` | `Batteries.Classes.RatCast` | — |
| 6076 | `Rat.den` | `Init.Data.Rat.Basic` | — |
| 6077 | `Rat.den_nz._autoParam` | `Init.Data.Rat.Basic` | — |
| 6078 | `Rat.instAdd` | `Init.Data.Rat.Basic` | — |
| 6084 | `Rat.instIntCast` | `Init.Data.Rat.Basic` | — |
| 6085 | `Rat.instInv` | `Init.Data.Rat.Basic` | — |
| 6087 | `Rat.instLT` | `Init.Data.Rat.Basic` | — |
| 6088 | `Rat.instMul` | `Init.Data.Rat.Basic` | — |
| 6089 | `Rat.instNatCast` | `Init.Data.Rat.Basic` | — |
| 6091 | `Rat.instOfNat` | `Init.Data.Rat.Basic` | — |
| 6093 | `Rat.instPowInt` | `Init.Data.Rat.Basic` | — |
| 6094 | `Rat.instPowNat` | `Init.Data.Rat.Basic` | — |
| 6095 | `Rat.inv` | `Init.Data.Rat.Basic` | — |
| 6101 | `Rat.maybeNormalize` | `Init.Data.Rat.Basic` | — |
| 6106 | `Rat.mul` | `Init.Data.Rat.Basic` | — |
| 6117 | `Rat.num` | `Init.Data.Rat.Basic` | — |
| 6119 | `Rat.ofInt` | `Init.Data.Rat.Basic` | — |
| 6121 | `Rat.pow` | `Init.Data.Rat.Basic` | — |
| 6124 | `Rat.reduced._autoParam` | `Init.Data.Rat.Basic` | — |
| 6126 | `Rat.zpow` | `Init.Data.Rat.Basic` | — |
| 6127 | `Rat.zpow.match_1` | `Init.Data.Rat.Basic` | — |
| 6130 | `RatCast.ratCast` | `Batteries.Classes.RatCast` | — |
| 6202 | `RiemannZetaZerosOnLine` | `Statements` | — |
| 6259 | `SMul.smul` | `Init.Prelude` | — |
| 6311 | `Set.conjClosure` | `Lib.Adelic.Unitary.ComponentsAndBlockSums` | — |
| 6334 | `Setoid.r` | `Init.Core` | — |
| 6336 | `Sigma.fst` | `Init.Core` | — |
| 6340 | `Sigma.snd` | `Init.Core` | — |
| 6343 | `Singleton.singleton` | `Init.Core` | — |
| 6368 | `String.rawEndPos` | `Init.Prelude` | — |
| 6369 | `String.toByteArray` | `Init.Prelude` | — |
| 6370 | `String.toRawSubstring` | `Init.Prelude` | — |
| 6371 | `String.utf8ByteSize` | `Init.Prelude` | — |
| 6375 | `Sub.sub` | `Init.Prelude` | — |
| 6406 | `Subgroup.IsOpen` | `Lib.General.Topology` | definition column R153, R163, R224, R226 |
| 6431 | `Subgroup.quotMeasure` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 6432 | `Subgroup.quotMeasure._auto_1` | `Lib.Adelic.QuotientMeasure.Basic` | — |
| 6587 | `Subtype.casesOn` | `Init.Prelude` | — |
| 6589 | `Subtype.instDecidableEq` | `Init.Core` | — |
| 6592 | `Subtype.instDecidableEq.match_1` | `Init.Core` | — |
| 6597 | `Subtype.val` | `Init.Prelude` | — |
| 6599 | `Sum.casesOn` | `Init.Core` | — |
| 6600 | `Sum.ctorIdx` | `Init.Core` | — |
| 6601 | `Sum.elim` | `Init.Data.Sum.Basic` | — |
| 6604 | `Sum.isLeft.match_1` | `Init.Data.Sum.Basic` | — |
| 6605 | `Sum.isRight` | `Init.Data.Sum.Basic` | — |
| 6606 | `Sum.map` | `Init.Data.Sum.Basic` | — |
| 6663 | `Union.union` | `Init.Core` | — |
| 6666 | `Unit` | `Init.Prelude` | — |
| 6667 | `Unit.unit` | `Init.Prelude` | — |
| 6723 | `WellFounded.Nat.eager` | `Init.WF` | — |
| 6724 | `WellFounded.Nat.fix` | `Init.WF` | — |
| 6727 | `WellFounded.Nat.fix.go` | `Init.WF` | — |
| 6780 | `Zero.ofOfNat0` | `Init.Data.Zero` | — |
| 6781 | `Zero.toOfNat0` | `Init.Data.Zero` | — |
| 6782 | `Zero.zero` | `Init.Prelude` | — |
| 6790 | `_private.New.Reduction.Data.Magnitudes.0._auto_115` | `New.Reduction.Data.Magnitudes` | — |
| 6791 | `_private.New.Reduction.Data.Magnitudes.0._auto_121` | `New.Reduction.Data.Magnitudes` | — |
| 6794 | `autoParam` | `Init.Tactics` | — |
| 6798 | `cond` | `Init.Prelude` | — |
| 6799 | `cond.match_1` | `Init.Prelude` | — |
| 6801 | `decEq` | `Init.Prelude` | — |
| 6802 | `decidable_of_decidable_of_iff` | `Init.Core` | — |
| 6804 | `decidable_of_iff` | `Init.PropLemmas` | — |
| 6807 | `dite` | `Init.Prelude` | — |
| 6822 | `id` | `Init.Prelude` | — |
| 6823 | `inferInstance` | `Init.Prelude` | — |
| 6827 | `instAddNat` | `Init.Prelude` | — |
| 6837 | `instDecidableAnd` | `Init.Prelude` | — |
| 6839 | `instDecidableEqBool` | `Init.Prelude` | — |
| 6840 | `instDecidableEqFin` | `Init.Prelude` | — |
| 6842 | `instDecidableEqList.match_1` | `Init.Prelude` | — |
| 6843 | `instDecidableEqNat` | `Init.Prelude` | — |
| 6844 | `instDecidableEqPUnit` | `Init.Core` | — |
| 6845 | `instDecidableEqProd` | `Init.Core` | — |
| 6847 | `instDecidableEqProd.match_3` | `Init.Core` | — |
| 6848 | `instDecidableEqSum` | `Init.Core` | — |
| 6849 | `instDecidableEqSum.decEq` | `Init.Core` | — |
| 6856 | `instDecidableEqSum.decEq.match_1` | `Init.Core` | — |
| 6857 | `instDecidableNot` | `Init.Prelude` | — |
| 6859 | `instDecidableOr` | `Init.Prelude` | — |
| 6870 | `instHAdd` | `Init.Prelude` | — |
| 6871 | `instHDiv` | `Init.Prelude` | — |
| 6872 | `instHMod` | `Init.Prelude` | — |
| 6873 | `instHMul` | `Init.Prelude` | — |
| 6874 | `instHPow` | `Init.Prelude` | — |
| 6875 | `instHSMul` | `Init.Prelude` | — |
| 6876 | `instHSub` | `Init.Prelude` | — |
| 6877 | `instInhabitedNat` | `Init.Prelude` | — |
| 6883 | `instLENat` | `Init.Prelude` | — |
| 6884 | `instLTFin` | `Init.Prelude` | — |
| 6885 | `instLTNat` | `Init.Prelude` | — |
| 6888 | `instMinNat` | `Init.Prelude` | — |
| 6890 | `instMulNat` | `Init.Prelude` | — |
| 6893 | `instNatCastInt` | `Init.Data.Int.Basic` | — |
| 6894 | `instNatPowNat` | `Init.Prelude` | — |
| 6900 | `instOfNat` | `Init.Data.Int.Basic` | — |
| 6902 | `instOfNatNat` | `Init.Prelude` | — |
| 6906 | `instPowNat` | `Init.Prelude` | — |
| 6908 | `instSMulOfMul` | `Init.Prelude` | — |
| 6911 | `instSubNat` | `Init.Prelude` | — |
| 6922 | `ite` | `Init.Prelude` | — |
| 6927 | `maxOfLe` | `Init.Prelude` | — |
| 6929 | `minOfLe` | `Init.Prelude` | — |
| 6933 | `namedPattern` | `Init.Prelude` | — |
| 6939 | `npowRec` | `Init.Data.Zero` | — |
| 6940 | `npowRec._f` | `Init.Data.Zero` | — |
| 6941 | `npowRec.match_1` | `Init.Data.Zero` | — |
| 6943 | `optParam` | `Init.Prelude` | — |
| 6945 | `outParam` | `Init.Prelude` | — |
| 6950 | `rfl` | `Init.Prelude` | — |
| 6956 | `semiOutParam` | `Init.Prelude` | — |

## O anchor statements

**provenance: ai** · Anchor IDs in the node table index the rows below. A set ID opens the corresponding row in the O exposure sets. Constant IDs agree with the JSON.

| Anchor ID | Source declaration | Source file and line | Exposure set ID |
|---:|---|---|---:|
| 0 | `riemannHypothesis` | `src/Main.lean:4` | 0 |
| 1 | `riemannZeta_eq_zero_re` | `src/Main.lean:6` | 3 |
| 2 | `LFunction_ne_zero_of_half_lt_re` | `src/Main.lean:8` | 1 |
| 3 | `LFunction_eq_zero_re` | `src/Main.lean:10` | 2 |
| 4 | `LFunction_eq_zero_re_of_isPrimitive` | `src/Main.lean:12` | 4 |

### O exposure sets

**provenance: ai** · A range lists every consecutive constant ID between its endpoints. The empty set means the root type reaches no definition above the Mathlib boundary.

| Set ID | Definitions | Constant IDs |
|---:|---:|---|
| 0 | 0 | ∅ |
| 1 | 25 | 1, 17, 20, 27, 30, 39, 46–52, 60, 64, 67, 69–70, 90–94, 97–98 |
| 2 | 23 | 1, 18, 20, 27, 30, 39, 46–52, 67, 69–70, 90–94, 97–98 |
| 3 | 30 | 1, 20, 27, 30, 33, 41, 46–53, 59–60, 63–64, 67, 69–70, 84, 90–95, 97–98 |
| 4 | 23 | 1, 20, 27, 30, 39, 46–52, 67, 69–70, 76, 90–94, 97–98 |

### O definition names

**provenance: ai** · Each entry gives the originating kernel module. Lib row IDs use the matching table's own labels and distinguish declaration matches from mentions in its definitions column.

| Constant ID | Definition | Module | Lib row IDs |
|---:|---|---|---|
| 1 | `Add.add` | `Init.Prelude` | — |
| 17 | `DirichletLNonvanishingRightOfHalf` | `Statements` | — |
| 18 | `DirichletLZerosOnLine` | `Statements` | — |
| 20 | `Div.div` | `Init.Prelude` | — |
| 27 | `HAdd.hAdd` | `Init.Prelude` | — |
| 30 | `HDiv.hDiv` | `Init.Prelude` | — |
| 33 | `HMul.hMul` | `Init.Prelude` | — |
| 39 | `LT.lt` | `Init.Prelude` | — |
| 41 | `Mul.mul` | `Init.Prelude` | — |
| 46 | `Nat.add` | `Init.Prelude` | — |
| 47 | `Nat.add._f` | `Init.Prelude` | — |
| 48 | `Nat.add.match_1` | `Init.Prelude` | — |
| 49 | `Nat.below` | `Init.Prelude` | — |
| 50 | `Nat.brecOn` | `Init.Prelude` | — |
| 51 | `Nat.brecOn.go` | `Init.Prelude` | — |
| 52 | `Nat.casesOn` | `Init.Prelude` | — |
| 53 | `Nat.cast` | `Init.Data.Cast` | — |
| 59 | `NatCast.natCast` | `Init.Data.Cast` | — |
| 60 | `Ne` | `Init.Core` | — |
| 63 | `Neg.neg` | `Init.Prelude` | — |
| 64 | `Not` | `Init.Prelude` | — |
| 67 | `OfNat.ofNat` | `Init.Prelude` | — |
| 69 | `One.one` | `Init.Prelude` | — |
| 70 | `One.toOfNat1` | `Init.Data.Zero` | — |
| 76 | `PrimitiveDirichletLZerosOnLine` | `Statements` | — |
| 84 | `RiemannZetaZerosOnLine` | `Statements` | — |
| 90 | `Zero.toOfNat0` | `Init.Data.Zero` | — |
| 91 | `Zero.zero` | `Init.Prelude` | — |
| 92 | `instAddNat` | `Init.Prelude` | — |
| 93 | `instHAdd` | `Init.Prelude` | — |
| 94 | `instHDiv` | `Init.Prelude` | — |
| 95 | `instHMul` | `Init.Prelude` | — |
| 97 | `instOfNatNat` | `Init.Prelude` | — |
| 98 | `outParam` | `Init.Prelude` | — |
