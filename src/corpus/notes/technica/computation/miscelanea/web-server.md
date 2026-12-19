---
tags: [note]
---

# Web Server

- [Web Framework](/view.html?p=notes/technica/computation/miscelanea/web-framework.md)

> A **web server** is a **stateful, network-facing software system that implements HTTP(S) semantics over TCP/QUIC transport, orchestrates concurrency, and maps requests to resources or applications**, serving as the foundational **application-layer endpoint** of the web.
> 

## Server Space

| Server | Concurrency Model | Key Features | Typical Use Cases | Performance Notes |
| --- | --- | --- | --- | --- |
| **Apache HTTP Server** | Process-per-connection (Prefork), Thread-per-connection (Worker), Event-driven (Event MPM) | Rich module ecosystem, `.htaccess`, dynamic configuration, CGI/FastCGI support | Shared hosting, legacy PHP apps, environments needing per-directory overrides | Higher memory footprint under high concurrency; flexible but less efficient for static content |
| **tiny-nginx** ([source](https://github.com/gd-arnold/tiny-nginx)) | Event-driven, non-blocking sockets, one event loop per worker | The minimal instance of the nginx architecture: epoll registration, accept, read, write, keep-alive | Reading the event-driven model; a teaching server rather than a deployment | Small and readable; not a product |
| **Nginx** | Event-driven, async non-blocking I/O (single-threaded workers, each with event loop) | Reverse proxy, load balancing, caching, TLS termination, efficient static file serving | High-concurrency environments, microservices reverse proxy, CDN edges | Very low memory usage per connection; excels at handling 10k–1M concurrent clients |
| **Lighttpd** | Event-driven async (like Nginx) | Lightweight, optimized for low memory, FastCGI support | Embedded systems, low-resource servers | Faster than Apache for static content, but less feature-rich than Nginx |
| **Caddy** | Event-driven, Go-based concurrency | Automatic HTTPS (Let’s Encrypt), modern config, built-in reverse proxy | Developer-friendly setups, quick TLS deployment | Lower raw throughput than Nginx, but easier TLS automation |
| **Microsoft IIS** | Thread pool + I/O Completion Ports (IOCP) | Deep Windows integration, ASP.NET/ISAPI support, GUI management | Enterprise Windows environments | Good performance on Windows, but tied to Windows ecosystem |
| **Tomcat** (Servlet Container) | Thread-per-request model (Java threads) | Java EE servlet/JSP engine, integration with Spring/Java apps | Java enterprise applications | Not optimized for static files; often run behind Nginx/Apache |
| **Node.js (as web server)** | Event loop with async I/O (libuv) | JavaScript runtime, full app server, not just static serving | Real-time apps (chat, APIs, microservices) | Excellent concurrency, but single-threaded bottlenecks possible |
| **Cherokee** | Event-driven async | Web-based admin UI, reverse proxy features | Experimental/educational, ease of admin | Never gained mass adoption; lower ecosystem support |
| **LiteSpeed** | vent-driven, async non-blocking I/O (proprietary implementation) | Drop-in Apache replacement, HTTP/3/QUIC support, LSAPI (optimized PHP handler), caching, built-in security features | High-performance hosting (esp. WordPress/PHP), commercial hosting providers | Very high throughput and efficient PHP handling; proprietary (open-source fork exists: OpenLiteSpeed) |

## Connection-Scaling Milestones

The capacity of a web server is usually discussed as a concurrency-model question, but each milestone is also a memory-and-state question:

| Milestone | Problem | Answer |
| --- | --- | --- |
| **C10k** (1999) | A server cannot afford one thread or process per connection for 10,000 clients. | Non-blocking sockets plus readiness notification — `epoll` on Linux, `kqueue` on BSD — let one event loop watch many sockets. This is the architecture behind Nginx and most event-driven servers. |
| **C1M** | A million simultaneous connections on one server. | Erlang/FreeBSD reached over 2 million TCP connections (WhatsApp, 2012); Phoenix reached 2 million WebSockets (2015). Event-driven runtimes and tuned kernels make C1M routine. |
| **C10M** | Ten million connections; the kernel's per-socket bookkeeping becomes the bottleneck. | Moving the network stack out of the kernel — user-space TCP/IP, kernel bypass, and later XDP/DPDK — to control memory and packet processing directly. |
| **C1B** (2026) | One billion concurrent connections on a 16 GB laptop. | A purpose-built user-space TCP/IP stack with roughly 13.4 bytes of state per connection: packed tuples in a bucketed cuckoo-hash table, stateless SYN-cookie handshakes, no per-connection timers or buffers, plain IPv4 HTTP, and no TLS. It is a demonstration, not a general-purpose web server. |

The important distinction is that event-driven I/O removes the **thread cost** of waiting on connections, but not the **state cost** of remembering them. A kernel TCP socket costs about 4 KB before data buffers, so a billion kernel sockets are a memory-budget failure no matter how good the event loop is. See [Berkeley Socket](/view.html?p=notes/technica/computation/operating-system/linux/berkeley-socket.md), [Linux Network Stack](/view.html?p=notes/technica/computation/operating-system/linux/linux-network-stack.md), [I/O Event Notification](/view.html?p=notes/technica/computation/operating-system/linux/i-o-event-notification.md), and [Transmission Control Protocol (TCP)](/view.html?p=notes/technica/computation/telecom/transmission-control-protocol-tcp.md).

## References

- https://en.wikipedia.org/wiki/Web_server
- https://en.wikipedia.org/wiki/Client%E2%80%93server_model
- https://github.com/dbremont/documentorum/blob/main/component/multinode/NGINX.md
- https://github.com/dbremont/documentorum/blob/main/component/multinode/Apache%20HTTP%20Server.md
- [The C10k problem](https://www.kegel.com/c10k.html)
- [1,000,000 Concurrent Connections](https://josephmate.github.io/2022-04-14-max-connections/)
- Kyle Cascade. *Solving the 1 Billion Concurrent Connections (C1B) Problem On My Laptop* (2026-11-28). https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/