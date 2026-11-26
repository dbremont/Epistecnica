---
tags: [note, mathematics]
---

# Prime Number

> A **prime number** is a natural number greater than 1 whose only positive divisors are 1 and itself. The primes are the multiplicative atoms of the integers: every natural number greater than 1 is a product of primes, and the factorisation is unique. There are infinitely many of them, they thin out as the numbers grow, and no simple formula produces them all — which is why their distribution is still one of the deepest problems in mathematics.

## What a prime is

Euclid's proof of infinitude is the model of a negative argument: assume a finite list, multiply the members and add one, and the result is divisible by none of them. The **fundamental theorem of arithmetic** follows from the same divisibility: every integer greater than 1 factors uniquely into primes. The **sieve of Eratosthenes** turns the definition into a procedure, and it is still the shape of most practical prime generation.

## How many, and where

Let $\pi(x)$ be the number of primes not exceeding $x$. The **prime number theorem** gives $\pi(x) \sim x/\log x$: the primes are dense at small scales and sparse at large ones, with a density that decays like $1/\log x$. The refinement of that estimate is governed by the zeros of the [Riemann zeta function](/view.html?p=notes/epistemica/mathematical/number/riemann-zeta-function.md) — which is why the [Riemann hypothesis](/view.html?p=notes/epistemica/mathematical/number/riemann-zeta-function.md) is a statement about primes, not about a function.

Between the two extremes — "infinitely many" and "distributed like $x/\log x$" — sits the local structure: gaps, clusters, progressions, and the patterns that the eye can see but the theory cannot yet explain.

## The Ulam spiral

The **Ulam spiral** was discovered by Stanisław Ulam in 1963, while he was sketching the integers during a dull meeting. It is the simplest possible experiment on prime distribution, and it produces the most striking picture in the subject.

### How it works

1. Write the positive integers consecutively in a square spiral, starting at 1 in the centre.
2. Test each number for primality.
3. Mark the primes and leave the composites unmarked.

### Why diagonal patterns emerge

The prominent diagonals are not accidents of the drawing: the numbers on any straight line through the spiral are given by a **quadratic polynomial** in the step index, because a line advances by a constant first difference and therefore by a constant second difference. Along the diagonals of the standard spiral the entries take the form $4n^2 + bn + c$, so asking whether a diagonal is dense in primes is asking whether a quadratic takes prime values unusually often.

The canonical example is Euler's polynomial

$$n^2 + n + 41,$$

which is prime for the first 40 consecutive integer values of $n$ ($n = 0, \dots, 39$), and fails at $n = 40$, where it equals $41^2 = 1681$. The corresponding diagonal in the spiral is what most people notice first: a line of primes that looks too regular to be accidental.

### What it shows, and what it does not

The spiral makes visible an unexpected relationship between four things:

- the distribution of the primes;
- quadratic polynomials and the primes they represent;
- number-theoretic regularities that are invisible in a list;
- and the apparent randomness of the primes themselves.

What it does **not** show is a theorem. That a diagonal looks dense does not prove that it contains infinitely many primes; whether any irreducible quadratic — even $n^2 + 1$ — takes infinitely many prime values is an open problem. The density of primes along a quadratic is predicted by heuristics (Bateman–Horn, and the Hardy–Littlewood circle of ideas), not established by them. The picture is evidence of structure, not a proof of it.

## Reflection

This is the gap the spiral exposes most cleanly. The eye finds the pattern in seconds: a diagonal lights up, and the regularity is obvious before any calculation is made. The analytical formulation of the same observation is a different order of problem — one has to say precisely what "unusually many primes" means, prove that the polynomial's values are not forced to be composite, and control the error terms well enough to rule out coincidence. What is visually easy is analytically hard, and the hardness is not a defect of the drawing; it is the actual state of knowledge about the primes.

The paradox is real but easy to misstate. The primes are not random in any strict sense — they are completely determined, and the prime number theorem is a law. What looks random is the local arrangement, and what looks patterned in the spiral is a density effect along quadratics. The spiral is valuable precisely because it holds both facts in one image: a deterministic sequence that behaves lawlessly at the scale of a single number and lawfully at the scale of the count.

## References

- [Prime number — Wikipedia](https://en.wikipedia.org/wiki/Prime_number)
- [Ulam spiral — Wikipedia](https://en.wikipedia.org/wiki/Ulam_spiral)
- [Formula for primes — Wikipedia](https://en.wikipedia.org/wiki/Formula_for_primes)
- [Prime-counting function — Wikipedia](https://en.wikipedia.org/wiki/Prime-counting_function)
- [Riemann Zeta Function](/view.html?p=notes/epistemica/mathematical/number/riemann-zeta-function.md) — the analytic theory behind the distribution
- [Number](/view.html?p=notes/epistemica/mathematical/number/number.md) — the domain this note belongs to
