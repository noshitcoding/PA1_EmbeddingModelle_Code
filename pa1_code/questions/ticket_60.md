Ticket Number: 60
Kategorie: Superkomplex

Problem:
In a 4U GPU server (Supermicro SYS-420GP-TNAR+), multiple RTX 6000 Ada cards intermittently throttle under load. Logs show fluctuating PWR_LIMIT states and occasional system reboots during parallel training jobs. Power supply units are 2× 2.4kW redundant, and no thermal issues are detected.

Solution:
The root cause is likely a combination aus PCIe slot-level power draw exceeding ATX spec limits and transient current spikes not being absorbed by the onboard filtering of the power backplane. While the server’s PSU nominally supports the combined TDP (4×300W GPUs + CPUs), sudden current bursts during kernel launch can exceed what the PCIe lanes or risers are rated to deliver momentweise.

First, inspect nvidia-smi -q -d POWER under sustained and burst load. If the GPUs frequently report Power Draw > Power Limit with momentary clock drops, the VRMs are being throttled protectively. Also review BMC/IPMI logs for power events or undervoltage warnings.

Ensure all GPUs are powered via separate, dedicated 8-pin cables from the PSU—split rails or daisy-chained GPU power can lead to voltage sag. Also confirm that the BIOS is set to “Max Performance” mode and that platform power settings (PL1/PL2 limits) are sufficient to avoid contention with CPU loads.

If the issue persists under full GPU utilization, consider enabling power capping (nvidia-smi -pl 280) as a temporary workaround to stabilize the power envelope. Long term, consult the system vendor for validated riser and PSU combinations. Some configurations require upgraded backplane filtering or even 3kW PSU kits to maintain high GPU density under full compute load.