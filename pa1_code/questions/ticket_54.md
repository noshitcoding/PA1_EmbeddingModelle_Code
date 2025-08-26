Ticket Number: 54
Kategorie: Superkomplex

Problem:
After implementing new mail flow rules in Microsoft 365 Exchange Online to auto-redirect external invoices to a shared mailbox, several legitimate partner emails are quarantined or rejected with “550 5.7.26 Unauthenticated email from [domain] is not accepted”. DKIM and SPF are valid, but DMARC fails on redirected messages.

Solution:
The issue arises due to message rewriting performed by Exchange Online when auto-forwarding or redirecting messages to internal recipients. While SPF and DKIM pass on original delivery, the redirected mail alters the header signature, causing a DMARC fail on the receiving end—especially when external domains have strict DMARC policies (p=reject).

First, identify affected messages in the Message Trace Explorer and verify the Original Sender vs. Return-Path headers. If dmarc=fail appears despite dkim=pass and spf=pass, the redirect is causing alignment failure.

To mitigate, avoid using direct transport rules with “Redirect the message to…” for external sources. Instead, implement mail flow rules that add an X-header or copy to a mailbox, or use Microsoft Defender for Office 365 quarantine policies to route messages post-filtering.

Alternatively, enable the new Authenticated Received Chain (ARC) support for M365 to preserve DKIM/SPF validity across internal redirection, though this feature may still be in preview for some tenants.

Document trusted partners with strict DMARC and inform them of potential enforcement-related false positives. Continue monitoring post-adjustment using Threat Explorer and Mailflow Reports.