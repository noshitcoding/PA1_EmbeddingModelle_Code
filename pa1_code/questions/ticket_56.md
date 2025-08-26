Ticket Number: 56
Kategorie: Superkomplex

Problem:
On a DGX H100 cluster running mixed LLM workloads, several nodes report thermal throttling and reduced inference throughput under sustained load. nvidia-smi shows core temperatures >90°C despite active liquid cooling. Performance degradation begins after 10–15 minutes of batch inferencing using HuggingFace models with >30GB VRAM allocation.

Solution:
The issue is related to a combination of power-envelope misconfiguration and insufficient coolant flow under high-density sustained compute. The H100 SXM5 modules can exceed 700W transiently, and if system firmware (BMC or BIOS) enforces conservative thermal/power profiles, throttling occurs even with liquid cooling systems in place.

First, review DCGM telemetry logs to correlate power draw, fan speed (if hybrid cooled), and clock frequency over time. Confirm whether nodes are operating in default Auto power mode or locked under nvidia-smi -pl. If set too low (e.g., 500–550W), workloads will not reach full potential.

Next, verify liquid cooling system diagnostics (flow rate, inlet/outlet delta). Even minimal degradation (e.g., 10% flow drop) causes exponential rise in junction temp under batch load. Inspect for possible micro-air bubbles or cold plate degradation.

Also ensure correct application of NVIDIA’s prescribed thermal compound and mounting torque, particularly after system service events. DGX nodes may report thermal OK in BMC, while contact pressure still impacts dissipation.

Finally, consider enabling persistent compute mode and setting PowerMizer to Maximum Performance for long-running batch tasks. If workloads remain unstable, open an NVIDIA Enterprise support ticket with full DCGM profile dumps and firmware baselines.