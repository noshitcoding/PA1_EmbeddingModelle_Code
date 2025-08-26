Ticket Number: 57
Kategorie: Superkomplex

Problem:
After an unplanned power outage, several servers with HPE Smart Array P816i-a RAID controllers failed to boot cleanly. System Event Logs show Cache Module Inconsistent, and RAID volumes appear degraded or stuck in recovery. In some cases, OS boot stalls indefinitely on Boot Device Not Found.

Solution:
The issue stems from incomplete cache flushes caused by a depleted or faulty Battery-Backed Write Cache (BBWC) module. During sudden power loss, the controller attempts to preserve unwritten cache data in its supercapacitor-backed memory. If the battery is not fully charged or degraded, cached write data may be lost or only partially flushed, causing array metadata inconsistencies.

First, access the RAID configuration utility (e.g., HPE SSA or UEFI RAID Manager) during POST and review cache module status. If flagged as Inconsistent or Failed, cache recovery is blocked by default for data safety. Do not force write-back mode unless data is confirmed consistent.

Next, verify battery health via ILO or SSA logs. If charge cycles exceed 80% life or status is Learn Cycle Needed, schedule replacement. For recovery, switch temporarily to write-through mode and allow background consistency check to complete.

If logical drives are degraded but accessible, initiate a surface scan or parity rebuild. For boot volume failures, consider booting via recovery ISO and verify GPT/MBR integrity. Also ensure the controller firmware is up-to-date—older versions contain known BBWC recovery bugs.

For environments with critical write I/O, consider upgrading to flash-backed cache (FBWC) modules with power loss protection and faster recovery.