---
tags: [note, smoothing, estimation]
order: 0
---

# Smoothing

> This note examines smoothing techniques for reducing noise and short-term fluctuations in financial time series while preserving relevant trends, temporal dependencies, cyclical structures, and turning points necessary for market analysis and signal extraction.

## What is the essence of data smoothing?

> **Data smoothing** is the process of reducing irregular, short-term fluctuations and observational noise in a dataset to reveal its underlying patterns, trends, and structural regularities without mistaking transient variations for meaningful changes in the phenomenon being observed.

> Smoothing: R → R′. Where R′ is a smoothed representation of R.

> Rather than asking which smoothing technique is best, we should first ask which properties of the original representation must remain invariant for the intended analytical purposes. The answer determines which smoothing transformations are admissible.

## How to Evaluate a Smoothed Representation?

> A smoothed representation should be evaluated by determining whether it reduces irrelevant fluctuations and observational noise while preserving the underlying structure, meaningful patterns, and significant variations of the original data.

> Does it reduce irrelevant variations? Does it preserve relevant information?

> What does 'preserved relevant means'?  It means that you have preserve an invariance, for futher exploration. Can they be a one smoothing technique to rule them all? Or will they be orthogonalies on the properties to be preserved, that will rule out universabilty?

| Criterion | Description |
|---|---|
| Noise Reduction | How effectively does smoothing suppress irregular fluctuations and random noise? |
| Trend Preservation | Does it preserve the underlying trends and directional movements? |
| Structural Preservation | Does it retain relevant structural features, such as cycles, turning points, and recurring patterns? |
| Signal Distortion | To what extent does smoothing alter or eliminate meaningful information? |
| Responsiveness | How quickly does the smoothed representation reflect genuine changes in the underlying phenomenon? |
| Stability | Does it produce a stable representation rather than overreacting to individual observations? |
| Information Loss | How much information from the original dataset is discarded or obscured? |
| Robustness | Does the representation remain useful under different parameter settings and observation windows? |

## Smoothing Technique Space

> ▶ **Open the [Smoothing Playground](/corpus/notes/epistemica/playground/smoothing-playground.html)** — simulate a series under changing distributions and compare these smoothers live.

> **The smoothing family is a space, not a list.** Techniques differ in whether they fit locally or globally, linearly or nonlinearly, causally or using future observations, deterministically or through a probabilistic model, and over time or space. No single smoother is universal: each preserves some structure (trend, peaks, edges, cycles, state) at the cost of another (resolution, lag, endpoints, distributional shape).

