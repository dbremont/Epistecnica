---
tags: [note, technica, change-management, change-control]
decomposition: BEGIN
  ### What is this technical instance?

  > A change request is a declarative record — an identifier, a requester, a deadline where one applies, a required-or-optional flag, a change type drawn from the domain's change taxonomy and a narrative abstract — that names a desired adjustment of a system and the reason for it. Around the record sits the practice that receives it, classifies it, traces what it touches, routes it to the authority that may approve it, records the decision, binds the decision to the work that executes it, checks the result and closes the record.

  > It is declarative in the precise sense: the record fixes the target state and the acceptance condition and leaves the means to the implementer. That is what separates it from a work order, which dispatches means; from an incident, which is an unplanned event that may raise a request; from a bug report, which becomes a request only when someone decides to act on it; and from a change order, which is the authorised follow-up that dispatches the change the request asked for.

  ### What technical element type does this technical instance belong to?

  **Change Request belongs to the `Technical Practice` technical element type — a repeatable, organized pattern of technical work integrating tasks, techniques, standards, an interface and evaluations.**

  It is a practice because it is a standing way of working that recurs across domains — engineering change in manufacturing, request for change in IT service management, pull request in software — and because what it organizes is work, not an artifact: the record is one element inside it, not the whole of it.

  It is readable as a `Technical Element Set` because with the practice come the register, the change taxonomy, the approval authority, the standards that fix the routes and the metrics that judge it. Those readings are branches below, not co-roots: the note's subject is the process.

  ```text
  Technical Element
  └── Technical Practice            the controlled-change process
      ├── Technical Task            the steps of the request loop, in order
      ├── General Technique         classification, impact analysis, risk, prioritisation
      ├── Technical Requirement     what the record must carry
      ├── Technical Standard        the routes the practice inherits
      ├── Technical Interface       the register where the record lives
      ├── Technical Evaluation      review, verification, post-implementation review
      ├── Technical Feedback        the metrics the practice learns from
      ├── Technical Constraint      when and by whom a change may land
      ├── Technical Lifecycle       the trajectory from declaration to closure
      └── Technical Evolution       the change of the request form itself
  ```

  Boundary against neighbours: **change management** is the wider discipline whose operative core this practice is; **configuration management** fixes the identified baseline against which a change is stated; **incident management** restores service and may raise requests but is not one; **project management** authorises scope and budget and uses requests as one instrument among several; **requirements engineering** states what a solution must satisfy, whereas a change request states what an existing element must become.

  ### Is the type of this `technical element instance` ambiguous?

  Yes, at three levels, and the note elects one root and records the others rather than multiplying roots.

  - **As a document** — the record is a `Technical Requirement`, a formalized desired state. Electing it would type the paper and lose the process that makes the paper binding.
  - **As feedback** — a problem report is `Technical Feedback`: information about system state and intervention effects that enables adjustment. It is a *source* of requests, not a request.
  - **As an interface** — the ticket, the register, the tracker is the `Technical Interface` through which the practice files, routes and closes records.

  The guide's default for a genuinely multi-typed instance is multi-root decomposition. Here the ambiguity is between a process and its own parts: the document, the report and the register occur *inside* the practice, are typed as branches below, and do not compete for the root. The root elected is `Technical Practice` — the process the note is about.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one controlled-change practice, decomposed to the steps of the request loop, the techniques those steps use, the fields the record must carry, the standards the routes inherit, the interface that carries the record, the evaluations that gate it and the feedback that judges it. Named trackers, named organisations and measured values appear only as exemplar leaves; the wider change-management discipline stays out.
  >
  > Stopping rule: a row is terminal when it names a step, a technique, a record field, a standard, a named tool, a metric or a check the practice runs.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
  >
  > Links: every path starts at `Technical Element` and every link names its relationship type — `Kind` down the type chain, `Instance` onto an instance, `Has` for the branches the practice carries, `Part` for a step of the loop, `Evaluated By` and `Governed By` where the relation is evaluation or governance. No bare arrow remains.
  >
  > Verbs: the request *declares*; the classification *routes*; the impact analysis *traces*; the authority *authorises*; the register *records*; the verification *accepts*.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request | The controlled-change practice: the standing way a proposed modification is declared, assessed, decided, executed, verified and closed. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Purpose` | Grouping: what the practice is constituted to serve. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Purpose` `(→ Instance)` Control Change | Keep every modification authorised, recorded and reversible. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Purpose` `(→ Instance)` Restore Conformance | Return a deviating element to its specification. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Purpose` `(→ Instance)` Extend Capability | Add behaviour or performance the element does not have. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Purpose` `(→ Instance)` Adapt to Context | Move the element onto a new platform, standard or environment without losing its function. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Problem` | Grouping: what the practice exists to prevent. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Problem` `(→ Instance)` Uncontrolled Change | A modification lands without authorisation or record. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Problem` `(→ Instance)` Unassessed Impact | A change is approved without tracing what it touches. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Problem` `(→ Instance)` Change Backlog | Requests accumulate faster than the capacity that can decide or implement them. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Problem` `(→ Instance)` Scope Creep | The implemented change exceeds the authorised one. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` | Grouping: the steps of the request loop, in order. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Request Intake | Receive the declared change and give it an identity. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Change Triage | Assign the change type and the route that type licenses. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Impact Assessment | Trace the elements, interfaces, tests and obligations the change touches. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Change Authorisation | Approve, defer or reject at the authority the classification names. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Change Execution | Perform the authorised modification under the recorded conditions. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Post-Change Verification | Establish that the delivered change matches the authorised one and breaks nothing it was not meant to touch. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Task` `(→ Instance)` Change Closure | Record the outcome, release the register entry and report the result. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` | Grouping: the techniques the steps use. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Change Classification | Sort changes by the route their risk and reversibility license. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Change Classification `(→ Has)` `Operative Technique` `(→ Instance)` Standard Change Route | The pre-authorised route: routine, low-risk, well-understood changes executed without a per-request decision. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Change Classification `(→ Has)` `Operative Technique` `(→ Instance)` Normal Change Route | The assessed route: impact traced and the decision taken before execution. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Change Classification `(→ Has)` `Operative Technique` `(→ Instance)` Emergency Change Route | The expedited route taken under incident pressure, with the decision recorded after the fact and reviewed once service is restored. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Impact Analysis | Trace dependencies, interfaces and obligations before the decision. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Risk Assessment | Estimate the likelihood and consequence of an adverse outcome of the change. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Prioritisation | Order the queue by value, risk and urgency against the capacity that can execute it. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `General Technique` `(→ Instance)` Back-out Planning | Fix the means by which an executed change is reversed if it fails. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` | Grouping: what the record itself must carry. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Request Identifier | The unique key of the request within the register. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Requester Identifier | Who raised the request and to whom the outcome is reported. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Change Abstract | The narrative statement of what must be accomplished, not how. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Change Type | The class chosen from the domain's change taxonomy. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Required-or-Optional Flag | Whether the change must be made or is discretionary. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Deadline | The date by which the change must land, where one applies. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Requirement` `(→ Instance)` Affected Element | The element the change targets, named so the impact trace has a starting point. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Standard` | Grouping: the routes and obligations the practice inherits rather than invents. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Standard` `(→ Instance)` ITIL Change Enablement | The IT service-management route set: change types, change authority, change schedule and the standard/normal/emergency split. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Standard` `(→ Instance)` ISO 10007 Configuration Management | The industrial standard for change control, configuration status accounting and configuration audit. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Standard` `(→ Instance)` PRINCE2 Change Theme | Project-level issue and change control held against an approved baseline. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Interface` | Grouping: where the record lives and how it moves. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Interface` `(→ Instance)` Change Register | The interface through which requests are filed, routed, tracked and closed; the ticket is its unit and a tracker is its exemplar implementation. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Evaluation` | Grouping: the checks the practice runs on a change. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Evaluation` `(→ Instance)` Change Review | The decision review at which the record is assessed against its impact and its route. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Evaluation` `(→ Instance)` Post-Implementation Review | The check that the change achieved its purpose without unacceptable side effects. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Feedback` | Grouping: what the practice learns from its own throughput and failures. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Feedback` `(→ Instance)` Change Failure Rate | The share of changes that degrade service or require remediation. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Feedback` `(→ Instance)` Lead Time for Changes | The elapsed time from declaration to the change running in its target environment. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Constraint` | Grouping: bounds on when, by whom and how a change may land. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Constraint` `(→ Instance)` Change Freeze Window | Periods in which no non-emergency change is authorised. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Constraint` `(→ Instance)` Segregation of Duties | The requester may be neither the sole approver nor the sole implementer of the same change. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Lifecycle` | Grouping: the temporal shape of the practice. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Lifecycle` `(→ Instance)` Change Lifecycle | The trajectory of a request from declaration to closure, and of the element through its successive authorised changes. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Evolution` | Grouping: how the request form itself has changed. |
  | `Technical Element` `(→ Kind)` `Technical Practice` `(→ Instance)` Change Request `(→ Has)` `Technical Evolution` `(→ Instance)` From Engineering Change Order to Pull Request | The evolution of the request from the paper engineering change request and order in manufacturing to the review-bound pull request in software. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  > **Concept under evaluation:** *Change Request*, under the precising definition declared above — the declarative record of a desired adjustment together with the standing practice that receives, classifies, assesses, authorises, executes, verifies and closes it. Criteria and ratings follow the *Philosophia Conceptuum et Opis*.

  > **Verdict.** The term names a role, not a kind, until it is pinned to the practice. "Change request" is used in ordinary speech for the document, the ticket that carries it, the report that motivates it and the meeting that decides it, and none of those uses is wrong — they are different parts of one loop. Fixing the concept to the process is what makes the term checkable: the parts are then typed as branches rather than as rival definitions.

  > **Verdict.** The definition is strong where the record is concerned and moderate where the process is. The record's fields are enumerable and auditable — identifier, requester, required-or-optional, change type, abstract — and the gate is a single checkable rule: no modification without an authorisation carried by a record. What remains fuzzy is the authority: who may approve what is institutional and domain-specific, so the practice is exact about the loop and silent about its constitution.

  > **Verdict.** The concept is purpose-adequate for design and audit of a change process and weak as an explanation of failure. It tells you where the gates are and what each one should see; it does not tell you why a particular change broke the system. That explanatory deficit is not a defect of the concept — failure analysis belongs to the technical element changed, not to the procedure that authorised the change.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | Moderate | The process reading is distinguished from the document, the feedback and the interface readings, but ordinary usage still merges them and the note must say which one it means at each use. |
  | Definitional Clarity | Strong for the record, moderate for the practice | The record's fields and the declarative/means distinction are explicit; the practice is defined by its loop, while "authority" and "route" stay domain-relative. |
  | Conceptual Determinacy | Moderate | The gate decides most borderline cases — a pull request is a request, a hotfix under incident pressure is an emergency request, a work order is not a request — but only once "authorised modification" is fixed for the domain. |
  | Definitional Completeness | Moderate | Membership, the record's constitutive fields, the loop and the exclusion of the change order are stated; the exclusions at the authority end are left to the institution. |
  | Internal Consistency | Strong | One rule holds the concept together — nothing changes without an authorised record — and the document, the register and the report are typed as parts of it rather than as synonyms. |
  | Structural Coherence | Strong | The decomposition separates purposes, problems, steps, techniques, record fields, standards, interface, evaluations, feedback, constraints, lifecycle and evolution without conflating them. |
  | Extensional Fidelity | Moderate | Manufacturing engineering change, IT service change and software pull requests all fall inside cleanly; "change request" used for a support ticket or a feature idea leaks, and the note names that leakage. |
  | Intensional Adequacy | Strong | Declarativeness, the authorisation gate and the closure record are the properties that make the concept do its work; nothing essential is missing from them. |
  | Ontological Adequacy | Strong as a practice, weak applied to the paper | The concept denotes a process; calling a form "a change request" names the artifact by the role it plays inside that process. |
  | Discriminative Power | Strong | Separates the request from the incident, the bug report, the change order, the work order and the requirement — the distinctions the field keeps losing. |
  | Boundary Differentiation | Moderate | Clear against the change order and the incident; blurred against configuration management, whose baseline the request presupposes, and against project change control, which uses the same word for a different gate. |
  | Operationalizability | Strong | The route, the fields and the gate are all checkable per request; the review is a decision, not a judgement of quality. |
  | Purpose Adequacy | Split | Adequate as a design and audit instrument for a change process; inadequate as an explanation of why a change failed, which the concept deliberately does not carry. |
