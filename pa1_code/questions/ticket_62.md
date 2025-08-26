Ticket Number: 62
Category: Supercomplex
Problem:
After migrating transformer models (e.g., LLaMA2-70B, BLOOMZ) to FP8 inference on NVIDIA Hopper GPUs using TensorRT-LLM, output quality dropped and results became non-deterministic. BLEU scores fluctuated and inference outputs varied even with fixed seeds.

Solution:
The issue is due to unstable quantization scaling in the FP8 dynamic range logic (E4M3/E5M2).
Hopper GPUs require proper calibration and channel-wise quantization.
Ensure all models are post-quantized via PTQ or AWQ with TensorRT using static calibration ranges.
Avoid using FP8 for sensitive layers (e.g., Embedding, LayerNorm, Softmax).
Set TORCH_CUDA_DETERMINISTIC=1 and use fallback precision mechanisms for unstable layers.
Compare outputs to FP16 baselines and monitor entropy or BLEU divergence during batch inference.
Update TensorRT-LLM and enable deterministic builder settings during ONNX export and TRT conversion.