# Leveraged-ETF-simulation

## Introduction
This codes simulates a leveraged index ETF behavior like Nasdaq2x QQQ whose daily log returns is Student-distributed. The idea is to take care of the heavy-tail behavior in the possibility to impact long-term performance. Parameters are estimated with historical data.

A leveraged index ETF is a derivative whose daily relative return is equal to the daily relative return of the index multiplied by the leverage.

$$\int_0^{+\infty}f(t)e^{-st}dt = L(s)$$

## Features

- **Student-distributed log returns** : we know that daily log returns are actually not Gaussian but heavy-tailed for huge variations. The Student distribution fits very well since it seems like a bell curve for small variations and like a Pareto tail for important variations.
- **Independant days** : we assume market days are independent. We know it is empirically false according to recent rough volatility models. But it is enough to understand how fat-tailed drops can impact long-term performance.

---

## Parameters and code structure

```python

return_daily_mean = 0.000527886843851723 # Daily index return
vol_daily = 0.016305953392414294 # Daily index volatility
exponent = 3 # Tail exponent

nsims = 1000
ndays = 40*252

leverage = 2

def student(shape:int, scale:float=1.0, loc:float=0.0, size:int=1)->np.ndarray:
```
