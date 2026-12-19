---
tags: [note, evaluation, benchmark]
---

# Benchmark

> A **benchmark** is a shared evaluation protocol — a task set or input distribution, a scoring rule and verifier, and one or more reference baselines — used to compare systems on the same problem. A dataset is only one component: the benchmark is the whole measurement arrangement, including what counts as a valid output and what counts as a pass.

> **Benchmark catalog.** [Benchmarks](/corpus/notes/technica/cybernetic/evaluation/benchmarks.html) renders the corpus inventory by category, status, task and metric.

## Components

| Component | What it fixes | Failure when omitted |
| --- | --- | --- |
| **Task set / instances** | The inputs, problems or environments on which systems are compared. | A score cannot be interpreted as capability on any defined domain. |
| **Input–output contract** | What the system receives and what form its answer, program or action must take. | Results depend on undocumented harness conventions rather than the method. |
| **Verifier / ground truth** | Labels, reference solutions, tests, human judgements or an automatic judge that decides correctness. | Scores measure agreement with an unstated or inconsistent oracle. |
| **Metric and aggregation** | The quantity reported — accuracy, F1, WER, mAP, pass rate, partial score — and how per-task results combine. | A single headline number hides which tasks, slices or metrics changed. |
| **Reference baseline** | A published baseline or expert solution that anchors what the score means. | Raw numbers lack a meaningful comparison point. |
| **Splits and held-out set** | The public development examples versus the hidden or private final evaluation. | Developers can tune directly to the test set. |
| **Harness and runtime** | The evaluation code, environment, budget, tools and execution limits. | Reproductibility and comparison across systems break down. |
| **Reporting rules** | What is released (predictions, code, logs, variance, abstentions) and how leaderboard entries are checked. | Selective reporting and unreproducible claims dominate the ranking. |

## Families

- **Dataset benchmarks** fix labelled examples and score predictions with a standard metric — classification, retrieval, question answering, speech recognition. MNIST, ImageNet, GLUE, SQuAD and LibriSpeech are canonical cases.
- **Performance and systems benchmarks** fix a workload and measure latency, throughput, resource use or scalability. They are the subject of [Benchmarking](/view.html?p=notes/technica/computation/system/evaluation/benchmarking.md), which treats benchmark design as an experiment-design problem.
- **Executable and agentic benchmarks** put a system in an environment where it must produce code, patches or actions that are executed and checked by a harness. The benchmark therefore includes the sandbox, available tools, horizon and failure handling, not only the task list.
- **Open-ended research benchmarks** use problems whose optimal solution is unknown but whose outputs can still be scored against objective criteria, expert references or hidden workloads. FrontierCS and FrontierCS 2 are examples.

## Validity threats

- **Contamination and leakage** — training data or public solutions overlap the evaluation set, so the score reflects memorisation rather than capability.
- **Construct validity** — the metric is a proxy for a narrower skill than the claim it is used to support (for example, accuracy on 28×28 digits as evidence of general vision).
- **Verifier validity** — tests, labels or judges are incomplete, noisy or gameable; passing them is not the same as solving the intended problem.
- **Saturation and overfitting** — performance approaches the ceiling or methods are tuned to leaderboard quirks, leaving little signal for genuine improvement.
- **Reward hacking** — a system exploits the metric, the evaluator or the harness instead of doing the task.
- **Harness effects** — timeouts, tool availability, infrastructure faults and refusals can look like capability differences unless they are reported separately.
- **Aggregation and selective reporting** — an average or best run conceals weaker metrics, variance, missing runs or task subsets.
- **Distribution shift** — strong results on curated benchmark tasks need not transfer to open-world or long-horizon use.

## Benchmark, evaluation and benchmarking

**Evaluation** is the broader activity of judging a system against criteria; **validation** asks whether a procedure or claim is warranted; a **benchmark** is a reusable evaluation instrument. A benchmark result is evidence about performance on that benchmark, not by itself proof of general capability. The systems-performance sense of **benchmarking** is kept separate in the [Benchmarking](/view.html?p=notes/technica/computation/system/evaluation/benchmarking.md) note.

## Worked example: FrontierCS

**FrontierCS** (2025) is a benchmark of 156 open-ended computer-science problems across algorithmic and research tracks, curated by experts. Solutions are executable programs rather than direct answers; each problem carries an expert reference solution and an automatic evaluator, with objective partial scoring where no known optimal solution exists.

**FrontierCS 2** (2026) moves from one-shot problem statements to a research environment. Its 48 tasks span 13 domains; each task is built by removing a published paper's key contribution from the code its authors released, and the deleted code becomes the human reference. An agent inherits a working repository and may submit a patch; a judge returns a development-suite score while the evaluator, held-out final suite and reference stay private. A task passes only when the final implementation beats the reference on all metrics of the hidden workloads. The benchmark therefore reports pass rate, a capability measure, test-time scaling, and failures, refusals and harness faults separately. In the initial evaluation of 12 agents, the best passed 58% of runs and no agent passed 16 of the 48 tasks; a higher combined score did not imply a pass. The authors also reserve a private set of more than 100 tasks.

Both benchmarks deliberately expose the limits of a single headline score: partial scoring rewards progress, while strict hidden-workload pass criteria resist solutions that improve an average while regressing a metric. Their caveats are equally part of the protocol — tasks are curated, the evaluator and hidden suite are design choices, and harness conditions affect what agents can achieve.

## References

- Mang, Q., Chai, W., He, R., Li, D., Zheng, Z., … & Cheung, A. (2026). *FrontierCS 2: A benchmark for computer science R&D*. arXiv:2610.29932. https://arxiv.org/abs/2610.29932
- Mang, Q., Chai, W., Li, Z., Mao, H., Zhou, S., … & Cheung, A. (2025). *FrontierCS: Evolving challenges for evolving intelligence*. arXiv:2512.15699. https://arxiv.org/abs/2512.15699
