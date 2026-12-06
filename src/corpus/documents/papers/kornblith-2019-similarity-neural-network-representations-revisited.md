---
tags: [document, paper, machine-learning, representation, cka]
---

# Kornblith, S., Norouzi, M., Lee, H., & Hinton, G. (2019). Similarity of Neural Network Representations Revisited. Proceedings of the 36th International Conference on Machine Learning (ICML 2019). https://arxiv.org/abs/1905.00414

```python
@inproceedings{kornblith2019similarity,
  title = {Similarity of Neural Network Representations Revisited},
  author = {Kornblith, Simon and Norouzi, Mohammad and Lee, Honglak and Hinton, Geoffrey},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning},
  series = {Proceedings of Machine Learning Research},
  volume = {97},
  pages = {3744--3753},
  year = {2019},
  publisher = {PMLR},
  eprint = {1905.00414},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG},
  url = {https://arxiv.org/abs/1905.00414},
}
```

## Notes

The paper asks what it means to say that two neural networks have learned *similar representations*. The established answer was canonical correlation analysis (CCA), which compares two representations after finding the linear transformations that maximize their correlation. Kornblith, Norouzi, Lee and Hinton show that CCA belongs to a broader family of multivariate similarity statistics, and that the family has a structural limit: every statistic invariant to invertible linear transformation is blind to differences that live in dimensions beyond the number of data points. In the regime where a layer has more features than the dataset has examples, those statistics cannot distinguish representations that should be distinguishable.

Their replacement is a similarity index computed between representational similarity matrices — the Gram matrices of examples under each representation — rather than between the feature matrices themselves. This index is equivalent to centered kernel alignment (CKA). Because it compares how each representation arranges the *examples* relative to one another, CKA is invariant to orthogonal transformations and isotropic scaling, but not to arbitrary invertible linear maps, and it remains informative when the feature dimension exceeds the sample size.

The empirical claim is that CKA recovers correspondences that CCA misses. It aligns layers within a network and across networks trained from different random initializations, and it shows the characteristic pattern that early layers remain comparatively similar while later layers diverge. That is the sense in which the paper is a foundation for later work on representation convergence: CKA supplies a measurement that can be applied across architectures and training runs, and the Platonic Representation Hypothesis uses the same problem — how to compare representations learned by different systems — as its starting point.

## References

- https://arxiv.org/abs/1905.00414
- [PMLR — Kornblith et al. (2019)](https://proceedings.mlr.press/v97/kornblith19a.html)
- [The Platonic Representation Hypothesis](/view.html?p=documents/papers/huh-2024-platonic-representation-hypothesis-https-arxiv.md) — the representation-convergence programme this similarity measure helps test
