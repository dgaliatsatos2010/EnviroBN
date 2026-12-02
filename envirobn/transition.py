"""Independent implementation of the fixed four-state estimator in the article."""
import numpy as np

class TransitionModel:
    current_edges = (5,10,15,25,35,50,75,100,150)
    trend_edges = (-.5,-.15,.15,.5)
    outcome_edges = (15,35,55)
    def __init__(self, temporal=True):
        self.temporal = bool(temporal)
    @staticmethod
    def _values(x, name):
        x=np.asarray(x,dtype=float)
        if x.ndim != 1 or not np.isfinite(x).all() or (x<0).any():
            raise ValueError(f'{name} must be a finite nonnegative 1-D array')
        return x
    def _encode(self,current,lag):
        current=self._values(current,'current'); lag=self._values(lag,'lag')
        if current.shape!=lag.shape: raise ValueError('current and lag must align')
        z=np.digitize(current,self.current_edges,right=True)
        r=np.digitize(np.log((current+1)/(lag+1)),self.trend_edges,right=True)
        return z,r
    def fit(self,current,lag,future,source=None):
        z,r=self._encode(current,lag); future=self._values(future,'future')
        if len(z)==0 or future.shape!=z.shape: raise ValueError('nonempty aligned training data required')
        k=np.digitize(future,self.outcome_edges,right=True)
        counts=np.zeros((10,5,4)); np.add.at(counts,(z,r,k),1)
        static=counts.sum(axis=1)+.5; static/=static.sum(axis=1,keepdims=True)
        alpha=counts+8*static[:,None,:]+.5
        if source is not None:
            if not isinstance(source,TransitionModel) or not hasattr(source,'temporal_cpt_'): raise ValueError('source must be a fitted TransitionModel')
            alpha+=20*source.temporal_cpt_
        self.counts_=counts; self.static_cpt_=static; self.temporal_cpt_=alpha/alpha.sum(axis=2,keepdims=True)
        return self
    def predict_proba(self,current,lag):
        if not hasattr(self,'temporal_cpt_'): raise RuntimeError('fit must be called first')
        z,r=self._encode(current,lag)
        return self.temporal_cpt_[z,r] if self.temporal else self.static_cpt_[z]
    def predict_exceedance(self,current,lag):
        return self.predict_proba(current,lag)[:,2:].sum(axis=1)
