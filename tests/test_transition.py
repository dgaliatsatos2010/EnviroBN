import unittest,numpy as np
from envirobn import TransitionModel
class TestTransition(unittest.TestCase):
 def test_bounds(self):
  m=TransitionModel().fit([5,10,35,55],[5,10,35,55],[15,35,55,56]); self.assertEqual(m.counts_.sum(),4); self.assertEqual(m.counts_[0,2,0],1); self.assertEqual(m.counts_[1,2,1],1); self.assertEqual(m.counts_[4,2,2],1)
 def test_probability(self):
  m=TransitionModel().fit([0],[0],[0]); p=m.predict_proba([0,5,200],[0,2,100]); np.testing.assert_allclose(p.sum(1),1); self.assertTrue((p>0).all())
 def test_formula(self):
  m=TransitionModel().fit([0],[0],[0]); np.testing.assert_allclose(m.static_cpt_[0],[.5,1/6,1/6,1/6]); np.testing.assert_allclose(m.temporal_cpt_[0,2],(np.array([1,0,0,0])+8*m.static_cpt_[0]+.5)/11)
 def test_source(self):
  s=TransitionModel().fit([1],[1],[90]); l=TransitionModel().fit([1],[1],[0]); m=TransitionModel().fit([1],[1],[0],source=s); np.testing.assert_allclose(m.temporal_cpt_[0,2],(11*l.temporal_cpt_[0,2]+20*s.temporal_cpt_[0,2])/31)
 def test_aggregate(self):
  m=TransitionModel().fit([1],[1],[0]); p=m.predict_proba([1],[1]); np.testing.assert_allclose(m.predict_exceedance([1],[1]),p[:,2:].sum(1))
 def test_static(self):
  m=TransitionModel(False).fit([5,5],[1,20],[0,80]); np.testing.assert_array_equal(m.predict_proba([5,5],[1,20])[0],m.predict_proba([5,5],[1,20])[1])
 def test_reject_invalid(self):
  for bad in [-1,np.nan,np.inf]:
   with self.assertRaises(ValueError): TransitionModel().fit([bad],[1],[1])
 def test_no_fit(self):
  with self.assertRaises(RuntimeError): TransitionModel().predict_proba([1],[1])
if __name__=='__main__': unittest.main()
