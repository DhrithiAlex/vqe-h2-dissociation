import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"src"))
import numpy as np
def number(label,default,lo,hi,step=None,integer=False):
    return dict(label=label,default=default,min=lo,max=hi,step=step,integer=integer)
def choice(label,default,choices):return dict(label=label,default=default,choices=choices)
def series(name,x,y):return dict(name=name,x=np.asarray(x,float).tolist(),y=np.asarray(y,float).tolist())
def result(metrics,xlabel,ylabel,curves,note):return dict(metrics=metrics,plot=dict(xlabel=xlabel,ylabel=ylabel,series=curves),note=note)

from validation import verify_h2,particle_sector_indices
TITLE="Variational eigenvalue laboratory"
DESCRIPTION="Run a variational energy minimization in a two-site illustrative model or, with optional chemistry dependencies, the real H2 STO-3G particle sector."
PARAMS={"mode":choice("Hamiltonian","Hubbard dimer (illustrative)",["Hubbard dimer (illustrative)","H2 STO-3G (optional)"]),"interaction":number("Dimer U/t",4,0,12,.1),"distance":number("H2 bond length (angstrom)",.74,.5,2.5,.01)}
def solve(H):
    from scipy.optimize import minimize
    n=len(H);rng=np.random.default_rng(42)
    def energy(x):return float(x@H@x/(x@x)) if x@x>1e-20 else 1e6
    best=None
    for _ in range(3):
        trace=[];x=rng.normal(size=n)
        opt=minimize(energy,x,method="BFGS",callback=lambda p:trace.append(energy(p)),options={"gtol":1e-8,"maxiter":200})
        trace=[energy(x)]+trace+[energy(opt.x)]
        if best is None or opt.fun<best[0]:best=(float(opt.fun),trace)
    return best
def dimer(U):
    return np.array([[U,-2.],[-2.,0.]])
def run(mode,interaction,distance):
    if mode.startswith("H2"):
        try:
            from qiskit_nature.second_q.drivers import PySCFDriver
            from qiskit_nature.second_q.mappers import JordanWignerMapper
            problem=PySCFDriver(atom=f"H 0 0 0; H 0 0 {distance}",basis="sto3g").run()
        except ImportError as e:raise ImportError("Install qiskit, qiskit-nature and pyscf for H2 mode") from e
        H=JordanWignerMapper().map(problem.hamiltonian.second_q_op()).to_matrix();idx=particle_sector_indices(problem.num_spatial_orbitals,*problem.num_particles)
        H=H[np.ix_(idx,idx)].real+np.eye(len(idx))*problem.nuclear_repulsion_energy
        reference=verify_h2(distance)["FCI_Ha"];unit="Hartree"
    else:
        H=dimer(interaction);reference=(interaction-np.sqrt(interaction**2+16))/2;unit="t"
    value,trace=solve(H);exact=float(np.linalg.eigvalsh(H)[0]);x=np.arange(len(trace))
    return result({"Variational energy":value,"Exact eigenvalue":exact,"Independent reference":float(reference),"Absolute error":abs(value-reference),"Hamiltonian dimension":len(H)},"Optimizer iteration",f"Energy ({unit})",[series("Variational trajectory",x,trace),series("Reference",x,np.full(len(x),reference))],"Classical real-vector Rayleigh minimization, not a quantum circuit or quantum hardware VQE. Dimer is a toy Hamiltonian, not H2; optional H2 uses independent FCI and finite STO-3G basis.")
def verify():
    for U in (0.,4.,10.):
        v,_=solve(dimer(U));r=(U-np.sqrt(U*U+16))/2;assert abs(v-r)<1e-8
