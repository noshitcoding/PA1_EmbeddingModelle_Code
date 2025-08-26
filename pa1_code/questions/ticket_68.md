Ticket Number: 68
Category: Supercomplex

Problem:
During a scheduled scale-out of an AI training cluster connected via 100 GbE interfaces, several nodes began to experience intermittent packet loss and degraded inter-node communication performance. The issue manifested during large collective operations and was more pronounced in topologies with more than 64 concurrent nodes. Standard monitoring showed no link drops, but high retransmission rates were detected.

Solution:
This issue results from a mismatch between the network fabric’s oversubscription ratio and the bursty nature of distributed AI traffic, particularly during collective operations such as gradient aggregation. While the leaf-spine architecture is capable of handling peak throughput per node in theory, in practice the combination of high concurrency and suboptimal ECMP path balancing leads to transient congestion and queue drops at the spine level.

Moreover, if traffic shaping or Quality of Service is not appropriately configured to prioritize latency-sensitive RDMA or MPI flows, bandwidth-heavy background services such as logging or checkpointing may cause buffer overruns in shared queues.

A contributing factor may also be asymmetry in link utilization due to uneven hashing of flow groups across uplinks. Without deterministic traffic distribution or congestion-aware routing, specific uplinks become overloaded while others remain underutilized.

To mitigate the issue, the network team should reevaluate ECMP hash algorithms and consider deploying congestion-aware load balancing strategies. Switch buffer tuning, priority queue assignment, and deep queue monitoring must be reviewed to ensure they align with the real-time characteristics of distributed training. Lastly, traffic isolation between control-plane and data-plane communication is essential to avoid head-of-line blocking, especially in multi-tenant AI workloads.

Once implemented, inter-node latency will stabilize and throughput during training operations will become more predictable, even at full cluster scale.