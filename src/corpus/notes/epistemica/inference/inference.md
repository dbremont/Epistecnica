---
tags: [note]
order: 0
---

# Inference

> In these notes, we will explore techniques for building models and drawing inferences from data (observations). Rather than adhering to arbitrary distinctions between fields, we adopt a unified approach, integrating concepts and methods across disciplines to create a cohesive framework for understanding and working with data. Our study will be guided by three key questions:
> 
> - What is the **representational capacity** of a learning model $L_m$?
> - What kinds of questions can the **learning model** $L_m$ answer, and how does it answer them?
> - What are the practical limitations or constraints of the learning model $L_m$ in real-world applications?

> An **observational model** is a representation of the underlying process that generates the observed data.
> 

> ⚠️ **DREAD WARNING**: Never ever forget that your models are not the sections reality;  and the goal is to represent a section of reality; and remember if you don’t  have experience with the problem domain; fooling yourself is as easier as it can get.
> 

## Abstract Structure

> Almost all of this model are learned model that cap be capture by the following: Toolbox * {Problem, Representation} →  {Inference, Representation}.
> 

> See more in [A General Guide to Representation & Estimation](https://app.notion.com/p/A-General-Guide-to-Representation-Estimation-22dc0f5171ec8099a450f1d8f419a67f?pvs=21).
> 

## System

> See more in [Ontology](https://app.notion.com/p/Ontology-138eea37a34f43ed87c16d1818629723?pvs=21), …
> 

## Smoothing

> Estimating the underlying signal from noisy observations before modelling: see the [Smoothing Technique Space](/view.html?p=notes/epistemica/inference/smoothing/readme.md) for the complete technique overview and its family notes.

## Modelling

> **Inductive bias** is any knowledge or assumptions that you have prior to seeing the data. Inductive biases are the tools we  used to make easier the task of a modelling certain domain. Think a certain given structure.
> 

## Probability

> See more here [Probability](/view.html?p=notes/miscellanea/discipline/mathematical/probability.md).
> 

> The mathematical framework for modeling uncertainty and quantifying the likelihood of events.
> 

## Causality

> See more in [Causality](/view.html?p=notes/epistemica/causality/causality.md).
> 

## Statistics

> See more in [Statistics](/view.html?p=notes/miscellanea/discipline/mathematical/statistics.md).
> 

> Statistics: The science of collecting, analyzing, interpreting, and presenting data.
> 

## Optimization

> Optimization: The process of finding the best solution or parameters by minimizing or maximizing an objective function under given constraints.
> 

> See more in [Optimization](/view.html?p=notes/epistemica/optimization/optimization.md).
> 

## Information Theory

> See more in [Information](/view.html?p=notes/epistemica/inference/information/information.md) — [Shannon Information Theory](/view.html?p=notes/epistemica/inference/information/shannon-information-theory.md) —- [Algorithmic Information Theory (AIT)](/view.html?p=notes/epistemica/inference/information/algorithmic-information-theory-ait.md) — [Compression](https://app.notion.com/p/Compression-7473c999c91f44fb8692e43a94ea0e32?pvs=21).
> 

## Statistical Mechanics

> See more in [**Statistical Mechanics**](/view.html?p=notes/epistemica/singular/statistical-mechanics.md).
> 

## Computational Learning System

> See more in [Computational Learning](/view.html?p=notes/epistemica/inference/computational/computational-learning.md).

> Machine-learning predictions can also serve as an auxiliary signal for statistical inference over a small labeled sample; see [Prediction-Powered Inference](/view.html?p=notes/epistemica/inference/prediction-powered-inference.md) and Angelopoulos et al. (2023).
> 

## Concept

Conceptual Model: Inference

## References

- https://github.com/chiphuyen/aie-book/blob/main/resources.md
- Hawkins, J., & George, D. (n.d.). Hierarchical Temporal Memory: Concepts, Theory, and Terminology.
- Schmidhuber, J. (2014). Deep Learning in Neural Networks: An Overview. Neural Networks, 61, 85–117.
- [‣](https://app.notion.com/p/cafa8feaa5e446c484d36f9e9d854dce?pvs=21)
- [‣](https://app.notion.com/p/171598edb79080b1a5c7dc8be7f7c464?pvs=21)
- [‣](https://app.notion.com/p/10e598edb790815b87acf963f9a389ee?pvs=21)
- [‣](https://app.notion.com/p/10e598edb7908134b8f9ca46a881f850?pvs=21)
- https://www.john-ros.com/translator/
- https://en.wikipedia.org/wiki/Latent_variable_model
- https://en.wikipedia.org/wiki/Smoothing
- https://en.wikipedia.org/wiki/Curve_fitting
- [Reproducing Kernel Hilbert Space](/view.html?p=notes/epistemica/mathematical/space/reproducing-kernel-hilbert-space.md)
- https://en.wikipedia.org/wiki/Machine_learning
- [Optimization](/view.html?p=notes/epistemica/optimization/optimization.md)
- Kernel
    - http://bactra.org/notebooks/kernel-methods.html
    - [Kernel Method](https://en.wikipedia.org/wiki/Kernel_method)
    - [Kernels and Kernel Methods](https://www.cs.princeton.edu/~bee/courses/scribe/lec_10_09_2013.pdf)
    - Shawe-Taylor, John, and Nello Cristianini. Kernel methods for pattern analysis. Cambridge university press, 2004.
    - https://en.wikipedia.org/wiki/Kernel_(algebra)
    - Micchelli, Charles A., Massimiliano Pontil, and Peter Bartlett. "Learning the Kernel Function via Regularization." Journal of machine learning research 6.7 (2005).
    - https://en.wikipedia.org/wiki/Kernel_smoother
    - http://bactra.org/notebooks/kernel-methods.html
- https://en.wikipedia.org/wiki/Generative_model
- [MLOps](https://app.notion.com/p/MLOps-1afc0f5171ec805982d1c2239cd1b65f?pvs=21)
- https://github.com/labmlai/annotated_deep_learning_paper_implementations
- https://huggingface.co/models
- [History of artificial intelligence](https://en.wikipedia.org/wiki/History_of_artificial_intelligence)
- [Timeline of artificial intelligence](https://en.wikipedia.org/wiki/Timeline_of_artificial_intelligence)
- [https://huggingface.co/spaces/reach-vb/2024-ai-timeline](https://huggingface.co/spaces/reach-vb/2024-ai-timeline)
- https://github.com/chiphuyen/aie-book/blob/main/resources.md
- [The brief history of artificial intelligence: the world has changed fast — what might be next?](https://ourworldindata.org/brief-history-of-ai)
- [A reading list for machine learning systems](https://jeongseob.github.io/readings_mlsys.html)
- [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook)
- [A reading list for machine learning systems](https://jeongseob.github.io/readings_mlsys.html)
- Awesome Machine Learning
[https://github.com/josephmisiti/awesome-machine-learning](https://github.com/josephmisiti/awesome-machine-learning)
- What I learned from looking at 900 most popular open-source AI tools ([huyenchip.com](http://huyenchip.com/))
[https://news.ycombinator.com/item?id=39709912](https://news.ycombinator.com/item?id=39709912)
- A curated list of research in machine learning systems (MLSys). Paper notes are also provided.
[https://github.com/HuaizhengZhang/Awesome-System-for-Machine-Learning](https://github.com/HuaizhengZhang/Awesome-System-for-Machine-Learning)
- [ML Surveys](https://github.com/eugeneyan/ml-surveys)
- [Machine Learning](https://www.wikiwand.com/en/Machine_learning)
- [Artificial intelligence](https://www.wikiwand.com/en/Artificial_intelligence)
- [Machine Learning at Berkeley Reading List](https://ml.berkeley.edu/reading-list/)
- [The Statistician Who Loved Machine Learning](https://mindfulmodeler.substack.com/p/the-statistician-who-loved-machine)
- [labml.ai](http://labml.ai/) Deep Learning Paper Implementations
- [Learning Theory from First Principles [pdf]](https://www.di.ens.fr/%7Efbach/ltfp_book.pdf) ([ens.fr](https://news.ycombinator.com/from?site=ens.fr))
- [Where is Noether's principle in machine learning?](https://cgad.ski/blog/where-is-noethers-principle-in-machine-learning.html) ([cgad.ski](https://news.ycombinator.com/from?site=cgad.ski))
- https://writings.stephenwolfram.com/2024/08/whats-really-going-on-in-machine-learning-some-minimal-models/
- [Cognitive](https://app.notion.com/p/Cognitive-8292b945586b49d3b3e2c3323d8bb53a?pvs=21)
- [Inference](/view.html?p=notes/epistemica/inference/inference.md)
- [Representation](https://app.notion.com/p/Representation-4afbffa763ec46eeb10d8c87c248edf1?pvs=21)
- [**Branching Model**](/view.html?p=notes/epistemica/singular/branching-model.md)
- [‣](https://app.notion.com/p/193598edb790807b9cc1d17c9ba54773?pvs=21)
- https://news.ycombinator.com/item?id=43125430
- [ ]  [‣](https://app.notion.com/p/1be598edb79080a19a53dc2e0d4bc081?pvs=21)
- ‣https://github.com/google-research/tuning_playbook
- [ ]  [‣](https://app.notion.com/p/1be598edb79080a79a0fe0ab25e13e89?pvs=21)
- [ ]  https://arxiv.org/abs/2503.14476
- [ ]  
- [ ]  [https://www.bondcap.com/report/pdf/Trends_Artificial_Intelligence.pdf](https://www.bondcap.com/report/pdf/Trends_Artificial_Intelligence.pdf)
- [ ]  https://gist.github.com/dbremont/914cdbcf861238742ea1d41c7bf0d08e
- [‣](https://app.notion.com/p/1b1c0f5171ec807ba1cac4e5ee8a62f8?pvs=21)
- [‣](https://app.notion.com/p/1b1c0f5171ec8036abb9f4e1c85efffa?pvs=21)
- [Computational Learning System](https://app.notion.com/p/Computational-Learning-System-232c0f5171ec80a2aa9decf36e5d6466?pvs=21)
- [**Statistical Mechanics**](/view.html?p=notes/epistemica/singular/statistical-mechanics.md)
- [A General Guide to Representation & Estimation](https://app.notion.com/p/A-General-Guide-to-Representation-Estimation-22dc0f5171ec8099a450f1d8f419a67f?pvs=21)
- Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). Prediction-powered inference. *arXiv*. https://arxiv.org/abs/2301.09633
-
