---
tags: [note, index]
---

# LSM Tree

- [Data Maps (Index)](/view.html?p=notes/technica/computation/data-system/data-maps-index.md)

> An **LSM tree**, or Log-Structured Merge-tree, is a data structure used in databases to optimize write performance by sequentially writing entries into a log and periodically merging them into a sorted on-disk structure.
> 

## References

[**SSTable**](/view.html?p=notes/technica/computation/data-system/sstable.md)

- Starting from Zero: Build an LSM Database with 500 Lines of Code  / [https://www.alibabacloud.com/blog/starting-from-zero-build-an-lsm-database-with-500-lines-of-code_598114](https://www.alibabacloud.com/blog/starting-from-zero-build-an-lsm-database-with-500-lines-of-code_598114)
- [A better description of LSM trees](https://www.scattered-thoughts.net/writing/a-better-description-of-lsm-trees/) — essay on read/write/space amplification and lag under deletes and MVCC, and a clock-based merge alternative.
- [Hacker News discussion](https://news.ycombinator.com/item?id=50799357) — comments on the merge condition and whether clock-based merging is used in engines like RocksDB/Cassandra.
- [Companion code](https://github.com/jamii/a-better-description-of-lsm-trees).