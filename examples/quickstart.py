from envirobn import TransitionModel
source = TransitionModel().fit([8,24,45,80], [7,30,30,60], [10,30,50,90])
local = TransitionModel().fit([12,25,40], [10,30,37], [14,22,44], source=source)
print('Illustrative four-state probabilities:', local.predict_proba([20,40], [12,32]))
print('Illustrative P(next day >35):', local.predict_exceedance([20,40], [12,32]))
