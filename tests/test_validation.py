import importlib.util
import unittest
import numpy as np
from validation import particle_sector_indices,sector_ground_energy,quadratic_intercept,verify_h2
class TestValidation(unittest.TestCase):
    def test_sector(self):
        idx=particle_sector_indices(2,1,1)
        np.testing.assert_array_equal(idx,[5,6,9,10])
        H=np.diag(np.arange(16,dtype=float))
        self.assertAlmostEqual(sector_ground_energy(H,2,1,1,.7),5.7)
        H[5,0]=H[0,5]=.1
        with self.assertRaises(ValueError):sector_ground_energy(H,2,1,1)
    def test_extrapolation(self):
        self.assertAlmostEqual(quadratic_intercept([1,3,5],[-1+2*x+.4*x*x for x in [1,3,5]]),-1)
        with self.assertRaises(ValueError):quadratic_intercept([1,1,3],[1,2,3])
    @unittest.skipUnless(all(importlib.util.find_spec(x) for x in ["qiskit","qiskit_nature","pyscf"]),"chemistry stack not installed")
    def test_optional_molecular_sector(self):
        for d in (.5,.74,1.5,2.5):self.assertLess(verify_h2(d)["abs_difference_Ha"],1e-7)
