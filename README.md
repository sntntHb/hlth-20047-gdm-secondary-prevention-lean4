# HLTH-20047: Lean 4 Mathematical Model Formalization for HLTH-20047: HLTH-20047: Formal Secondary-Prevention Theory for Gestational Diabetes Mellitus (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20047-gdm-secondary-prevention-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20047-gdm-secondary-prevention-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25469145.svg)](https://doi.org/10.5281/zenodo.25469145)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20047** (Eyal Sheiner, *"Gestational Diabetes Mellitus: Long-Term Consequences for the Mother and Child Grand Challenge: How to Move on Towards Secondary Prevention?"*, *Frontiers in Clinical Diabetes and Healthcare*, 2020, `doi:10.3389/fcdhc.2020.546256`).

## Main Formalized Theorems (`GDMSecondaryPreventionResolution.lean`)
1. `postpartum_screening_cascade_gain`: Raising postpartum OGTT screening retention from $r_1$ to $r_2$ prevents strictly $(r_2 - r_1) e p_0 > 0$ additional maternal T2DM cases.
2. `dyadic_metabolic_averted_burden`: Counting offspring metabolic risk reduction $\kappa M$ strictly reduces ICER by $\frac{\kappa C}{(1+\kappa)M} > 0$.
3. `nnt_exact_reduction_by_risk_stratum`, `nnt_gdm_rational_witness`: Exact NNT collapse in post-GDM mothers ($\mathrm{NNT}_G = 5 < \mathrm{NNT}_0 = 25$).
4. `gdm_screening_intervention_sos`: Exact SOS optimality for postpartum screening vs. lifestyle/pharmacologic follow-up budget allocation.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25469145](https://doi.org/10.5281/zenodo.25469145)
- **Concept DOI (all versions):** [10.5281/zenodo.25469144](https://doi.org/10.5281/zenodo.25469144)
- **Zenodo Record:** https://zenodo.org/records/25469145

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
