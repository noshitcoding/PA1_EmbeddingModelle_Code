Ticket Number: 65
Category: Supercomplex

Problem:
After upgrading several HPE Apollo 6500 Gen10 Plus nodes with dual AMD EPYC 9654 CPUs and eight NVIDIA H100 SXM5 GPUs, administrators observed intermittent node-level system hangs under mixed GPU/CPU stress tests. The issue manifests during concurrent deep learning workloads and intensive CPU-bound preprocessing. ILO logs show no thermal or PSU faults, but Linux kernel logs stop abruptly before the freeze.

Solution:
The problem is most likely related to NUMA locality imbalances and PCIe/NVLink contention during simultaneous memory-heavy operations. The EPYC 9654 is a 96-core chip with a highly segmented internal memory architecture (12 CCDs), and improper CPU pinning can cause unpredictable latency when GPU memory mapping competes for remote NUMA regions.

First, use numactl --hardware and lstopo to verify how GPUs are mapped to CPU nodes and memory channels. Check that deep learning frameworks (e.g., PyTorch or TensorFlow) do not rely solely on automatic CPU affinity. Explicitly assign processes using taskset or numactl to keep CPU-bound preprocessing on the same NUMA domain as its target GPU(s).

Additionally, inspect BIOS settings for “XGMI Link Topology” and “NPS” (NUMA per Socket) configuration. In many cases, setting NPS=4 improves locality on EPYC 9004 series for multi-GPU workflows. Also ensure memory interleaving is disabled unless explicitly needed for your workload.

If issues persist, apply the latest firmware for BMC, BIOS, and H100 Baseboard (ensure compatibility with NVLink and NVSwitch topologies). Finally, run an extended DCGM and CPU stress benchmark to validate that system hang no longer occurs under peak simultaneous load.