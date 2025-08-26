Ticket Number: 53
Kategorie: Superkomplex

Problem:
Several production VMs hosted on a vSphere 7.0 U3 cluster with vSAN experience sporadic IO latency spikes and degraded application performance. The issue occurs primarily during backup windows and correlates with increased write amplification on one of the disk groups. vSAN health is “green”, but performance service graphs show spikes >100ms.

Solution:
The latency is caused by congestion within a specific disk group where the write buffer (cache tier) is intermittently saturated due to simultaneous snapshot creation and backup traffic. This is amplified if the affected disk group contains a lower-end write-intensive class SSD or one nearing endurance limits. While vSAN health may not flag the issue, it becomes visible in the “Backend Write Latency” and “Resync IOPS” metrics.

First, isolate the affected disk group in the vSAN Performance Service or vROps. If possible, migrate critical VMs off that host using DRS or vMotion. Then verify the SMART values of the cache device via ESXi shell or vSAN CLI. If write endurance is degraded, plan for SSD replacement.

Next, evaluate whether snapshots from your backup software (e.g., Veeam, Commvault) are overlapping with vSAN’s resync or rebalance operations. Stagger backup jobs or offload snapshots using VADP integration.

Finally, review the storage policy settings. Avoid “RAID5/6 Erasure Coding” on latency-sensitive VMs and consider reverting to FTT=1 RAID1 for high-IOPS workloads during peak times. Monitor over the next 72h and re-enable proactive rebalancing if disabled.