---
tags: [note, mathematics, analytical, operator, representation]
---

# Fourier Transform

> The **Fourier transform** expresses a function or signal as a superposition of complex exponentials $e^{i2\pi\xi x}$, changing from its values over the domain to its frequency spectrum $\hat f(\xi)$. On a finite cyclic domain it is the discrete Fourier transform; in the continuous limit it is the integral transform $\hat f(\xi)=\int_{-\infty}^{\infty} f(x)e^{-i2\pi\xi x}\,dx$.

## Formulation

> **What it is.** A change of basis, and the canonical one for translation-invariant linear operators: the complex exponentials are eigenfunctions of translation, so in the Fourier basis a convolution becomes pointwise multiplication.
>
> **Type.** A linear operator and a representational transformation. The [Fourier series](/view.html?p=notes/epistemica/signal/fourier-series.md) is the periodic case; the [integral transform](/view.html?p=notes/epistemica/signal/integral-transform.md) is the general family.
>
> **Boundary.** Linearity and translation invariance are doing the work. Without them there is no reason for the Fourier basis to diagonalize the operator, and a time-varying or nonlinear system generally mixes frequencies. The Fourier basis is also global: localizing frequency in time requires a windowed or multiscale transform.

## Where it comes from: the finite cyclic case

Take a finite signal $x\in\mathbb{R}^n$ indexed by $j=0,\dots,n-1$, and let $S$ be the cyclic shift matrix that sends each entry one place to the right and wraps the last entry around to the first. Repeating the shift $n$ times returns to the start, so $S^n=I$.

A vector left unchanged in direction by a matrix is an eigenvector. Applying $S$ $n$ times gives $\mathbf v=S^n\mathbf v=\lambda^n\mathbf v$, so every eigenvalue satisfies $\lambda^n=1$. Over the complex numbers there are $n$ solutions — the $n$th roots of unity $\lambda_k=e^{-i2\pi k/n}$. The corresponding eigenvectors are

$$\mathbf v_k[j]=e^{i2\pi kj/n},\qquad j=0,\dots,n-1,\ k=0,\dots,n-1.$$

They form a basis of $\mathbb{C}^n$: the **Fourier basis**. Any signal can be written as a linear combination of them, $x=\sum_k \hat x_k\mathbf v_k$. The coefficients are obtained by the change of basis $V^{-1}x$, where $V$ has columns $\mathbf v_k$. In components, with the standard normalization convention,

$$\hat x[k]=\frac1n\sum_{j=0}^{n-1}x[j]e^{-i2\pi kj/n},\qquad x[j]=\sum_{k=0}^{n-1}\hat x[k]e^{i2\pi kj/n}.$$

The first equation is the **discrete Fourier transform (DFT)**; the second is its inverse (IDFT). The DFT is the change from the standard basis to the Fourier basis, and the IDFT changes back.

## Convolution and circulant matrices

The cyclic shift is one member of a larger family. A **circulant matrix** $C$ is determined by its first column $\mathbf c_0$: its further columns are repeated cyclic shifts $S^k\mathbf c_0$. Acting on $x$,

$$Cx=\sum_{k=0}^{n-1}x[k]S^k\mathbf c_0,$$

which is the **circular convolution** of $x$ with the kernel $\mathbf c_0$,

$$(x\circledast \mathbf c_0)[j]=\sum_{k=0}^{n-1}x[k]\mathbf c_0[j-k\bmod n].$$

Every circulant matrix shares the Fourier basis as its eigenbasis. In matrix form,

$$C=\mathcal F^{-1}D\mathcal F,\qquad D=\operatorname{diag}(\mathcal F\mathbf c_0),$$

so a circular convolution in the standard basis becomes an element-wise multiplication in the Fourier basis:

$$Cx=x\circledast\mathbf c_0=\mathcal F^{-1}\big((\mathcal F\mathbf c_0)\odot(\mathcal F x)\big).$$

This is the finite-dimensional reason the Fourier transform is useful: it **simultaneously diagonalizes all circular convolutions**. Filtering and convolution in the time/space domain become per-frequency scaling in the spectral domain.

