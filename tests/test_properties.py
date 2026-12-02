import unittest
import numpy as np
from envirobn import TransitionModel

class Properties(unittest.TestCase):
    def setUp(self):
        r=np.random.default_rng(42)
        self.current=r.lognormal(3,1,1000)
        self.lag=r.lognormal(3,1,1000)
        self.future=r.lognormal(3,1,1000)
        self.m=TransitionModel().fit(self.current,self.lag,self.future)
    def test_permutation_invariance(self):
        j=np.random.default_rng(3).permutation(len(self.current))
        n=TransitionModel().fit(self.current[j],self.lag[j],self.future[j])
        np.testing.assert_array_equal(n.temporal_cpt_,self.m.temporal_cpt_)
    def test_repeated_fit_determinism(self):
        p=self.m.predict_proba(self.current,self.lag)
        self.m.fit(self.current,self.lag,self.future)
        np.testing.assert_array_equal(p,self.m.predict_proba(self.current,self.lag))
    def test_batch_single_parity(self):
        p=self.m.predict_proba(self.current[:10],self.lag[:10])
        q=np.concatenate([self.m.predict_proba([c],[l]) for c,l in zip(self.current[:10],self.lag[:10])])
        np.testing.assert_array_equal(p,q)
    def test_source_immutability(self):
        a=self.m.temporal_cpt_.copy()
        TransitionModel().fit([1],[1],[90],source=self.m)
        np.testing.assert_array_equal(a,self.m.temporal_cpt_)
    def test_no_source_does_not_inherit_previous_fit(self):
        n=TransitionModel().fit([1],[1],[90],source=self.m)
        n.fit([1],[1],[90]); b=TransitionModel().fit([1],[1],[90])
        np.testing.assert_array_equal(n.temporal_cpt_,b.temporal_cpt_)
    def test_empty_predict(self):
        self.assertEqual(self.m.predict_proba([],[]).shape,(0,4))
    def test_empty_train_rejected(self):
        with self.assertRaises(ValueError):TransitionModel().fit([],[],[])
    def test_misalignment(self):
        with self.assertRaises(ValueError):self.m.predict_proba([1,2],[1])
        with self.assertRaises(ValueError):TransitionModel().fit([1],[1],[1,2])
    def test_unfitted_source(self):
        with self.assertRaises(ValueError):TransitionModel().fit([1],[1],[1],source=TransitionModel())
    def test_all_outcome_boundaries(self):
        n=TransitionModel().fit([0]*6,[0]*6,[15,15.0001,35,35.0001,55,55.0001])
        np.testing.assert_array_equal(n.counts_[0,2],[1,2,2,1])
    def test_sparse_single_class_and_empty_cells(self):
        n=TransitionModel().fit([1],[1],[0])
        self.assertTrue(np.all(n.temporal_cpt_>0))
        np.testing.assert_allclose(n.temporal_cpt_.sum(axis=2),1,atol=1e-14)
    def test_no_future_argument_at_inference(self):
        import inspect
        self.assertEqual(list(inspect.signature(self.m.predict_proba).parameters),['current','lag'])
if __name__=='__main__':unittest.main()
