---
tags: [note, i-o]
---

# I/O Event Notification

I/O event notification is a programming technique that lets a program receive notifications when I/O operations become available or complete. It is commonly used in event-driven programming models and asynchronous I/O systems.

In an I/O event notification system, the operating system or I/O framework notifies the program when a particular I/O event occurs, such as data becoming available on a socket or a file becoming writable. The program can then take appropriate action, such as reading or writing data, or initiating another I/O operation.

I/O event notification lets a program avoid blocking while waiting for I/O to complete. Instead, it can continue executing other tasks or responding to other events while waiting for I/O to become available.

Common examples include `select`, `poll`, and `epoll` in Unix-like operating systems, `kqueue` on BSD and macOS, and IOCP (I/O Completion Ports) on Windows.

## The C10k problem

The classic motivation for event notification is the **C10k problem**: in 1999, serving ten thousand simultaneous clients with one thread or process per connection became obviously impractical. The answer was non-blocking sockets plus readiness notification — `epoll` on Linux and `kqueue` on BSD — so one thread could watch many sockets and handle whichever ones are ready. This is the concurrency model behind event-driven servers such as Nginx; see [Web Server](/view.html?p=notes/technica/computation/miscelanea/web-server.md) and [I/O Multiplexing](/view.html?p=notes/technica/computation/operating-system/linux/i-o-multiplexing.md).

Event notification removes the cost of a thread waiting per connection, but it does not make connection state free. Each registered socket still consumes kernel memory: in the measured Linux idle-TCP breakdown, the `epoll` entry alone is about 128 bytes, alongside roughly 4 KB total per socket for the TCP control block, inode, file, and dentry. The C10k/C1M/C10M progression is therefore partly a concurrency-model story and partly a memory-density story; see [Berkeley Socket](/view.html?p=notes/technica/computation/operating-system/linux/berkeley-socket.md) and [Linux Network Stack](/view.html?p=notes/technica/computation/operating-system/linux/linux-network-stack.md).

Readiness notification (`epoll`, `kqueue`) says a descriptor is ready for an operation; completion notification (IOCP, and `io_uring` in its completion-oriented mode) reports that an operation has finished. The distinction matters when designing an event loop, but either form lets a server avoid a dedicated blocked thread per connection.

## References

- [Async IO on Linux: select, poll, and epoll](https://jvns.ca/blog/2017/06/03/async-io-on-linux--select--poll--and--epoll/)
- [The C10k problem](https://www.kegel.com/c10k.html)
- Kyle Cascade. *Solving the 1 Billion Concurrent Connections (C1B) Problem On My Laptop* (2026-11-28). https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/