END
---

# Change Request

> A **change request** is the declarative record through which a proposed modification of a technical element enters a controlled process: it states what must be accomplished — never how — and the process decides whether, when and by whom it is done. It is the unit of accountability of change control — nothing is modified without a request that authorised it, and no authorisation survives without the record that carries it.

> Around the record sits a loop with a gate in it: declare, classify, trace the impact, decide, execute, verify, close. Its tension is structural, not incidental — every gate that slows an unsafe change also slows a necessary one — so the design question of the practice is not whether to control change but where to put the gate and how much of the queue to pre-authorise.

## Formulation

(TBD)

## QA

### Is a pull request a change request?

> Yes, when the repository treats the merge as the authorisation gate. A pull request is declarative in the same sense — it states the target state and leaves the means to the author — it is classified, its impact is reviewed, a decision is recorded on it, and it is closed after the merge. What it lacks, compared with the manufacturing form, is a separate change order: the merge commit is both the authorisation and the execution record.

### What distinguishes a change request from a change order?

> The request asks; the order dispatches. An engineering change request states what must become different and why; an engineering change order is issued after approval and fixes the means, the schedule and the affected items. Software collapses the two steps into the pull-request-and-merge pair, which is why the distinction is easier to see in manufacturing than in a repository.

### Why is the practice not simply "change management"?

