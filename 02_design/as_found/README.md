# Photoreactor: as found

This folder keeps the design as it was found before it was brought under minimalQMS
(SOP-004 section 7a). Nothing in it is edited after it is captured. The as-found state has no
revision letter. Revision A is the first revision released under minimalQMS.

Captured 2026-12-07 by an agent (Claude) through the Fusion API, at kc's request, before the
G0 approval. No Fusion design was changed or saved. Every file was exported from the latest
version of its design at that time.

## CAD (`cad/`)

Source: Autodesk Fusion, project `SDL4`, folder `Photoreactor` (the reactor housing is in
`Photoreactor/RevB`).

| Path | Contents |
|---|---|
| `fusion_versions.csv` | Every design in `SDL4/Photoreactor` and its subfolders, with its version number and lineage id at capture. Any as-found design can be reopened from Fusion's version history by these numbers. |
| `PR_RevB_assembly v14.step` | One reactor: base, tower, insert, two LED boards with heat sinks, stir fan with two magnets, cooling fan. |
| `parts/` | `.f3d` (editable timeline) and STEP of PR_RevB_Base v2, PR_RevB_Tower2 v3, PR_RevB_Insert_8mL v3, magnet-holder v2, Magnet_NdFeB_6x2 v1 and Vial_8mL_envelope v1. |

## What the CAD shows

- The assembly has 40 occurrences. PR_RevB_Base is grounded; the others are placed by 11
  as-built joints. There are no joints and no rigid groups.
- `Vial_8mL_envelope` is hidden in the assembly, so it is missing from the assembly STEP. Its
  own files are in `parts/`.
- `magnet-holder` (the printed magnet carrier on the stir-fan hub) is not in the assembly.
- The cooling fan in the assembly is `Same_Sky_CFM-2006CF-1100-189-20`; the housing BOM and the
  DigiKey order give `CFM-2006CF-060-078-22`. Which one is on the unit is to be checked.
- Not modelled: the controller, fasteners, inserts, light pipes, thermal pads and harnesses.
- Off-the-shelf models are not exported one by one. They are in the assembly STEP and listed
  in `fusion_versions.csv`.
- The designs in `SDL4/Photoreactor` outside `RevB` and `pcb-photoreactor-rev` belong to the
  original 2024-25 photoreactor. They are listed, not exported.

## The rest of the as-found state

- The repo content before minimalQMS (PCB designs and fabrication packages, firmware, wiring
  guide, housing README and BOM, bench results): git tag `as-found`, made after kc commits the
  open edits on `codex/firmware-handoff-2026-11-23`.
- The unit differs from the released PCB files: on the working controller U_BUCK and JP_FANV
  are removed, the FAN_V trace is repaired and an external 5 V supply feeds the fans
  (`docs/bench-results.md`). Rev A is built as designed (`00_planning/plan.yaml`).
- Photos of the built unit: recommended, not yet taken.
- The as-found inventory: `inventory.csv` (SOP-004-A07).
