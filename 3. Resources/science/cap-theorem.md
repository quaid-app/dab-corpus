---
title: "CAP theorem"
description: "need to sacrifice consistency or availability in the presence of network partitions"
source: "https://simple.wikipedia.org/wiki/CAP_theorem"
tags: ["Resources", "science"]
license: "CC BY-SA"
---

# CAP theorem

The CAP theorem, also known as Brewer's theorem, is a concept in distributed computing that outlines the trade-offs between three crucial properties—Consistency, Availability, and Partition Tolerance. Proposed by Eric Brewer around the year 2000, the CAP theorem asserts that, in a distributed data store, it is impossible to simultaneously guarantee all three of the following:Consistency: Every read operation in the system returns the most recent write. In other words, all nodes in the system have the same data at the same time.
Availability: Every request to the system receives a non-error response, without any guarantee that it contains the most recent write. The system remains responsive even in the face of failures.
Partition Tolerance: The system continues to operate despite the loss of messages or network partitions, ensuring that each node can operate independently.

## Source

- Wikipedia Simple English: [CAP theorem](https://simple.wikipedia.org/wiki/CAP_theorem)
- License: [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/)
