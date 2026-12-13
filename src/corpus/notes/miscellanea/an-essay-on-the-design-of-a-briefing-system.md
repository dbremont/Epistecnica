---
tags: [note, miscellanea, essay, briefing, information, design]
qa:
 - Is the brief a genre of compression or a genre of selection — and does the difference change where the system's quality lives?
 - A briefing system edits the reader's world by choosing. What does it mean to design that editorial power deliberately rather than let an algorithm's default do it?
 - If a brief inherits the errors of its sources, what provenance must each brief item carry for the reader to audit it?
---

# An Essay on the Design of a Briefing System

> What information consumes is rather obvious: it consumes the attention of its recipients. Hence a wealth of information creates a poverty of attention and a need to allocate that attention efficiently among the overabundance of information sources that might consume it.
>
> — Herbert A. Simon, *Designing Organizations for an Information-Rich World* (1971)

The problem is not access to information; it is the conversion of abundant information into scarce understanding. A briefing system is the instrument a reader builds to make that conversion deliberately — a small editorial machine that turns a firehose of sources into a few pages worth reading.

This essay designs such a system. It starts from the problem, works through the genre of the brief, states the design goals, lays out an architecture, examines the anatomy of a single brief item, and finishes with the failure modes and the question of evaluation. The design is personal — one reader, one corpus, one daily habit — but the arguments are general.

## The Problem: Abundance, Scarcity, and the Firehose

The modern reader's condition is not a shortage of sources. It is the opposite: a surplus so large that the unfiltered stream is worthless. Feeds, journals, mailing lists, preprint servers, podcasts, the corpus of one's own notes — each produces more per day than a person can usefully read in a week. The default response is passive consumption: scroll until attention runs out, retain almost nothing.

The brief is the classical answer. Institutions have always needed it — the intelligence summary, the morning briefing, the table of contents, the literature review. What has changed is that the filtering and condensation work, once done by secretaries, editors and librarians, is now partially automatable. The design question of this essay: **what should a personal briefing system do, in what order, and what should it refuse to do?**

The scarcity is not information. It is three things at once: **attention** (the minutes available to read), **trust** (the willingness to believe what is read), and **context** (the knowledge of why an item matters). A good brief spends attention sparingly, preserves trust by provenance, and supplies context. A bad brief manufactures a feeling of being informed.

## What a Brief Is

A brief is a compressed, structured account of a set of sources, written for a reader whose time is more valuable than the sources' completeness. It is not a summary. The distinction matters:

| Genre | Question it answers | Compression criterion | What it omits |
| --- | --- | --- | --- |
| Summary | *What does this say?* | Faithfulness to the source | Nothing is judged; everything is represented at smaller scale |
| Abstract | *What did the authors claim?* | The paper's own frame | The surrounding field |
| Digest | *What arrived today?* | Recency and coverage | Judgement of importance |
| **Brief** | **What happened, why does it matter, what follows?** | **Relevance to the reader's purposes** | Everything the reader does not need |

The brief's defining move is the **so what**: every item carries a judgement of consequence. That judgement is editorial. It can be wrong, and a well-designed system makes the judgement visible rather than smuggled — the reader can see *why* an item was selected and can disagree, which is the beginning of the feedback loop.

Two corollaries follow. First, a brief is written against a *purpose*: a briefing for research, for markets, for governance, for the maintenance of one's own knowledge corpus differ in their selection criteria. Second, compression without selection is not a brief — a faithful summary of a thousand pages is still a thousand pages deep in obligation.

## Design Goals

The system is for one reader. The goals:

1. **Fidelity with provenance.** Every brief item traces to its sources. A brief is a *derived measurement*: it inherits the errors of everything it was computed from, and adds its own — the selection error, the condensation error, the framing error. Provenance is what makes those errors auditable.
2. **Low noise.** A brief that is 90% noise teaches the reader to skip it. Precision matters more than recall: missing a minor item costs a little; including junk costs the system's authority.
3. **Cheap to run and maintain.** A personal system that needs an hour of upkeep a day is dead on arrival. The machinery must fit inside the habit it serves.
4. **Fail safe.** When the system breaks, degrades or drifts, its default output is *silence* or an explicit error — never plausible invented content. An absent brief is recoverable; a confident wrong one corrupts.
5. **Editable judgement.** The selection criteria are data, not code: the reader can inspect and change what counts as relevant, and the system records when the criteria changed.
6. **Serendipity budget.** Pure relevance optimization becomes an echo chamber. The system deliberately reserves a small share of items — say one in ten — for the unexpected, the cross-domain, the thing that did not match any filter but was checked by a human or a second source.

## Architecture

The pipeline has six stages. The order is the design.

### 1. Sources

The system starts with a declared source registry — each source with a name, a kind (journal, preprint feed, corpus directory, podcast, mailing list), a trust level, and a purpose it serves. Sources are *data*. Adding a source is a decision recorded in the registry, not an ambient condition; removing one is equally deliberate.

For a reader whose corpus is their own note collection, the registry includes the corpus itself: yesterday's notes, the changelog, the questions left open in the `qa` front matter. The brief then serves a second function — the system that reads the reader's own work back to them.

### 2. Ingestion

Each source is pulled on its own schedule and normalized into a common intermediate form: identifier, timestamp, title, body, metadata. Nothing is judged yet. The only design constraints here are idempotence (pulling twice must not duplicate) and completeness of the record — ingestion keeps what selection later throws away, so that yesterday's discards are still inspectable.

### 3. Selection

Selection is two-stage by design.