## The continuous limit

Replace the finite index set $\{0,\dots,n-1\}$ by $\mathbb{R}$. The discrete basis vectors become the complex exponentials

$$e_\xi(x)=e^{i2\pi\xi x},$$

and the DFT becomes the **Fourier transform**

$$\hat f(\xi)=\mathscr F f(\xi)=\int_{-\infty}^{\infty}f(x)e^{-i2\pi\xi x}\,dx,$$

with inverse

$$f(x)=\mathscr F^{-1}\hat f(x)=\int_{-\infty}^{\infty}\hat f(\xi)e^{i2\pi\xi x}\,d\xi,$$

on an appropriate class of functions. The convolution theorem transfers directly:

$$f*g=\mathscr F^{-1}\big(\mathscr F f\cdot\mathscr F g\big),$$

where $(f*g)(x)=\int f(t)g(x-t)\,dt$. The Fourier basis functions are eigenfunctions of continuous convolution: convolving $f$ with $e_\xi$ returns $\hat f(\xi)e_\xi$.

## Translation invariance: why it appears everywhere

Let $T_a$ be the translation operator $(T_a f)(x)=f(x-a)$. A linear operator $L$ is **translation-invariant** when applying the law before or after a translation gives the same result:

$$LT_a=T_aL\qquad\text{for every }a.$$

The Fourier basis function $e_\xi$ is an eigenfunction of every translation: $T_a e_\xi=e^{-i2\pi\xi a}e_\xi$. If $L$ commutes with all translations, then $Le_\xi$ has the same translation eigenvalue as $e_\xi$, and therefore must be a scalar multiple of $e_\xi$. Hence $L$ is diagonal in the Fourier basis.

In words: **any linear translation-invariant operator is a convolution in the original domain and a pure pointwise scaling in the Fourier domain.** The Fourier transform is the unique change of basis (up to normalization and ordering) that simultaneously diagonalizes all circular/translation-invariant convolutions. This is why it appears in filtering, linear systems, differential equations with constant coefficients, imaging and any problem whose laws do not depend on absolute position.

## Scope and limits

- **Normalization and ordering** are conventions. The factor $1/n$ can sit in the forward transform or the inverse; frequency order can be ascending or shifted by $n/2$. The invertibility and diagonalization properties do not depend on the convention.
- **Periodicity versus line.** The finite cyclic case wraps indices modulo $n$; the continuous non-circular case uses the real line. Sampling and zero-padding bridge the two and introduce aliasing and boundary effects.
- **Linearity and time-invariance.** Nonlinear or explicitly time-varying operators are not diagonalized by the Fourier basis; their spectral descriptions require other tools or are only local approximations.
- **Global basis.** A sinusoid has no compact support in time. The [short-time Fourier transform](/view.html?p=notes/epistemica/signal/spectrogram.md) and [wavelet transform](/view.html?p=notes/epistemica/signal/wavelet.md) trade exact frequency for temporal or scale localization.
- **Function spaces.** The continuous transform is not defined on every function; boundedness, integrability or distributional conditions are needed for the inverse and convolution theorem to hold.

## References

- Fasterik. *Where Does the Fourier Transform Come From?* (2026-12-03). https://fasterik.net/blog/where-does-the-fourier-transform-come-from/
- Hacker News discussion. https://news.ycombinator.com/item?id=46118358
- [Fourier Series](/view.html?p=notes/epistemica/signal/fourier-series.md) · [Convolution Operator](/view.html?p=notes/epistemica/signal/convolution-operator.md) · [Spectral Theorem](/view.html?p=notes/epistemica/mathematical/structure/linear/spectral-theorem.md) · [Integral Transform](/view.html?p=notes/epistemica/signal/integral-transform.md)
- Wikipedia. *Fourier transform*. https://en.wikipedia.org/wiki/Fourier_transform
- Wikipedia. *Circulant matrix*. https://en.wikipedia.org/wiki/Circulant_matrix
- Wikipedia. *Convolution theorem*. https://en.wikipedia.org/wiki/Convolution_theorem
