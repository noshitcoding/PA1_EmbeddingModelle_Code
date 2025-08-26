Ticket Number: 64
Category: Supercomplex
Problem:
In A100 multi-GPU training nodes connected via NVLink, random NCCL failures occur after ECC memory warnings.
Though NVLink appears active, latency spikes and all-reduce operations hang. ECC logs show correctable memory errors before communication instability.

Solution:
Correctable ECC errors can leave NVLink in an inconsistent retry state.
While the link stays 'up', low-level resynchronization fails.
Check ECC counters with nvidia-smi and DCGM telemetry.
Enable PCIe Advanced RAS and monitor for persistent ECC drift.
Use DCGM to trigger automatic GPU isolation when thresholds are breached.
Apply nvidia-smi topo -r to reset NVLink links between workloads.
Update drivers and firmware, and investigate hardware health if a specific GPU is affected repeatedly.
Avoid disabling ECC unless testing explicitly requires it.