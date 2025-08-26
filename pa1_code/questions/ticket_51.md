Ticket Number: 51
Kategorie: Superkomplex

Problem:
After the internal rollout of the new Intune App Protection Policies for managed Android devices, multiple users report that enterprise apps such as Outlook and Teams crash upon startup. The issue only affects Samsung devices with Knox-enabled profiles, and occurs after a silent update of the Android System WebView component.

Solution:
The problem is caused by a conflict between the newly deployed Intune App Protection Policies and the Android System WebView rendering engine, which is required by several Microsoft mobile applications. On Samsung devices with Knox profiles, enforced isolation policies cause the WebView context to fail initialization when App Protection is set to restrict clipboard or storage access.

To resolve the issue, first confirm whether the affected devices received WebView version 125.x via managed Google Play. If so, temporarily roll back to version 124.x using Intune’s app configuration profiles or force-uninstall updates via OEMConfig.

Next, revise the App Protection Policy by disabling clipboard restriction and file encryption for targeted apps. Test the changes in a pilot group of Knox-enabled devices. Simultaneously, validate whether Samsung’s Knox Service Plugin (KSP) policies are enforcing conflicting container rules.

Finally, escalate to Microsoft support with logs from the Company Portal and Endpoint Manager, as a hotfix may be required for compatibility with newer WebView builds under Knox. Monitor telemetry from Endpoint Analytics to ensure crash rates return to baseline.