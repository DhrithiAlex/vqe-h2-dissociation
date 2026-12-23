# Validation — 23 December 2026

2 core numerical tests passed; the actual optional mapped H2–FCI sector consistency test was skipped because Qiskit Nature/PySCF unavailable. Full VQE/ZNE reproduction is pending.

Reproduce with `python -m unittest discover -s tests -v`. Python 3.12; numpy==2.3.5. Model and implementation checks are conditional and not peer review.

## GitHub Actions molecular reference verification

The initial numerical test run passed two core tests with one optional chemistry-stack skip. GitHub Actions then installed Qiskit 2.6.3, Qiskit Nature 0.8.0, PySCF 2.15.1 and SciPy 1.18.1 and successfully executed `python validation.py`, comparing fixed-particle-sector Jordan–Wigner energies to PySCF FCI at four H2 separations in the STO-3G basis (including nuclear repulsion).

| Separation (Å) | Mapped sector (Ha) | FCI (Ha) | Absolute difference (Ha) |
| ---: | ---: | ---: | ---: |
| 0.50 | -1.0551597944706235 | -1.0551597944706248 | 1.33e-15 |
| 0.74 | -1.1372838344885023 | -1.1372838344885023 | 0 |
| 1.50 | -0.9981493534714101 | -0.9981493534714101 | 0 |
| 2.50 | -0.9360549199556063 | -0.9360549199556059 | 4.44e-16 |

All differences satisfy the implemented 1e-7 Ha tolerance. [CI evidence](https://github.com/DhrithiAlex/vqe-h2-dissociation/actions/runs/51356192364) (tested commit `74c0f24cfa580e54f27220c04b79e65e8c202542`). This checks the exact molecular reference energies; complete variational optimization and noisy ZNE pipeline reproduction remain pending.


## Latest computational verification — 23 December 2026

The [GitHub Actions run 51423172689](https://github.com/DhrithiAlex/vqe-h2-dissociation/actions/runs/51423172689) tested commit `7817179962074a9b74e80565e7c8b196d9f756f0` with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Qiskit 2.6.3, Qiskit Nature 0.8.0 and PySCF 2.15.1. The classical real-vector variational H2 calculation at 0.74 Å agreed with independent FCI to within the implemented 1e-7 Ha tolerance. The separate mapped-sector checks gave:

| Bond length (Å) | Mapped sector (Ha) | FCI (Ha) | Absolute difference (Ha) |
| ---: | ---: | ---: | ---: |
| 0.50 | -1.0551597944706235 | -1.0551597944706248 | 1.33e-15 |
| 0.74 | -1.1372838344885015 | -1.1372838344885023 | 8.88e-16 |
| 1.50 | -0.9981493534714101 | -0.9981493534714101 | 0 |
| 2.50 | -0.9360549199556063 | -0.9360549199556059 | 4.44e-16 |

The default Hubbard dimer laboratory is a separate toy model; the H2 mode uses STO-3G. The browser test checked the default, changed parameters, computed result, JSON download and mobile layout. Neither result verifies the original gate-VQE/noisy-ZNE pipelines, hardware performance, or complete-basis accuracy.