> Because change management also carries the organisational side — readiness, communication, training, adoption — while the change request only carries the controlled modification of the element. The practice is the operative core of change management, not its whole.

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) — the canonical technica guide this note's shell and table grammar follow
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) — the evaluation criteria applied above
- [Change request](https://en.wikipedia.org/wiki/Change_request) — Wikipedia, revision 1319454339 (29 October 2025), CC BY-SA 4.0 — the source of the record's element list and the five-source account
- Keller, A. (2005). Automating the change management process with electronic contracts. *Proceedings of the 2005 Seventh IEEE International Conference on E-Commerce Technology Workshops*, 99–108.
- Dennis, A., Wixom, B. H., & Tegarden, D. (2002). *System analysis & design: An object-oriented approach with UML*. Wiley.
- Loch, C. H., & Terwiesch, C. (1999). Accelerating the process of engineering change orders: Capacity and congestion effects. *Journal of Product Innovation Management*, 16(2), 145–159.
- Pikosz, P., & Malmqvist, J. (1998). A comparative study of engineering change management in three Swedish engineering companies. *Proceedings of DETC98, ASME Design Engineering Technical Conference*, 78–85.
- Huang, G. H., & Mak, K. L. (1999). Current practices of engineering change management in UK manufacturing industries. *International Journal of Operations & Production Management*, 19(1), 21–37.
- Rajlich, V. (1999). Software change and evolution. In *SOFSEM'99, Lecture Notes in Computer Science 1725*, 189–202.
- Kajko-Mattsson, M. (1999). Maintenance at ABB (II): Change execution processes. *Proceedings of the International Conference on Software Maintenance*, 307–315.
- Axelos. (2019). *ITIL 4* — change enablement, change authority and the standard/normal/emergency route set.
- International Organization for Standardization. (2017). *ISO 10007:2017 — Quality management: Guidelines for configuration management*.
- [Meta Tecnica](/view.html?p=notes/technica/meta/tecnica.md) — the reflexive shelf that owns the technica vocabulary
- [Technical Activity](/view.html?p=notes/technica/meta/technical-activity.md) — the technical doing-family the loop's steps belong to
- [Configuration Management](/view.html?p=notes/technica/computation/system/operation/configuration-management.md) — the practice that fixes the baseline a request changes
- [Source Code](/view.html?p=notes/technica/computation/system/operation/source-code.md) — the software artifact whose changes the pull request controls
- [WildFly](/view.html?p=notes/technica/general/wildfly.md) — a production system whose change-management row this practice types
- [Program](/view.html?p=notes/technica/production/industry/software/production/program.md) — the production-governance reading of change control
