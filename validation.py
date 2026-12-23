"""Independent exact-sector and extrapolation checks.
Run optional H2 cross-check only with Qiskit Nature and PySCF installed.
"""
import numpy as np

def particle_sector_indices(n_spatial,n_alpha,n_beta):
    if not 0<=n_alpha<=n_spatial or not 0<=n_beta<=n_spatial:raise ValueError("invalid sector")
    mask=(1<<n_spatial)-1
    return np.array([i for i in range(1<<(2*n_spatial)) if (i&mask).bit_count()==n_alpha and (i>>n_spatial).bit_count()==n_beta])

def sector_ground_energy(H,n_spatial,n_alpha,n_beta,nuclear=0.):
    H=np.asarray(H)
    idx=particle_sector_indices(n_spatial,n_alpha,n_beta)
    if H.shape!=(1<<(2*n_spatial),)*2 or not np.allclose(H,H.conj().T):raise ValueError("invalid Hermitian Hamiltonian")
    outside=np.setdiff1d(np.arange(len(H)),idx)
    if np.max(np.abs(H[np.ix_(idx,outside)]),initial=0)>1e-8:raise ValueError("operator does not preserve sector")
    return float(np.linalg.eigvalsh(H[np.ix_(idx,idx)])[0]+nuclear)

def quadratic_intercept(scales,energies):
    x=np.asarray(scales,float);y=np.asarray(energies,float)
    if len(x)!=3 or len(y)!=3 or len(set(x))!=3 or np.any(x<=0):raise ValueError("three distinct positive scales required")
    # Explicit Lagrange weights; evaluates unique quadratic at zero.
    return float(sum(y[i]*np.prod([-x[j]/(x[i]-x[j]) for j in range(3) if j!=i]) for i in range(3)))

def verify_h2(distance):
    from qiskit_nature.second_q.drivers import PySCFDriver
    from qiskit_nature.second_q.mappers import JordanWignerMapper
    from pyscf import gto,scf,fci
    atom=f"H 0 0 0; H 0 0 {distance}"
    problem=PySCFDriver(atom=atom,basis="sto3g").run()
    H=JordanWignerMapper().map(problem.hamiltonian.second_q_op()).to_matrix()
    sector=sector_ground_energy(H,problem.num_spatial_orbitals,*problem.num_particles,problem.nuclear_repulsion_energy)
    mf=scf.RHF(gto.M(atom=atom,basis="sto-3g",verbose=0)).run()
    if not mf.converged:raise ArithmeticError("SCF did not converge")
    exact=float(fci.FCI(mf).kernel()[0])
    if abs(sector-exact)>1e-7:raise ArithmeticError(f"sector/FCI mismatch {sector-exact}")
    return {"distance_angstrom":distance,"mapped_sector_Ha":sector,"FCI_Ha":exact,"abs_difference_Ha":abs(sector-exact)}

if __name__=="__main__":
    import json
    print(json.dumps([verify_h2(d) for d in (.5,.74,1.5,2.5)],indent=2))
