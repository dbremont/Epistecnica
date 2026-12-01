---
tags: [course, compilers, ml, systems, gpu]
---

# 10-411 Compilers for Machine Learning

> A hands-on, one-semester course in which each student builds a machine-learning compiler from scratch: from elementwise UOps and graph rewrites, through loads, loops and movement operators, to kernel fusion, automatic differentiation, GPU code generation, multi-device sharding, formal verification, and LLM-driven kernel optimization.

**Carnegie Mellon University** — Spring 2027, George Hotz. Lectures Monday, Wednesday and Friday, 10:00–10:50, TEP 1403. Prerequisites: [15-213](https://www.cs.cmu.edu/~213/) and [10-301](https://www.cs.cmu.edu/~10301/). Work individually or in pairs; choose your implementation language; there is no starter code.

## Overview

The course covers the design and implementation of a modern machine-learning compiler, and the interaction between intermediate-representation design, hardware capabilities, and the structure of machine-learning programs. The topics run from term rewriting, code generation, movement operators and kernel fusion through memory hierarchies, GPU architecture, automatic differentiation and flash attention.

The format is a semester-long compiler project, in-person quizzes, and a final project. The weekly cadence is deliberate: ten tests are due on Mondays, the compiler is due the following Wednesday, and each week builds aggressively on the last. GPU work begins in week 8; the final project occupies weeks 12–14. The course is explicitly an exercise in keeping a growing codebase clean — complexity admitted early compounds.

The course site is a **draft syllabus** for Spring 2027. Items marked TBD there — autograder mechanics, GPU access, the detailed style rubric, and the performance tie-breaking — may change before the course begins.

## Learning objectives

- Design an intermediate representation and implement graph rewrites and symbolic simplification.
- Generate and execute correct C and GPU code from tensor programs.
- Implement movement operations, reductions, kernel fusion and automatic differentiation.
- Optimize kernels for memory hierarchies, parallelism and accelerator hardware.
- Test and maintain a growing compiler codebase, and use it to train real models.

## Schedule

All deadlines are 10:00 AM Pittsburgh time. Tests are due Monday in weeks 1–10; the compiler is due the following Wednesday in weeks 1–11.

| Week | Topic | Tests due | Compiler due |
| --- | --- | --- | --- |
| 1 | **UOps and rewrites** — hash-consed graphs, elementwise operations, lambda calculus, bounds checking | Jan 25 | Jan 27 |
| 2 | **Loads, stores and memory** — external buffers, loads, stores, memory ordering | Feb 1 | Feb 3 |
| 3 | **Loops, rendering and runtime** — ranges, floats, rendering and executing C programs, matrix multiplication and convolutions | Feb 8 | Feb 10 |
| 4 | **Rangeify, reduce, materialization** — lower shapes to loops, add reductions and staging, decide what to materialize | Feb 15 | Feb 17 |
| 5 | **Movement ops** — reshape, permute, pad; rank greater than one | Feb 22 | Feb 24 |
| 6 | **Autodiff and speed** — differentiate f32, lexical scopes, file-backed buffers, MNIST, LLM and ResNet inference | Mar 1 | Mar 3 |
| 7 | **Memory hierarchies, kernels, threading** — CPU hierarchies, kernels, `LOCAL`, multithreading | Mar 15 | Mar 17 |
| 8 | **GPUs** — `GLOBAL`, tensor cores, flash attention, competitive CUDA/HIP code | Mar 22 | Mar 24 |
| 9 | **Multiple GPUs and sharding** — use `DEVICE` to partition tensors and computation | Mar 29 | Mar 31 |
| 10 | **Formal verification** — proving that a compiler transformation preserves a program's meaning | Apr 5 | Apr 7 |
| 11 | **LLM-based optimization** — an LLM proposes kernel optimizations, correctness is verified, and results are benchmarked against the state of the art | — | Apr 14 |
| 12–14 | **Final project** — extend the compiler: implement a paper, port it to unusual hardware, or pursue another project | — | Apr 30 |

The first class is January 20; the last is April 30. There is no class during spring break (March 8–12) or on April 16 (Carnival). There is no midterm or final exam.

Final-project milestones: a short proposal due April 12, and code, reproducible results and a short report due April 30. Projects start on April 14.

## Grading

| Component | Weight | Detail |
| --- | --- | --- |
| **Compiler** | 55% | 5% ten tests (weeks 1–10); 25% correctness; 15% style; 10% performance in weeks 8–11; up to +3% bonus if another student's or the reference compiler fails a correct test |
| **Quizzes** | 25% | In person at the start of class; at least 20 across the semester; the lowest two scores are dropped |
| **Final project** | 20% | Proposal April 12; code, results and report April 30 |

Letter grades: A at 90% or above; B from 80% to below 90%; C from 70% to below 80%; F below 70%. Performance in weeks 8–11 is graded on a linear curve over a fixed benchmark suite on identical GPUs.

## Policies

- **Attendance and quizzes.** Lectures are not posted; quizzes are individual and closed-book, with no devices except approved accommodations. The lowest two quiz scores, including missed quizzes, are dropped.
- **Partners.** Work alone or with the same partner for the semester; a change needs instructor approval. Both partners must understand all submitted code.
- **Academic integrity.** CMU's policy applies. Discuss concepts outside the team, not implementation code; keep repositories private; cite sources; study existing compilers but do not copy their implementations.
- **Libraries.** General-purpose libraries, graph and DAG utilities, Clang, LLVM and CUDA APIs (or thin wrappers such as `cuda-python`) are allowed. Prewritten numerical kernels such as BLAS or cuBLAS are not, and neither are ML or tensor/kernel compiler frameworks such as MLIR, PyTorch, tinygrad, Triton, TileLang or cuTile.
- **AI tools.** AI may explain concepts, debug code you wrote, and write tests or tooling. It may not write or rewrite the compiler implementation. Disclose its use and understand everything submitted; no AI during quizzes.
- **Late work.** Three 24-hour late days, for weekly compiler submissions only, at most one per submission; both partners must have and spend a late day. No late tests.
- **Regrading.** Submit a written request within seven business days of the grade being released.
- **Devices and recording.** Devices are allowed unless disruptive, except during quizzes; recording requires instructor permission or an approved accommodation.

## References

- [10-411: Compilers for Machine Learning](https://10-411.com/) — the course site and draft syllabus.
- [Technical syllabus](https://gist.github.com/geohot/4768597d9dc536446ee2d5de1f29e89d) — operation definitions for the compiler IR.
- [Week 1 assignment (draft PDF)](https://10-411.com/assignments/week1.pdf)
- [CMU Spring 2027 academic calendar](https://www.cmu.edu/hub/calendar/docs/2627-academic-calendar.pdf)
- Prerequisites: [15-213 Introduction to Computer Systems](https://www.cs.cmu.edu/~213/) · [10-301 Introduction to Machine Learning](https://www.cs.cmu.edu/~10301/)
- Related in the corpus: [15.773 Hands-On Deep Learning](/view.html?p=courses/15-773-hands-on-deep-learning/readme.md) · [6.828 Operating System Engineering](/view.html?p=courses/6-828-operating-system-engineering/readme.md) · [6.867 Machine Learning](/view.html?p=courses/6-867-machine-learning/readme.md) · [18.409 Algorithmic Aspects of Machine Learning](/view.html?p=courses/18-409-algorithmic-aspects-of-machine-learning/readme.md)
- [Atlas of courses](/corpus/courses/atlas.html)
