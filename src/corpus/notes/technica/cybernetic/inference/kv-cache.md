---
tags: [note]
decomposition: BEGIN
  ### What is this technical instance?

  > **KV Cache** is the inference-time mechanism that separates a transformer's history of keys and values from the computation that produced them. Each layer stores the keys and values of tokens already seen; a new query at position $t$ attends over the cached keys and values for positions $\le t$ (subject to masking or sparsity), and the new key/value pair is appended for future steps.

  > For long-horizon agents, the prompt and tool observations make the cache a primary cost: prefill must process the long context, storage must remain compact across turns, and retrieval must stay accurate. Different attention architectures trade these demands differently. KV sharing reduces storage by deriving some layers' keys and values from other layers' hidden states instead of storing independent copies; sparse attention reduces the set of past positions a query reads.

  > **HySparse2** (Wei et al., 2026) combines both ideas in a two-level KV-sharing architecture. At the outer level, KV Bridging uses a YOCO-style self-decoder and cross-decoder split and bridges only full-attention layers. The self-decoder uses hybrid sliding-window attention, while the cross-decoder uses hybrid sparse attention; the full-attention layers of the cross-decoder derive their KV caches from the hidden states of the full-attention layers of the self-decoder. At the inner level, KV Reuse replaces block-level sparsity with token-level sparsity and folds a sliding window of recent tokens into the sparse selection rather than keeping a separate sliding-window branch. Because all cross-decoder KV caches can be constructed from self-decoder hidden states, prefill can exit after the self-decoder and skip all cross-decoder layers. On an 80B-A3B mixture-of-experts model, HySparse2 outperforms HySparse and Hybrid SWA on long-context retrieval and multi-turn agentic tasks while substantially reducing prefill computation and KV-cache storage.

  ### What technical element type does this technical instance belong to?

  > Primary type: `Technical Mechanism` — the **KV Cache** mechanism that retains and serves past keys and values during autoregressive attention. It is readable as a `Constitutive Technical Object` when attention falls on the stored key/value tensors, and as a `Technical Interface` when attention falls on the KV-cache boundary between the transformer layers and the decoding loop.

  > `Technical Mechanism` is primary because the cache is defined by what it does in inference: retain past projections and make them available to future attention reads. The stored tensors and the interface are aspects of that mechanism, not separate definitions.

  ### Is the type of this technical element instance ambiguous?

  > Yes: "KV cache" names the runtime mechanism, the allocated memory object that stores keys and values, and the boundary exchanged in cache-sharing or cache-transfer schemes. It is also used narrowly for one layer and broadly for the aggregate cache across an entire model.

  > The ambiguity is resolved by declaring `Technical Mechanism` primary and typing stored keys and values as `Constitutive Technical Object`, the cache boundary as a readable `Technical Interface`, and the cost/precision tension as `Technical Trade-off`.

  ### What is the recursive instance decomposition of this technical instance?

  > The decomposition separates the stored objects, the operations that fill and read the cache, the sharing mechanisms that reduce its footprint, and the evaluations used to judge memory, computation, and retrieval quality.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache | The inference mechanism that retains past attention keys and values for reuse by later queries. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Part)` `Constitutive Technical Object` | Grouping: the stored tensors that constitute the cache. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Part)` `Constitutive Technical Object` `(→ Instance)` Key Cache | Per-layer stored key projections of past tokens, read by later queries for attention scores. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Part)` `Constitutive Technical Object` `(→ Instance)` Value Cache | Per-layer stored value projections of past tokens, mixed into the attention output. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` | Grouping: the operations and sharing mechanisms that fill, read, and compact the cache. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` `(→ Instance)` Prefill Cache Fill | Computes and stores keys and values while processing the input prompt. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` `(→ Instance)` Autoregressive Append | Adds each decoded token's key/value pair to the cache for subsequent steps. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` `(→ Instance)` Cached Attention Read | Lets a query attend over retained keys and values instead of recomputing past projections. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` `(→ Instance)` KV Bridging | Derives cross-decoder KV caches from self-decoder hidden states, bridging only full-attention layers in a YOCO-style split. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Mechanism` `(→ Instance)` KV Reuse | Reuses retained key/value information under token-level sparsity while keeping recent tokens in a forced sliding window. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Trade-off` | Grouping: the tensions that govern cache design. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Trade-off` `(→ Instance)` Context Length Versus Memory Footprint | Longer histories improve context but increase cache size and memory-bandwidth pressure. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Trade-off` `(→ Instance)` Cache Reuse Versus Retrieval Fidelity | Sharing or sparsifying the cache reduces storage and prefill cost but risks losing information needed for long-context retrieval. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Capability` | Grouping: capabilities the cache makes practical. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Capability` `(→ Instance)` Long-Context Retrieval | Attends over long prompts and multi-turn histories without full recomputation. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Has)` `Technical Capability` `(→ Instance)` Efficient Multi-Turn Agent Serving | Keeps short-action, long-observation agent loops tractable through compact cache storage and cheaper prefill. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Evaluated By)` `Technical Evaluation` | Grouping: evaluations of cache behavior. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Evaluated By)` `Technical Evaluation` `(→ Instance)` Memory-Footprint Measurement | Measures the storage consumed by cached keys and values across layers and context length. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Evaluated By)` `Technical Evaluation` `(→ Instance)` Prefill-Compute Measurement | Measures the prefill computation saved by cache sharing or early exit after the self-decoder. |
  | `Technical Element` `(→ Kind)` `Technical Mechanism` `(→ Instance)` KV Cache `(→ Evaluated By)` `Technical Evaluation` `(→ Instance)` Long-Context Retrieval Evaluation | Checks whether compacting or sharing the cache preserves retrieval quality on long-context and multi-turn tasks. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  > **Verdicts.** KV Cache is clearly identified as the retained key/value state of autoregressive attention, and its operations are easy to state precisely. Its determinacy is moderate because the term names both the mechanism and the stored tensors, and because its concrete boundary depends on the transformer variant. It is internally consistent, representationally adequate for dense, sparse, and sharing-based designs, and purpose-adequate for efficient inference and long-context serving. Its main limit is that it describes a storage mechanism, not an attention policy: the trade-off between memory, computation, and retrieval quality must be evaluated jointly with the attention architecture.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | **Conceptual Identification** | High | The mechanism is distinguished from the full attention operation by its retained keys and values and its reuse across time steps. |
  | **Definitional Clarity** | High | The prefill fill, decode append, and cached read are explicit and match the autoregressive inference loop. |
  | **Conceptual Determinacy** | Moderate | The boundary depends on the attention variant; sharing and sparse schemes change what is stored and which layers own the cache. |
  | **Internal Consistency** | High | Storage, append, read, and sharing operations are compatible and preserve the attention contract at the layers they serve. |
  | **Representational Adequacy** | Moderate–High | Covers dense caches plus sharing and sparsity mechanisms, though it does not by itself specify retrieval accuracy or eviction policy. |
  | **Purpose Adequacy** | High | Directly addresses the memory and prefill-compute demands of long-context, multi-turn transformer inference. |
END
---

# KV Cache

> **KV Cache** is the retained set of attention keys and values from previously processed tokens in an autoregressive transformer, stored so that each new query can attend to past positions without recomputing their key and value projections.

> During prefill the model processes the prompt and fills the cache; during decoding each new token appends its keys and values and reads the cached history. Cache size grows with sequence length, batch size, layers, heads, and key/value dimension, making long-context inference memory-bound and sensitive to storage layout and sharing.

## Formulation

(TBD)

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md)
- [Attention](/view.html?p=notes/technica/cybernetic/architecture/transformer/attention.md)
- [Transformer System](/view.html?p=notes/technica/cybernetic/architecture/transformer/transformer.md)
- [Mixture of Experts (MoE)](/view.html?p=notes/technica/cybernetic/inference/moe.md)
- Wei, J., Gao, Y., Zhang, Q., Chen, S., Tang, Z., Cheng, Y., Zhou, S., Jiang, Z., Song, Y., Zhang, H., Zhao, L., Yang, B., Wang, G., Cao, S., & Luo, F. (2026). HySparse2: Hybrid sparse attention with two-level KV sharing. *arXiv*. https://arxiv.org/abs/2609.26368
