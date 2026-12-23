# Results and scope

## Latest computational verification — 23 December 2026

The [GitHub Actions run 51423172689](https://github.com/DhrithiAlex/vqe-h2-dissociation/actions/runs/51423172689) tested commit `7817179962074a9b74e80565e7c8b196d9f756f0` with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Qiskit 2.6.3, Qiskit Nature 0.8.0 and PySCF 2.15.1. The classical real-vector variational H2 calculation at 0.74 Å agreed with independent FCI to within the implemented 1e-7 Ha tolerance. The separate mapped-sector checks gave:

| Bond length (Å) | Mapped sector (Ha) | FCI (Ha) | Absolute difference (Ha) |
| ---: | ---: | ---: | ---: |
| 0.50 | -1.0551597944706235 | -1.0551597944706248 | 1.33e-15 |
| 0.74 | -1.1372838344885015 | -1.1372838344885023 | 8.88e-16 |
| 1.50 | -0.9981493534714101 | -0.9981493534714101 | 0 |
| 2.50 | -0.9360549199556063 | -0.9360549199556059 | 4.44e-16 |

The default Hubbard dimer laboratory is a separate toy model; the H2 mode uses STO-3G. The browser test checked the default, changed parameters, computed result, JSON download and mobile layout. Neither result verifies the original gate-VQE/noisy-ZNE pipelines, hardware performance, or complete-basis accuracy.

## Historical results

# Results status
The previous VQE/FCI and zero-noise extrapolation figures have not been independently reproduced in the current audit. Do not cite numerical chemical-accuracy or error-reduction claims until the full benchmark is rerun in a pinned chemistry environment. The independent sector and interpolation helper in validation.py provides the next verification gate. See README.md.
