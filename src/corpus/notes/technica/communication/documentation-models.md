---
tags: [note, technica, communication, documentation]
---

# Documentation Models

> **Documentation** is the organization's external memory. A documentation model fixes which genres exist, who owns them, how they are reviewed and how they are found again — the difference between a knowledge base and a folder of forgotten files.

## Genres

| Genre | Question it answers | Typical owner |
| --- | --- | --- |
| **Policy** | What is allowed, required or forbidden? | Management, compliance |
| **Procedure / SOP** | How is a recurring task done, step by step? | The operating team |
| **Specification** | What must the system or product do? | Engineering, product |
| **Decision record (ADR)** | What was decided, why, and what was rejected? | The deciding group |
| **RFC / proposal** | What is being proposed and what are the objections? | The proposing group |
| **Runbook** | What do we do when this fails? | Operations |
| **Meeting minutes** | What was discussed, decided and assigned? | The meeting owner |
| **Knowledge-base article** | How does this work, for someone who needs it now? | The owning team |
| **Glossary** | What does this term mean here? | The domain owner |

## Models

| Model | Idea | When it fits |
| --- | --- | --- |
| **Single-source** | One authoritative text, with variants generated from it. | Policies, manuals, API references. |
| **Docs-as-code** | Documentation lives with the code, is reviewed in the same pull request and is built like the software. | Engineering documentation that must not drift. |
| **Diátaxis** | Four document kinds by purpose: tutorials (learning), how-to guides (tasks), reference (information), explanation (understanding). | Product and technical documentation. |
| **Knowledge base / wiki** | Many small articles, linked and searched, edited incrementally. | Operational knowledge and support. |
| **Records management** | Retention schedules, access control and disposition for records with legal or audit value. | Compliance, contracts, regulated records. |

## Lifecycle

> Every document has a life: it is captured, classified, reviewed, published, retrieved and eventually retired. A document that is never reviewed or never retired becomes a liability.

| Stage | The question to answer |
| --- | --- |
| **Capture** | Who writes it down, and at which moment — decision, incident, handover? |
| **Classify** | Which genre, owner and retention rule does it follow? |
| **Review** | Who checks it, and when is it re-reviewed? |
| **Publish** | Where is the authoritative copy, and how is it linked? |
| **Retrieve** | Can someone find it by search, index, name or link? |
| **Retire** | How is stale material marked or removed? |

## Related

- [Communication](/view.html?p=notes/technica/communication/readme.md) — the shelf master and the scope questions.
- [Communication Models](/view.html?p=notes/technica/communication/communication-models.md) — documentation as a lean channel.
- [Meetings Models](/view.html?p=notes/technica/communication/meetings-models.md) — minutes and decision records.
- [Feedback Life Cycle Models](/view.html?p=notes/technica/communication/feedback-life-cycle-models.md) — review and correction.

## References

- [Diátaxis](https://diataxis.fr/)
- [Architecture decision records](https://adr.github.io/)
- [Write the Docs — docs as code](https://www.writethedocs.org/guide/docs-as-code/)
- [Documentation](https://en.wikipedia.org/wiki/Documentation)
- [Records management](https://en.wikipedia.org/wiki/Records_management)