| Family | Technique | Description | Characteristic / Scope (what it preserves) | Limits |
| --- | --- | --- | --- | --- |
| Local window | [Simple moving average (SMA)](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) | Equal-weight average over a trailing window | Reduces variance; preserves local level | Lag, fixed window; distorts peaks |
| Local window | [Centered moving average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) | Symmetric window around each point | No phase lag; preserves trend | Uses future values; not causal |
| Local window | [Cumulative moving average (CMA)](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) | Average of all observations up to $t$ | Stable long-run level | Insensitive to recent change |
| Local window | [Weighted moving average (WMA)](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) | Distance- or recency-weighted window | Lets recent or central values count more | Weights are arbitrary; lag remains |
| Local window | [Exponential moving average (EMA)](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) | Recursive geometric weights | Streaming-friendly; smooth trend | Lag and alpha sensitivity |
| Local window | [Gaussian filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Convolution with a Gaussian kernel | Maximal smoothing for a given support; isotropic | Blurs edges and peaks |
| Local window | [Boxcar / box blur](/view.html?p=notes/epistemica/inference/filter/filter.md) | Equal weights over a rectangular window | Simple, fast | Poor frequency response; ringing |
| Local window | [Binomial filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Repeatedly smoothed 1-2-1 weights | Smooth frequency response; near-Gaussian | Fixed small support per pass |
| Local window | [Triangular / Bartlett filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Linear taper window | Reduces sidelobes relative to boxcar | Wider main lobe |
| Local polynomial | [Savitzky–Golay](/view.html?p=notes/epistemica/inference/smoothing/savitzky-golay.md) | Least-squares local polynomial over a window | Preserves peak heights and width | Overshoots at sharp steps; fixed window |
| Kernel | [Nadaraya–Watson](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Kernel-weighted local constant | Non-parametric trend; simple | Boundary and peak bias |
| Kernel | [Local linear regression](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Kernel-weighted linear fit at each point | Reduces boundary bias | Still biased at curvature |
| Kernel | [Local polynomial regression](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Kernel-weighted polynomial fit | Preserves curvature and peaks | Higher variance; degree and bandwidth sensitive |
| Kernel | [LOESS / LOWESS](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Local polynomial with tricube weights; LOWESS adds robustness iterations | Flexible trend; resists outliers | Computationally heavier; bandwidth sensitive |
| Kernel | [k-nearest-neighbour smoother](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Average of the $k$ nearest observations | Adapts to local density | Discontinuous; poor tails |
| Kernel | [Moving least squares](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) | Weighted polynomial fit at each query point | Smooth surface over scattered data | Kernel and support choice matters |
| Exponential | [Simple exponential smoothing (SES)](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) | Recursive level update | Stable level estimate; online use | No trend or seasonality |
| Exponential | [Holt linear trend](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) | Exponential smoothing with level and trend | Tracks linear trend | Trend can overshoot at turning points |
| Exponential | [Damped trend](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) | Holt trend with a damping parameter | Long-run forecasts level off | Damping parameter must be estimated |
| Exponential | [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) | Exponential smoothing with seasonal components | Tracks trend and seasonality | Needs sufficient seasonal history |
| Exponential | [ETS state-space models](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) | Likelihood-based exponential smoothing models | Prediction intervals; model selection | Forecast model, not only a smoother |
| Spline | [Cubic smoothing spline](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) | Penalized least squares with an integrated squared second derivative penalty | Smooth global trend; tunable smoothness | Endpoint and jump artefacts |
| Spline | [P-spline](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) | B-spline basis with a difference penalty on coefficients | Scalable flexible smoothing | Basis and penalty choice |
| Spline | [B-spline regression](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) | Least-squares fit on a B-spline basis | Compact smooth representation | Knot placement matters |
| Penalized | [Whittaker smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) | Difference penalty on the whole series | Handles missing values and irregular spacing | Penalty order and $\lambda$ selection |
| Penalized | [Hodrick–Prescott (HP)](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md) | Second-difference penalty on a time series | Smooth macro trend | Endpoint bias; can generate spurious cycles |
| Penalized | [L1 trend filtering](/view.html?p=notes/epistemica/inference/smoothing/l1-trend-filtering.md) | Total-variation penalty on slopes | Piecewise-linear trend; sharp turning points | Non-smooth; tuning needed |
| Penalized | [Ridge / Tikhonov regularization](/view.html?p=notes/epistemica/inference/smoothing/ridge-tikhonov-regularization.md) | Penalty on coefficient size or derivatives | Closed-form linear smoother | Shrinks genuine signal; penalty choice |
| Nonlinear / spatial | [Total-variation denoising](/view.html?p=notes/epistemica/inference/smoothing/total-variation-denoising.md) | Penalizes total variation of the estimate | Piecewise-constant regions and edges | Staircase artefacts |
| Spectral | [Low-pass FIR / IIR filters](/view.html?p=notes/epistemica/inference/filter/filter.md) | Attenuate frequencies above a cutoff | Explicit frequency response | Phase and group delay; ringing |
| Spectral | [Butterworth filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Maximally flat passband | No ripple in passband | Gentle roll-off |
| Spectral | [Chebyshev filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Equiripple passband or stopband | Sharp transition | Ripple |
| Spectral | [Elliptic (Cauer) filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Equiripple in both bands | Sharpest transition for an order | Ripple in both bands |
| Spectral | [Bessel filter](/view.html?p=notes/epistemica/inference/filter/filter.md) | Maximally flat group delay | Preserves waveform shape | Slow roll-off |
| Spectral | [Windowed-sinc / raised-cosine](/view.html?p=notes/epistemica/inference/filter/filter.md) | Ideal low-pass approximated by a window | Tunable cutoff and transition | Gibbs ringing; window trade-off |
| Spectral | [Wiener filter](/view.html?p=notes/epistemica/signal/wiener-filter.md) | Minimum mean-square-error linear filter | Optimal under known signal and noise spectra | Needs spectra or model; stationary assumption |
| Spectral | [Fourier truncation](/view.html?p=notes/epistemica/signal/fourier-transform.md) | Keep low-frequency Fourier modes | Global smooth approximation | Gibb’s phenomenon at discontinuities |
| Spectral | [Wavelet denoising](/view.html?p=notes/epistemica/inference/smoothing/wavelet-denoising.md) | Threshold wavelet coefficients | Preserves transients and multi-scale structure | Threshold, wavelet and level choice |
| Spectral / cycle | [Baxter–King filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) | Symmetric band-pass approximation | Isolates business-cycle frequencies | Endpoint truncation; finite approximation |
| Spectral / cycle | [Christiano–Fitzgerald filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) | Asymmetric band-pass approximation | Better endpoints than symmetric filters | Approximation error; future-data use |
| Spectral / cycle | [Hamilton filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) | Regression on recent lags | Avoids future-data leakage | Model and lag choice |
| Model-based | [Kalman filter](/view.html?p=notes/epistemica/inference/filter/kalman-filter.md) | Recursive Bayesian state estimation | Optimal under linear Gaussian assumptions | Model misspecification; Gaussian assumption |
| Model-based | [Rauch–Tung–Striebel smoother](/view.html?p=notes/epistemica/inference/smoothing/rauch-tung-striebel-smoother.md) | Kalman forward filter plus backward pass | Optimal smoothed state trajectory | Requires full state-space model |
| Model-based | [Extended Kalman smoother](/view.html?p=notes/epistemica/inference/smoothing/extended-kalman-smoother.md) | Nonlinear Kalman linearisation | Handles moderate nonlinearity | Linearisation error |
| Model-based | [Unscented Kalman smoother](/view.html?p=notes/epistemica/inference/smoothing/unscented-kalman-smoother.md) | Sigma-point Kalman approximation | Handles moderate nonlinearity | Sigma-point error |
| Model-based | [Ensemble Kalman smoother](/view.html?p=notes/epistemica/inference/smoothing/ensemble-kalman-smoother.md) | Monte Carlo ensemble approximation | High-dimensional nonlinear state | Ensemble size and covariance sampling error |
| Model-based | [Particle smoother](/view.html?p=notes/epistemica/inference/smoothing/particle-smoother.md) | Sequential Monte Carlo posterior approximation | Nonlinear non-Gaussian states | Degeneracy; particle count; cost |
| Model-based | [Hidden Markov smoother](/view.html?p=notes/epistemica/inference/smoothing/hidden-markov-smoother.md) | Forward–backward state probabilities | Discrete latent states | Markov and emission assumptions |
| Model-based | [Gaussian-process smoother / kriging](/view.html?p=notes/epistemica/inference/smoothing/gaussian-process-smoother.md) | Posterior over functions | Smooth interpolation with uncertainty bands | O(n³) cost; kernel choice |
| Model-based | [H∞ filter](/view.html?p=notes/epistemica/inference/state-estimation.md) | Worst-case robust state estimation | Robust to model uncertainty | Less efficient under exact Gaussian noise |
| Nonlinear / spatial | [Median filter](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md) | Window median | Preserves steps; removes impulses | Nonlinear; loses fine details |
| Nonlinear / spatial | [Weighted median](/view.html?p=notes/epistemica/inference/smoothing/weighted-median-filter.md) | Distance- or similarity-weighted median | Balanced edge preservation and smoothing | Window and weights |
| Nonlinear / spatial | [Bilateral filter](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md) | Spatial and intensity range weights | Edges while smoothing similar regions | Range scale; gradient reversal; cost |
| Nonlinear / spatial | [Guided filter](/view.html?p=notes/epistemica/inference/smoothing/guided-filter.md) | Local linear model from a guide | Edge-aware filtering in O(n) | Guide image choice; halo artefacts |
| Nonlinear / spatial | [Non-local means](/view.html?p=notes/epistemica/inference/smoothing/non-local-means.md) | Patch-similarity weighted average | Repeating texture and structure | Expensive; patch size and h |
| Nonlinear / spatial | [Anisotropic diffusion](/view.html?p=notes/epistemica/inference/smoothing/anisotropic-diffusion.md) | Edge-aware PDE diffusion | Boundaries and coherent structures | Iteration count; staircase artefacts |
| Nonlinear / spatial | [Morphological smoothing](/view.html?p=notes/epistemica/inference/smoothing/morphological-smoothing.md) | Open or close with structuring elements | Removes features below a scale | Shape-dependent; can erase small structures |
| Decomposition | [STL / seasonal-trend decomposition](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) | LOESS trend plus seasonal and remainder | Changing seasonality; interpretable components | LOESS parameters; needs seasonal span |
| Decomposition | [X-13ARIMA-SEATS](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) | ARIMA-based seasonal adjustment | Official seasonal adjustment with diagnostics | Model and revision sensitivity |
| Density / distribution | [Kernel density estimation (KDE)](/view.html?p=notes/epistemica/inference/visualization.md) | Kernel-weighted density estimate | Distribution shape and modes | Bandwidth; boundary bias |
| Density / distribution | [Histogram / bin smoothing](/view.html?p=notes/epistemica/inference/visualization.md) | Optimised bin width or smoothed bin counts | Simple distribution summary | Binning dependence; resolution loss |
| Density / distribution | [Convolution smoothing](/view.html?p=notes/epistemica/signal/convolution-operator.md) | Convolve a function or measure with a kernel | Smooth approximation of a representation | Kernel bandwidth; blurring |
| Mathematical | [Mollification](/view.html?p=notes/epistemica/mathematical/mapping/distribution/test-function.md) | Convolve with a smooth mollifier | Smooth approximation recovering the original in the limit | Requires kernel support and convergence argument |
| Mathematical | [Coarse-graining](/view.html?p=notes/epistemica/meta/theory/coarse-graining.md) | Map to a lower-resolution description | Retains adequate description at a chosen scale | Claim of adequacy; information loss |
## Smoother Families

Families group concrete smoothers by their defining mechanism, not by a shared implementation. The family hubs are thin indexes; the concrete method notes live in the shelf.

### Edge-preserving

Edge-preserving smoothers reduce noise while retaining sharp transitions. They are nonlinear, so they trade the closed-form analysis of linear smoothers for edge awareness; shared limits include staircase artefacts, altered texture, and strong parameter sensitivity. See the [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) hub and its concrete methods: [median](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md), [weighted median](/view.html?p=notes/epistemica/inference/smoothing/weighted-median-filter.md), [bilateral](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md), [guided](/view.html?p=notes/epistemica/inference/smoothing/guided-filter.md), [non-local means](/view.html?p=notes/epistemica/inference/smoothing/non-local-means.md), [anisotropic diffusion](/view.html?p=notes/epistemica/inference/smoothing/anisotropic-diffusion.md), [morphological](/view.html?p=notes/epistemica/inference/smoothing/morphological-smoothing.md), and [total-variation denoising](/view.html?p=notes/epistemica/inference/smoothing/total-variation-denoising.md).

### Kalman and Bayesian

Bayesian smoothers estimate a latent state trajectory from all observations in the window — past and future. They are model-based: the smoother is only as good as the state-space model and noise assumptions, and nonlinear/non-Gaussian variants trade exactness for approximation. See the [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) hub and its concrete methods: [Rauch–Tung–Striebel](/view.html?p=notes/epistemica/inference/smoothing/rauch-tung-striebel-smoother.md), [extended Kalman](/view.html?p=notes/epistemica/inference/smoothing/extended-kalman-smoother.md), [unscented Kalman](/view.html?p=notes/epistemica/inference/smoothing/unscented-kalman-smoother.md), [ensemble Kalman](/view.html?p=notes/epistemica/inference/smoothing/ensemble-kalman-smoother.md), [particle smoother](/view.html?p=notes/epistemica/inference/smoothing/particle-smoother.md), [hidden Markov](/view.html?p=notes/epistemica/inference/smoothing/hidden-markov-smoother.md), and [Gaussian-process smoother](/view.html?p=notes/epistemica/inference/smoothing/gaussian-process-smoother.md).

### Penalized

Penalized smoothers minimise fidelity to the observations plus a penalty on roughness — differences, slopes, or coefficient size. The penalty, not a spline basis, is the defining mechanism; shared limits include tuning-parameter sensitivity, endpoint bias, and oversmoothing. See the [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) hub and its concrete methods: [Whittaker](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md), [Hodrick–Prescott](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md), [L1 trend filtering](/view.html?p=notes/epistemica/inference/smoothing/l1-trend-filtering.md), and [ridge/Tikhonov](/view.html?p=notes/epistemica/inference/smoothing/ridge-tikhonov-regularization.md).

## QA

### What makes a smoother edge-preserving?

> The weights or update rule depend on the data locally, so averaging is suppressed across a large jump. Median and morphological methods are rank/order based; bilateral, guided, non-local means and anisotropic diffusion use value or patch similarity. The family is defined by the invariance it protects — sharp transitions — not by a single algorithm.

### What makes a smoother Bayesian or Kalman?

> The smoothed estimate is a posterior or conditional expectation over a latent state trajectory under a state-space model, using both past and future observations. Filtering is causal; smoothing is off-line. Linear-Gaussian models admit the exact RTS recursion; nonlinear or non-Gaussian models require linearisation, sigma points, ensembles, particles, or a discrete forward–backward pass.

### What makes a smoother penalized?

> The estimator is the minimiser of a fidelity term plus a roughness penalty. Whittaker, HP, L1 trend filtering and ridge/Tikhonov differ in the penalty operator (differences, slopes, coefficient size) and in whether the penalty is L2 or L1. The cubic smoothing spline and P-spline are penalized splines and live with the spline family.

### Why is a family hub not a concrete smoother note?

> The hub states the family's defining trade-off and shared limits; the concrete note states one estimator, its parameters, its formula, and its own references. Keeping them separate stops a family page from becoming a catalogue of unrelated methods.

### When does a method belong to more than one family?

> When two classifications cut the method along different axes. P-spline is a spline-basis method and a penalized smoother; HP is a penalized smoother and an economic trend filter; total-variation denoising is edge-preserving and variational. The note files the method under its primary mechanism and cross-links the other family.

### What is the relation with filter, and estate estimation?

> **Filter.** A [filter](/view.html?p=notes/epistemica/inference/filter/filter.md) is a selective transformation operator whose purpose is not merely smoothing; smoothing is one operation a filter can perform. The filter catalog keeps the broader class, while this directory collects the estimators whose objective is the smoothed signal itself.

> **Observation.** [Observation](/view.html?p=notes/epistemica/observation/readme.md) owns the raw and derived form of the data — variables, units, ratios, logs, indices. Smoothing takes that series as input and estimates the signal underneath it, so it belongs with inference rather than representation.

> **Signal processing.** The [Signal Processing](/view.html?p=notes/epistemica/signal/signal-processing.md) shelf owns the transform toolkit — Fourier, convolution, wavelets, the Wiener filter — that smoothing filters are built from.

## References

- [Smoothing](https://en.wikipedia.org/wiki/Smoothing)
- [Moving average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — a linear local smoother and low-pass filter.
- [Savitzky–Golay](/view.html?p=notes/epistemica/inference/smoothing/savitzky-golay.md) — local polynomial smoothing that preserves peak shape.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the general account of selective transformation operators.
- [State Estimation](/view.html?p=notes/epistemica/inference/state-estimation.md) — filters and smoothers over dynamic states.
- [Signal Processing](/view.html?p=notes/epistemica/signal/signal-processing.md) — the signal-processing toolkit behind these smoothers.
- [Coarse-Graining](/view.html?p=notes/epistemica/meta/theory/coarse-graining.md) — how smoothing relates to approximation and aggregation.
