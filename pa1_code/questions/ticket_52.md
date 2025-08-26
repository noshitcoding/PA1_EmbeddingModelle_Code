Ticket Number: 52
Kategorie: Superkomplex

Problem:
After rolling out Hybrid Azure AD Join for Windows 11 clients via GPO and AAD Connect, several devices show up as “Pending” or “Not Registered” in Azure AD. Despite successful domain joins and sync status in AAD Connect, Conditional Access and Intune Enrollment fail silently on affected endpoints.

Solution:
The issue results from a timing mismatch between the local domain join, the scheduled task for AAD registration (dsregcmd /join), and the device’s availability of internet connectivity at first login. Especially in VPN or staged deployment environments, the Azure AD registration task executes before the device can reach the required Microsoft endpoints (e.g. enterpriseregistration.windows.net, login.microsoftonline.com).

First, validate the presence and result of the scheduled task Automatic-Device-Join in the Task Scheduler. Review dsregcmd /status output, focusing on the “AzureAdJoined” and “Device State” values. For pending devices, manually run dsregcmd /debug /join and check for proxy or DNS failures.

Additionally, confirm that the GPO for Device Registration includes correct SCP configuration and that the service connection point is properly discoverable via nltest /dsgetdc:<domain>.

In environments using VPN, delay Hybrid Join by deferring the task execution using a custom script that waits for confirmed internet connectivity. If Intune is used, ensure MDM auto-enrollment settings are in place and assigned correctly via GPO or Co-Management.

After adjustments, reboot affected clients and verify successful registration in the Azure AD device inventory.