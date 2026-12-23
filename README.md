# H2 VQE dissociation benchmark

![Numerical result from the default laboratory configuration](assets/cover.png)

## Interactive numerical laboratory

**Variational eigenvalue laboratory** — a local computational application with parameter controls, calculated metrics, numerical plots and JSON export. Results are derived from the documented model and are not experimental observations.

~~~bash
python -m pip install numpy scipy
python lab.py
~~~

Open http://127.0.0.1:8000. Run the independent reference tests with `python -m unittest discover -s tests -p test_lab.py -v`. Read [the derivation, benchmarks and model limitations](docs/MATHEMATICS.md). The server binds to loopback only.

Optional H2 mode: install `qiskit==2.6.3 qiskit-nature==0.8.0 pyscf==2.15.1`. Default mode is the illustrative Hubbard dimer, not H2.

## Original project and validation record

An educational minimal-basis (STO-3G) molecular simulation. The ideal workflow compares variational electronic energy plus nuclear repulsion to FCI total energy at the same geometry and basis. The noisy workflow folds CX gates and performs a three-point quadratic extrapolation. This increases the number of CX gates, not all noise contributions equally; an extrapolated energy is not necessarily a variational upper bound. Noise parameters are simulated, not measured on a device.

**Validation status:** the complete molecular VQE/FCI and noisy/ZNE pipelines have not been independently rerun in the current environment. Previous results or chemical-accuracy claims remain unverified and are not represented as hardware data. The new independent exact-sector check compares a Jordan–Wigner mapped Hamiltonian restricted to the specified alpha and beta electron counts against PySCF FCI including nuclear repulsion, at four geometries. This exact-sector comparison passed in GitHub Actions at four bond lengths. The new classical variational H2 mode at 0.74 Å also passed the independent FCI comparison; see [Results.md](Results.md). The original gate-VQE and ZNE pipelines remain unverified.

Core tests (NumPy and SciPy): `python -m unittest discover -s tests -v`. Optional chemistry check: install Qiskit, Qiskit Nature, Qiskit Aer, Qiskit Algorithms, PySCF, Matplotlib, and SciPy in an isolated environment, then run `python validation.py`. The two original scripts remain documented examples, and their full run logs and dependency versions need a clean reproduction before release.
