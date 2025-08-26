Ticket Number: 70
Category: Supercomplex

Problem:
After deploying servers equipped with NVIDIA BlueField-2 SmartNICs in DPU mode, some nodes intermittently drop connections to backend storage systems during high-throughput transfers. This occurs despite stable link states and no apparent errors on the network fabric. Affected nodes show inconsistent RDMA availability, and certain workloads fail to initialize network interfaces during boot.

Solution:
The problem originates from a mismatch between SmartNIC firmware versions and the host-side kernel driver stack, particularly in environments using mixed OS versions or varying levels of Mellanox OFED compatibility. When the DPU runs in SmartNIC mode with control-plane redirection or full offload enabled, it assumes full responsibility for specific protocol stacks, such as iSCSI, NVMe-oF, or RDMA over Converged Ethernet (RoCEv2). If the host OS lacks appropriate integration or uses outdated device tree overlays, driver handshake during initialization can partially fail without a hard fault.

Additionally, improper resource pinning between DPU cores and host NUMA topology may lead to unpredictable behavior under load, especially when packet inspection, storage translation, and telemetry services all compete for SmartNIC processing capacity. This is often not visible via traditional interface health checks.

Resolution involves aligning the host OS drivers (kernel modules, OFED stack, or upstream equivalents) with the SmartNIC’s firmware and management software. Furthermore, offload features must be selectively enabled based on compatibility matrices—especially when legacy storage protocols are in use. Careful binding of SmartNIC services to dedicated cores and validation of PCIe topology and bandwidth guarantees per host also help ensure consistent performance.

Once drivers and firmware are harmonized and workloads are mapped with awareness of offload capabilities, stability across all network storage sessions is restored and performance gains from DPU acceleration are realized without regressions.