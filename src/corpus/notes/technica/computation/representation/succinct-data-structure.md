---
tags: [note, technique]
---

# Succinct Data Structure


> How to represent data with the minimum about of information?
> 

> **Succinct data structures** are designed to represent large amounts of data in a space-efficient manner efficiently.
> 

Several techniques can be used to create such structures, including:

- **Bit-level compression** uses variable-length encoding to represent data in fewer bits than its original size. For example, Huffman coding or arithmetic coding can be used to compress data at the bit level.
- **Wavelet trees**: This structure allows the representation of a sequence of elements by storing the wavelet transform of the sequence, which represents the sequence in terms of its frequency components.
- **Bloom filters**: This probabilistic data structure tests whether an element is a set member. It encodes the set using a bit array and a set of hash functions.
- **Compact tries**: This tree-like structure stores a set of strings, compressing them to minimize memory usage.
- **Elias-Fano encoding**: This technique encodes monotonic sequences of integers in a compressed form. It uses a combination of delta encoding and variable-length encoding to represent the integers in fewer bits.

## Example: Packing a Connection Table

A connection table in the C1B experiment is a concrete exercise in “position is free storage.” The starting key is an IPv4 address plus port, 48 bits total:

1. Pack the 32-bit IPv4 address and 16-bit port into one 48-bit value.
2. Scramble it with a reversible, keyed permutation so that clumpy IPv4 addresses spread evenly across buckets.
3. Use the top 26 bits of the scrambled value to select a bucket. Those 26 bits are now implied by **which bucket the record is in** and do not need to be stored.
4. Store only the remaining 22 bits, plus a 1-bit tag choosing between the two candidate buckets in a cuckoo-hash table — 23 bits per stored address.

To look up a connection, the bucket index supplies the missing high bits, the record supplies the low bits and tag, and the reversible permutation recovers the original address and port exactly. The full per-connection record is 101 bits: 23 for the packed address, 32 for the server's sequence number, 32 for the client's sequence number, 12 for the subscribed county, and 2 for keepalive age. Ten records fit in a 128-byte bucket (12.8 bytes per slot); with normal bucket occupancy the real run used about 13.4 bytes per connection.

The general principle is that an encoding should avoid storing information the data structure's own location already determines. The keyed permutation is what makes the hidden bits usable — without scrambling, the bucket prefix would reflect the clumpy structure of real IPv4 allocations. See [In-Memory Representation](/view.html?p=notes/technica/computation/representation/in-memory-representation.md) for the Cuckoo Hash Table entry, and [Transmission Control Protocol (TCP)](/view.html?p=notes/technica/computation/telecom/transmission-control-protocol-tcp.md) for the connection-state budget.

## References

- [Succinct data structure](https://en.wikipedia.org/wiki/Succinct_data_structure)
- Kyle Cascade. *Solving the 1 Billion Concurrent Connections (C1B) Problem On My Laptop* (2026-11-28). https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/
- [Cuckoo hashing](https://en.wikipedia.org/wiki/Cuckoo_hashing)