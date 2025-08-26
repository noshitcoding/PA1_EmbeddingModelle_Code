Ticket Number: 59
Kategorie: Superkomplex

Problem:
Inference latency increased by 40–60% on a rack of Dell R760xa servers equipped with NVIDIA L40 GPUs. Affected workloads include real-time vision processing pipelines using TensorRT and ONNX models. No thermal issues detected, but power draw remains below expected under full load, with GPU clocks not reaching boost frequency.

Solution:
This issue is typically caused by suboptimal BIOS and vGPU profile settings that prevent the L40 from utilizing its full performance envelope. On Dell R760xa platforms, BIOS defaults often throttle PL1/PL2 settings or enable C-state transitions that interfere with PCIe throughput and boost clock activation.

Start by verifying BIOS settings: disable C-States, set Performance Mode to Maximum Performance, and ensure PCIe ASPM is disabled. On supported systems, manually fix PCIe link speed and width to Gen4 x16 per GPU.

Next, review GPU driver and CUDA stack: ensure the correct L40-compatible driver branch (e.g. 535+ production drivers) is installed. Run nvidia-smi -q -d PERFORMANCE to validate whether the card is locked in P2 state under load. If so, this indicates power or thermal constraints.

Also check if MIG (Multi-Instance GPU) is active; if configured unintentionally, it fragments performance capacity.

If using vGPU, confirm that assigned profiles support full hardware capabilities. Many L40 vGPU profiles limit memory bandwidth or boost clocks. For real-time inferencing, bare metal or passthrough is often preferable.

Finally, apply NVIDIA’s recommended firmware bundle for L40s, and monitor inference times after reboot and warm-up. Proper BIOS-tuning restores boost clocks, PCIe performance, and real-time inference speed.