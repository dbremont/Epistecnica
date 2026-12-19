---
tags: [note, computer-network, protocol]
---

# Transmission Control Protocol (TCP)

- [HTTP](/view.html?p=notes/technica/computation/telecom/http.md)

> **Transmission Control Protocol (TCP)** is a core protocol of the Internet protocol suite that provides reliable, ordered, and error-checked delivery of a stream of bytes between applications running on hosts communicating via an IP network.
> 

> TCP is a stateful, reliable, stream-oriented transport protocol that uses sequence numbering, acknowledgments, timers, windowing, and congestion control to provide robust communication over inherently unreliable IP networks.
> 

> TCP is stateful, maintaining **per-connection state** in the form of **Transmission Control Blocks (TCBs)**, which store all relevant connection parameters (e.g., sequence numbers, window sizes, timers).
> 

![image.png](/assets/note/technica/computation/telecom/transmission-control-protocol-tcp/image.png)

QA:

- What happens to a **TCP** connection if a process is abruptly shut down, let's say with `kill -9`?
- How to monitor all data flowing thought a TCP Socket?

### Technical Definition:

> TCP is a **connection-oriented**, **byte-stream**, **full-duplex**, **transport-layer protocol** defined in [RFC 793](https://datatracker.ietf.org/doc/html/rfc793) and updated by multiple subsequent RFCs. It operates atop the Internet Protocol (IP) and establishes a **virtual circuit** using a **three-way handshake** mechanism for connection establishment, involving the SYN, SYN-ACK, and ACK segments.
> 

TCP provides:

1. **Reliable Data Transfer**
    
    Data is segmented into TCP segments, each encapsulated with a header containing sequence and acknowledgment numbers. TCP ensures in-order delivery via:
    
    - **Sequence numbers** for each byte.
    - **Acknowledgment numbers** confirming receipt.
    - **Retransmission** of lost segments via timeout or duplicate ACKs (e.g., Fast Retransmit).
    - **Checksums** for error detection over the segment.
2. **Flow Control**
    
    Implemented using a **sliding window protocol**, where the receiver advertises a window size (in bytes) indicating how much data it can buffer. This prevents the sender from overwhelming the receiver.
    
3. **Congestion Control**
    
    TCP dynamically adjusts its sending rate based on perceived network congestion using algorithms such as:
    
    - **Slow Start**
    - **Congestion Avoidance**
    - **Fast Retransmit**
    - **Fast Recovery**
        
        These are standardized in algorithms like **TCP Reno**, **TCP NewReno**, and **CUBIC**.
        
4. **Multiplexing and Demultiplexing**
    
    TCP uses **16-bit port numbers** to allow multiple connections between endpoints. A TCP connection is uniquely identified by a 4-tuple: *(source IP, source port, destination IP, destination port)*.
    
5. **Header Structure**
    
    TCP segments have a minimum 20-byte header containing fields such as:
    
    - Source and destination ports
    - Sequence number
    - Acknowledgment number
    - Data offset
    - Flags (e.g., SYN, ACK, FIN, RST)
    - Window size
    - Checksum
    - Urgent pointer
    - Optional fields (e.g., SACK, timestamp)

## Connection State at Extreme Scale

TCP's per-connection state is what makes a conventional kernel stack expensive at very large connection counts. On Linux 6.8, an idle server-side TCP connection costs roughly **4 KB** across the kernel objects that hold it: `struct tcp_sock`, the socket inode, `struct file`, a dentry, and an epoll entry (see [Berkeley Socket](/view.html?p=notes/technica/computation/operating-system/linux/berkeley-socket.md) for the breakdown). At that rate, one billion connections would need about **4 TB** of RAM before any queued data is counted.

The absolute state a minimal server push connection needs is much smaller: client IPv4 address (32 bits), client port (16 bits), the server's sequence number (32 bits), and the client's sequence number (32 bits) — 14 bytes, or 112 bits. A purpose-built user-space stack can stay close to that floor by dropping features it does not need:

- **Stateless handshake with SYN cookies.** Rather than allocating a half-open connection when the SYN arrives, the server encodes the handshake state into its initial sequence number, which the client echoes back in the final ACK. [SYN cookies](https://en.wikipedia.org/wiki/SYN_cookies) remove the need for a SYN queue of half-open TCP state at the cost of some TCP option support.
- **No per-connection timers.** Instead of a timer structure per connection, a background sweep walks the connection table and uses a record's position to schedule keepalives.
- **No per-connection packet buffers.** If every message fits inside one packet, data can be processed without allocating a persistent send/receive buffer per connection.
- **No TLS keys or TCP options.** The keys alone would dwarf a tiny connection record; the C1B demonstration uses plain HTTP over IPv4 only.

The article's C1B stack keeps a 101-bit record per idle connection (packed client address, both sequence numbers, subscription target, and keepalive age), about 12.6 bytes, or 13.4 bytes per slot once bucket occupancy is counted. This is not a general-purpose TCP implementation: it is a specialized, single-threaded, IPv4-only server-push stack that trades away options, window scaling, TLS, and buffering. Its value is as a bound on what TCP actually requires and as a contrast with the roughly 4 KB per-socket cost of the Linux kernel stack.

## Analysis

- [ ]  https://github.com/dachad/tcpgoon
- [ ]  netstat / ss
- [ ]  lsof
- [ ]  tcpdump
- [ ]  strace
- [ ]  nethogs / iftop / bmon
- [ ]  conntrack
- [ ]  tcpflow
- [ ]  iperf3
- [ ]  hping3
- [ ]  socat
- [ ]  /proc/net/tcp
- [ ]  socket, psutil, scapy, pyshark, asyncio
- [ ]  https://sandbox.ws/en/tcp-client

## References

- [Transmission Control Protocol](https://www.ietf.org/rfc/rfc793.txt)
- [TCP Flow Control](https://www.brianstorti.com/tcp-flow-control/)
- [TCP congestion control](https://en.wikipedia.org/wiki/TCP_congestion_control)
- [Sending variable sized packets over the network using TCP/IP](https://stackoverflow.com/questions/40415864/sending-variable-sized-packets-over-the-network-using-tcp-ip)
- Alizadeh, M., Greenberg, A., Maltz, D. A., Padhye, J., Patel, P., Prabhakar, B., Sengupta, S., & Sridharan, M. (2010). Data Center TCP (DCTCP). 63–74.
- TCP/IP Connection Primer https://levelup.gitconnected.com/linux-kernel-tuning-for-high-performance-networking-5999a13b3fb4
- When can two TCP sockets share a local address? (cloudflare.com) https://news.ycombinator.com/item?id=35231276
- Keepalive https://www.wikiwand.com/en/Keepalive
- [A TCP port redirector for UNIX](https://github.com/troglobit/redir)
- [The physical layer puts bits and bytes on the wire - between two nodes. The data link layer frames them and directs the frames to the local destination](https://networkengineering.stackexchange.com/questions/76219/why-in-the-tcp-ip-model-the-link-physical-are-one)
- [Deep-Dive into TCP Connection Establishment Process](https://medium.com/@wrong.about/deep-dive-into-tcp-connection-establishment-process-f6cfb7b4e8e1)
- [Multipath TCP](https://en.wikipedia.org/wiki/Multipath_TCP)
- https://enhancedformysql.github.io/animation/handshake.html
- https://www.saminiir.com/lets-code-tcp-ip-stack-1-ethernet-arp/
- https://news.ycombinator.com/item?id=10654285
- https://doingfedtime.com/new-interactive-tcp-handshake-visualization-tool-free/
- Kyle Cascade. *Solving the 1 Billion Concurrent Connections (C1B) Problem On My Laptop* (2026-11-28). https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/
- [SYN cookies](https://en.wikipedia.org/wiki/SYN_cookies)