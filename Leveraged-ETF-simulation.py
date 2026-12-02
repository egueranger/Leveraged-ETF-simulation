import matplotlib.pyplot as plt
import numpy as np

return_daily_mean = 0.000527886843851723 # Daily index return
vol_daily = 0.016305953392414294 # Daily index volatility
exponent = 3 # Tail exponent

nsims = 1000
ndays = 40*252

leverage = 2

def student(shape:int, scale:float=1.0, loc:float=0.0, size:int=1)->np.ndarray:
    return np.random.normal(loc, scale*np.sqrt((exponent-2)/exponent), size)/np.sqrt(np.random.chisquare(shape, size)/shape)

logreturns = np.resize(student(exponent, vol_daily, return_daily_mean, ndays*nsims), (nsims, ndays))

returns = np.exp(logreturns)-1.0

cagr = (1.0+np.maximum(returns, -1.0)).prod(axis=1)**(252/ndays)-1.0
cagr_leveraged = (1.0+np.maximum(leverage*returns, -1.0)).prod(axis=1)**(252/ndays)-1.0

# Plot Nasdaq1x ETF
print(100*cagr.mean(), 100*cagr.std())
plt.hist(100*cagr, bins=100, color='grey')
plt.xlabel('CAGR (%)')
plt.ylabel('Count')
plt.title('ETF Nasdaq simulation with Student-distributed daily log returns')
plt.show()

#Plot Nasdaq2x ETF (QQQ)
print(100*cagr_leveraged.mean(), 100*cagr_leveraged.std())
plt.hist(100*cagr_leveraged, bins=100, color='grey')
plt.xlabel('CAGR (%)')
plt.ylabel('Count')
plt.title('Nasdaqx2 ETF LQQ simulation with Student-distributed daily log returns')
plt.show()

#===========================================================================
# Outputs
#===========================================================================
#
# 20.48670888474981 4.966233907939555
# 32.85464736530946 23.980428554511516
