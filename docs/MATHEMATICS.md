# Variational principle and optional chemistry
For any nonzero vector x, E(x)=xᵀHx/(xᵀx) ≥ λmin(H) for real symmetric H. The lab optimizes three seeded real-vector starts with BFGS and reports the lowest observed energy. This is a classical full-sector variational benchmark, not a gate implementation or a hardware VQE run.

The default pedagogical two-site Hubbard singlet block is [[U,−2t],[−2t,0]] with t=1, with exact lower eigenvalue (U−√(U²+16))/2; it is not molecular hydrogen. H2 mode obtains a mapped STO-3G Hamiltonian from PySCF/Qiskit Nature, restricts it to the correct alpha/beta particle numbers and adds nuclear repulsion. The independent FCI benchmark is evaluated at the same bond length. The finite basis is not a complete-basis result; chemistry mode requires optional dependencies. Tests compare dimer results with its analytic solution; existing chemistry CI checks sector against FCI.

Reference: Peruzzo et al., [Nature Communications 5, 4213 (2014)](https://doi.org/10.1038/ncomms5213).
