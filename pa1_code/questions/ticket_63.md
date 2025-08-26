Ticket Number: 63
Category: Supercomplex
Problem:
In 2U GPU servers with 4× A100 cards placed side by side, thermal imbalance develops after extended training. GPUs in adjacent slots show higher average temps and lower boost clocks (~200 MHz drop) than outer GPUs, despite identical workloads and cooling settings.

Solution:
Thermal coupling causes adjacent GPUs to heat each other due to insufficient airflow separation.
Use nvidia-smi to track long-term temperatures and detect thermal gradients >5 °C.
Increase fan speed profiles in BMC/IPMI to maximum cooling.
If airflow ducts are missing, consider adding physical air guides or spacing plates.
Rotate workload assignment across GPUs to avoid permanent thermal imbalance.
For long-term solution, upgrade chassis airflow design or switch to dedicated blower-cooled cards.
Monitor GPU clocks under sustained load and apply power caps (nvidia-smi -pl) if temperature thresholds are continuously exceeded.