- **Mechanical filters** — cheap, deterministic, inspectable: deduplication, blocked topics, recency windows, source trust floors. These run first because they are safe: they never invent, they only remove.
- **Relevance ranking** — a judgement stage, increasingly AI-assisted: score each candidate against the reader's declared purposes. The purposes are written down ("follow the literature on X", "watch for developments that affect Y", "surface anything that touches this week's writing question"), and each score should be traceable to which purpose it served.

The output of this stage is not the brief — it is a *shortlist*, ordered and annotated with selection reasons. Keeping the shortlist as an artifact is what makes the selection auditable and tunable.

Simon gave the whole pipeline its acceptance test in 1971: an information subsystem lightens the load only if it **listens and thinks more than it speaks** — if it absorbs more information than it produces. A brief that replaces ten sources passes; a brief that merely adds itself to the pile fails, however well written.

### 4. Condensation

Each shortlisted item is compressed into a brief item (see the next section). This is where AI assistance is most valuable and most dangerous: condensation models are fluent, which is exactly why their errors are hard to see. The rules: condensation never adds a claim that is not in the source; numbers, names and quotations are copied, not regenerated; and every item keeps at least one verbatim anchor — a quotation or a figure — so the reader can spot-check against the source in one click.

### 5. Packaging

The brief takes the form the habit can sustain. The core product is small by design: **the daily brief — a fixed number of items, a fixed structure, a fixed length.** A weekly digest aggregates the week's items with the shortlist annotations attached. Fixedness is a feature: the reader should be able to read it in the same five minutes every day, because a variable-length brief lets the machinery leak its workload into the reader's morning.

### 6. Delivery and Feedback

Delivery is trivial (a page, a file, a feed) and the feedback loop is not. The system observes what the reader does with each item — read, saved, followed to source, skipped, corrected — and treats those signals as evidence about the selection criteria. At intervals the criteria are revised: a purpose retires, a source's trust level moves, a filter tightens. The loop is what makes the system a *practice* rather than a pipeline: the reader is its editor, not its audience.

## The Anatomy of a Brief Item

Each item in the brief carries five fields. The economy is deliberate: five fields is a complete sentence, and it is also a complete audit record.

| Field | Content | Serves |
| --- | --- | --- |
| **Claim** | One sentence: what the source says happened or asserts | Attention |
| **So what** | One sentence: the consequence, for one of the declared purposes | Context |
| **Confidence** | High / moderate / low — how well the source supports the claim | Trust |
| **Provenance** | Source name and locator (link, page, timestamp) | Audit |
| **Action** | Optional: read the source, save it, answer a question, ignore | Habit |

The claim and the so-what are the brief; the rest is the system's honesty. An item without provenance is hearsay; an item without a so-what is a digest entry; an item whose confidence is always high has a broken confidence model.

## Failure Modes

Every stage has a characteristic way of rotting.

- **Source drift.** A source degrades — quality slips, scope creeps, ownership changes — while its trust level in the registry stays frozen. The countermeasure is periodic source review: the registry is read, not just written.
- **Filter hardening.** Mechanical filters tuned to last quarter's noise keep removing this quarter's signal. Filters expire unless renewed.
- **Condensation hallucination.** The AI-assisted stage invents a plausible detail. The verbatim-anchor rule bounds the damage and makes it visible, but the reader must actually click: an audit mechanism nobody uses is decoration.
- **Echo collapse.** Selection optimized on the reader's own engagement feeds back into itself and narrows the world. The serendipity budget is the designed counterweight, and its items should be judged by a different question — not "is this relevant?" but "is this interesting?"
- **Editorial capture.** The judgement of what matters drifts toward what is easy to judge. The declared purposes exist to be argued with; a purpose that no longer describes what the reader cares about should be retired in daylight.
- **The secretarial fallacy.** Believing that because the machinery runs unattended, the briefing is being *done*. The system compresses work; it does not abolish the editorial responsibility for what the reader comes to believe.

## Evaluation

How does the reader know the system works? Not by throughput. The signals:

- **Completion rate** — the fraction of daily briefs actually read to the end. This is the system's pulse; it decays first when noise rises.
- **Follow-through** — the fraction of items followed to their source or acted upon. Briefing that produces no follow-through is entertainment.
- **Correction rate** — how often the reader finds an item wrong, misselected or mis-framed. Not zero is the goal: corrections are the loop working. A system that is never corrected is either perfect (implausible) or unread (common).
- **Retention** — weeks later, can the reader recall what last month's brief said about a topic that since became important? This is the only signal that measures understanding rather than activity.

The evaluation is itself brief-sized: one line a day, reviewed monthly with the source registry.

## Closing

A briefing system is a small act of self-governance. The machinery is ordinary — registry, filters, ranking, condensation, packaging, feedback — and that is the point: the design's substance is not the pipeline but the discipline it encodes. Sources declared rather than absorbed; judgement recorded rather than implied; provenance carried rather than dropped; failures that fail silent; a budget for the unexpected; an evaluation the reader can trust because it is theirs.

The brief is where attention meets judgement. A person who designs the meeting deliberately reads differently from one who scrolls — and after a few months, writes differently too.

## References

- Herbert A. Simon, "Designing Organizations for an Information-Rich World", in Martin Greenberger (ed.), *Computers, Communications, and the Public Interest*, Johns Hopkins Press, 1971, pp. 37–52 — the poverty of attention and the condenser test.
- Stephen Few, *Signal: Understanding What Matters in a World of Noise*, Analytics Press, 2015 — the signal/noise discipline the selection stage applies.
- Lance Miller, *Brief: Make a Bigger Impact by Saying Less*, Jossey-Bass, 2014 — the discipline of the short form.
- The corpus's own rule on derived measurements and provenance: [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the brief inherits its sources' errors and adds its own.
- [Knowledge System](/view.html?p=notes/social/dynamic/knowledge/knowledge-system.md) — the knowledge production context the brief feeds.
