Ticket Number: 55
Kategorie: Superkomplex

Problem:
After a firmware upgrade of NetApp AFF A300 controllers and enabling SnapLock Compliance mode on a newly created volume, automated snapshot deletions fail with ONTAP EMS: snapdelete.failed and compliance clocks report inconsistent values across nodes. Older snapshots on FlexVols remain undeletable despite retention expiry.

Solution:
The root cause is a misalignment of the SnapLock compliance clocks across the HA pair, which prevents snapshot expiration logic from executing correctly. This typically occurs after controller firmware updates or replacement where the secure compliance clock (set via priv set diag) was not reinitialized or synchronized across both nodes.

First, validate the compliance clock status on both nodes using snaplock compliance-clock show. If the clocks differ, deletion logic will halt to preserve legal integrity. You must contact NetApp Support to reinitialize or resync the compliance clock under secure supervision—this cannot be done independently in Compliance mode due to regulatory controls.

Additionally, check if volume autosize or autogrow is enabled. If the volume is full and SnapLock prevents deletions, ONTAP may enter a non-recoverable space-lock situation. If observed, emergency expansion may be necessary.

Ensure that snapmirror retention policies (if used) do not prevent expiration at the destination and confirm the retention period and snaplock type (compliance vs enterprise) match organizational policy.

Once compliance clocks are verified and matched, expired snapshots can be pruned and normal deletion logic restored. Schedule deletion to occur during off-peak I/O hours to prevent latency spikes.