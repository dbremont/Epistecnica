---
tags: [note, model-of-computation]
---

# Actor Model of Computation


> The Actor Model of Computation is a theoretical framework for concurrent computation based on autonomous actors that communicate through asynchronous message passing.
> 

![](https://www.brianstorti.com/assets/images/actors.png)

**¿What computations does the model help us to encode?**

The model helps us encode computations involving concurrent processes that can operate independently and communicate with each other by exchanging messages.

**¿What is the abstract machine?**

The abstract machine in the Actor Model consists of a collection of actors, each with its own state and mailbox for incoming messages, and follows rules for message delivery and actor behavior.

**¿How to encode computations?**

Computations in the Actor Model are encoded by defining individual actors with their initial state, message processing rules, and message-passing interactions with other actors.

**¿What is an actor?**

An actor is a computational entity that, in response to a message it receives, can concurrently:

- send a finite number of messages to other actors;
- create a finite number of new actors;
- designate the behavior to be used for the next message it receives.

## The Actor Model as an Operating-System Discipline

> DbgOS, an operating system built in Rust, treats the actor model as the OS concurrency architecture rather than only a library or language abstraction. Actor instances replace threads and processes: each owns its state and processes one message at a time, with the loader and kernel enforcing the rules that make shared-memory concurrency bugs impossible by construction.

| Mechanism | DbgOS rule | Consequence |
| --- | --- | --- |
| **Module and actor metadata** | A module is an ELF binary whose metadata declares its actors and data schemas. An actor specifies its `Args`, `Msg` and state types; `#[derive(Schema)]` generates serialization and migration metadata. | Every persistent value has a known layout, which is what makes state migration across module versions possible. |
| **Message handling** | An actor runs `init` once, then handles one message at a time in `handle`. `Cx` provides actor lookup, message sending, actor creation, timers and tasks; `ReplyTo` is a reply slot for request-response. | Actors are isolated state machines; request-response and async/await patterns are built from message passing rather than blocking calls. |
| **No writable segments** | The loader rejects modules with writable segments; no shared writable memory exists between instances. | No locks are needed — locking primitives are not even exposed to modules. |
| **No blocking, bounded handlers** | Kernel and SDK functions never block, and a handler must complete inside a bounded time window or the kernel kills the instance. | No preemption and no re-entrancy are possible. CPU-heavy work must be written as cooperative Rust futures/tasks that yield state (manual stack management / “stack ripping”). |
| **Threadless memory** | An idle actor has no stack or saved register context, unlike a suspended thread (roughly 30–70 KB per idle thread, so 10,000 threads can cost about 500 MB). | Actor instances are much cheaper to keep idle; the trade-off is cooperative scheduling and restructuring CPU-bound work. |
| **Hot-swapping modules** | Swap granularity is a module (a set of actors). New messages are blocked, active handlers are allowed to finish within their bounded window, then state is migrated through schema metadata. | UI code, graphics/storage drivers and applications can be replaced without a reboot or losing state; useful for testing fixes in a live buggy state and for agent-driven iteration. |

> The article frames the result as a combination of known ideas rather than a new formal actor calculus: actors, schema-based state migration and module hot-swapping are composed into one OS design. It also notes that threads remain the right default for most systems, while the actor approach opens further possibilities such as suspending/restoring application state, migrating an application to another machine and extending message passing across machines.

## References

Agha, G. (1985). ACTORS: A Model of Concurrent Computation in Distributed Systems. https://dspace.mit.edu/handle/1721.1/6952

[The actor model in 10 minutes](https://www.brianstorti.com/the-actor-model/)

[Understanding The Actor Model To Build Non-blocking, High-throughput Distributed Systems - Scaleyourapp](https://scaleyourapp.com/actor-model/)

Tim Misiak, [An OS with no threads — The Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) (2026-12-03) — DbgOS's threadless actor design: module metadata, bounded handlers, no blocking or writable sharing, and hot-swapping.

Tim Misiak, [DbgOS](https://www.timdbg.com/posts/dbgos/) — the predecessor post introducing the OS experiment.