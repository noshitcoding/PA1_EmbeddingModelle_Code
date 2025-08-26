Ticket Number: 61
Category: Supercomplex
Problem:
During distributed training with PyTorch Lightning across 8 nodes using NVIDIA A100 GPUs and Mellanox HDR InfiniBand, NCCL intermittently fails with unhandled system error messages. Training jobs crash after a few epochs without clear cause, despite low resource utilization.

Solution:
The issue stems from improper InfiniBand transport setup and NCCL misconfiguration in a multi-node environment.
First, ensure NCCL_IB_HCA is set to the correct interface (e.g., mlx5_0) by checking with ibdev2netdev. Confirm RDMA support and consistent subnet manager presence across nodes.
Enable NCCL logging with NCCL_DEBUG=INFO and watch for NET/IB : Failed to connect messages. In RoCEv2 networks, verify DSCP and ECN settings to avoid packet drops.
Set MTU to 65520 on all IB interfaces. Use nccl-tests to benchmark connectivity independently.
If issues persist, disable peer-to-peer features and enforce process-to-GPU binding with appropriate CUDA_VISIBLE_DEVICES.
Validate with NCCL_TOPO_DUMP_FILE if topology auto-detection fails.