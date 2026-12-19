---
tags: [note, paradigm, trainable-computational-system]
---

# World Model

> A **world model** is an internal predictive model of an environment's dynamics that an agent can use to anticipate future states, evaluate actions, and plan without consulting the environment at every step.

## Joint-Embedding Predictive Architectures

> A **Joint-Embedding Predictive Architecture (JEPA)** learns a world model by predicting the latent representation of a target view or future state from a context representation, rather than reconstructing raw observations. See [Joint-Embedding Predictive Architecture (JEPA)](/view.html?p=notes/technica/cybernetic/architecture/joint-embedding-predictive-architecture.md).

> JEPA-style world models face **representation collapse**: the encoder can lose input-dependent differences and collapse toward a shared or low-rank component. SADL traces a specific mechanism: from initialization, encoder representations are dominated by a component shared across inputs; a batch-normalized projector removes that component, so regularization applied after the projector cannot restore it. SADL adds a direct constraint on the encoder only when the representation differences demanded by the projector output exceed what the encoder can supply, introducing no auxiliary networks, parameters, or architectural changes (Sun et al., 2026). In single-task and jointly trained four-task LeWorldModel and INTACT experiments, it lowered the collapse rate over ten random seeds from 50% to 0% and improved effective rank, latent prediction error, control success, and image-classification stability.

## References

- Micheli, Vincent, Eloi Alonso, and François Fleuret. "Efficient World Models with Context-Aware Tokenization." *arXiv preprint arXiv:2406.19320* (2024).
- https://www.worldlabs.ai/
- https://arxiv.org/abs/1803.10122
- https://arxiv.org/abs/1511.09249
- https://arxiv.org/abs/2511.09057v2
- https://rohitbandaru.github.io/blog/JEPA-Deep-Dive/#objective-driven-ai
- [https://rohitbandaru.notion.site/mit-the-human-brain](https://rohitbandaru.notion.site/mit-the-human-brain)
- https://rohitbandaru.github.io/blog/Vision-Language-Models/
- [Joint-Embedding Predictive Architecture (JEPA)](/view.html?p=notes/technica/cybernetic/architecture/joint-embedding-predictive-architecture.md)
- Sun, J., Feng, Y., Liu, M., Xu, H., Ye, L., Han, Z., Bai, H., Zhang, Y., Zhao, H., & Zhang, G. (2026). SADL: On the demand-supply geometry of representation collapse. *arXiv*. https://arxiv.org/abs/2611.21596
