# Leveraged-ETF-simulation

## Introduction and motivation
This code simulates a leveraged index ETF behavior like Nasdaq2x LQQ whose daily log returns is Student-distributed. The idea is to care about the heavy-tail behavior in the possibility to impact long-term performance. Parameters are estimated with historical data.

A 2x leveraged index ETF is a derivative whose daily relative return is equal to the daily relative return of the index multiplied by two. For example, if the market drops by 20 % in a day, my ETF drops by 40 %. If the market rises by 25 % in a day, my ETF rises by 50 %. At the end of the day the position is liquidated and leverage is adapted to keep a 1:1 ratio between equities and loans, i.e. a x2 leverage. If the index rises we need to borrow more, otherwise we need to refund to stay on a 2x leverage.

Note that if both of the previous example days happen in a row, an investor who has invested 100 in a non-leveraged index ETF will see the position drop to 80 and then return to 100, while an investor who has invested 100 in the leveraged ETF will see the position drop to 60 and then going to 90. The index reached the same level after two days but the leveraged ETF lost 10 % just because of the volatility. This phenomenon is called as **bêta-slippage**, when the long-term performance of a derivative product level can derive from the underlying index level.

One can understand formally this idea with a stochastic calculus point of view. We assume the index $(S_t)_{t\geq0}$ satisfies the Stochastic Differential Equation (SDE)
$$\frac{dS_t}{S_t} = r\mathrm{d}t+\sigma\mathrm{d}B_t,$$
where $r$ is the average daily return, $\sigma$ is the daily volatility and $(B_t)_{t\geq0}$ is a standard Brownian motion on the filtered probability space $\left(\Omega, \mathcal{F}, \left(\mathcal{F}_t\right)_{t\geq 0}, \mathbb{P}\right)$.
Hence the Lx-leveraged ETF share price $(X_t)_{t\geq0}$ satisfies the SDE
$$\frac{dX_t}{X_t} = Lr\mathrm{d}t+L\sigma\mathrm{d}B_t,$$
and according to Itô's lemma
$$d\log S_t = \left(Lr-L^2\frac{\sigma^2}{2}\right)\mathrm{d}t + L\sigma \mathrm{d}B_t.$$
The expectation of the semimartingale $(\log S_t)_{t\geq0}$ is then driven by the drift
$$\left(Lr-L^2\frac{\sigma^2}{2}\right)t.$$
We can easily see that the coefficient is not linear in $L$ but quadratic and if $L$ is too big
$$Lr-L^2\frac{\sigma^2}{2} < 0,$$
and
$$X_t \underset{\underset{t\to+\infty}{\longrightarrow}}{a.s.} 0.$$

The expectation does not depend on the volatility but the limit does. We can interpret the $L\sigma^2/2$ as a bêta-slippage term : the drift and the limit of the semimartingale depends on the volatility. 

## Features and hypothesis

- **Student-distributed log returns** : we know that daily log returns are actually not Gaussian but heavy-tailed for huge variations. The Student distribution fits very well since it seems like a bell curve for small variations and like a Pareto tail for important variations.
- **Independent days** : we assume market days are independent. We know it is empirically false according to recent rough volatility models. But it is enough to understand how fat-tailed drops can impact long-term performance.
- **No fees** : we consider there is no fee on the derivative. Further order, broker fees and market spread, investing with a 2x leveraged ETF implies to borrow money at a certain rate including the risk-free rate and the risk premium related to the ETF fund credit risk -practically quite low. Practically, a leveraged ETF can cost several percents per year.
- **Monte-Carlo simulation** : we run the simulation for several index trajectories and compute for each of them the Compound Annual Global Return (CAGR)

## Parameters and code structure

```python
return_daily_mean = 0.000527886843851723 # Daily index return
vol_daily = 0.016305953392414294 # Daily index volatility
exponent = 3 # Tail exponent

nsims = 1000
ndays = 40*252

leverage = 2
```

## Outputs and comments
```python
20.48670888474981 4.966233907939555
32.85464736530946 23.980428554511516
```

The initial index provides a quality 20 % per year return with a 5 % standard deviation which represents uncertainty on long-term economic growth.
Even if the average CAGR of the 2x-leveraged ETF is 12 % higher the uncertainty is much bigger and there is a certain probability to lose all one's capital in case the market crashes by more than 50 % in a day.

At the end of the day we wouldn't recommend such a financial instument in a common buy-and-hold strategy over the long run. There is one-in-six chance to loose money or, even worse, to get rinsed even is the underlying index grows over the long run.
