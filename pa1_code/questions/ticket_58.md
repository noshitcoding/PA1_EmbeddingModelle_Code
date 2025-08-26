Ticket Number: 58
Kategorie: Superkomplex

Problem:
In a multi-GPU training cluster with NVIDIA A100 80GB cards, intermittent segmentation faults occur during PyTorch distributed training. Logs include CUDA_ERROR_ILLEGAL_ADDRESS and memory access exceptions in torch.nn.parallel.DistributedDataParallel. Errors appear only under high GPU utilization and are not reproducible with identical batch inputs.

Solution:
The issue is likely caused by VRAM corruption due to improper memory isolation between GPU processes or failed peer-to-peer memory boundaries. In DGX or multi-GPU rack servers, cross-memory access (NVLink or PCIe peer mapping) can become unstable under extreme memory pressure if allocation tracking is out of sync—especially in environments with frequent GPU context switching or failed inter-process cleanup.

First, confirm that CUDA_LAUNCH_BLOCKING is enabled temporarily to identify the exact layer triggering the illegal access. Then isolate the memory strategy: if unified memory (torch.cuda.set_device()) or collective communication backends (e.g., NCCL) are mismatched, unexpected GPU memory overlap may occur.

Use nvidia-smi topo -m to verify correct NVLink mapping and confirm that no disabled interconnects exist. Also ensure PyTorch and CUDA versions are fully aligned with the GPU driver; even minor mismatches (e.g., PyTorch 2.1 with CUDA 11.7 and Driver 535.x) can result in undefined device behavior.

If errors persist, isolate the failing card using cuda-memcheck and test with isolated workloads. Memory faults that move between devices may indicate global kernel misbehavior; persistent faults on a single GPU may indicate VRAM degradation and require RMA diagnostics.