---
title: Enforcement policy for agents consuming Copilot Credits - Microsoft Copilot Studio | Microsoft Learn
description: This article describes the enforcement policy and behavior for agents consuming Copilot Credits.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/enforcement-policy-credits
updated_at: 2026-11-24T19:06:00.0000000Z
platformId: 8467a612-6a1a-6e00-e482-b3fe3461379c
---

# Enforcement policy for agents consuming Copilot Credits - Microsoft Copilot Studio

Experiences that require Copilot Credits stop working when the environment has no Copilot Credits available. This condition occurs when the allocation is used up and the experience can't continue through the tenant's available capacity or a pay-as-you-go billing plan. This limitation includes:

- **End users**: Agents stop responding to requests.
- **Makers**: You can't use natural language to author solutions, preview and test agents, or generate and create agent evaluations.

Both makers and end users receive the following message: "You need credits to continue. This environment doesn't have credits available right now. Credits power the AI creation experience and some agent and workflow orchestrators when they run."

When consumption exceeds available capacity, the environment is in overage. Microsoft allows some level of overage consumption, similar to a grace period, to avoid blocking business processes.

If your environment has no more capacity, you have the following options:

- Reallocate existing capacity from the organization (tenant) or environment level.
- Purchase more capacity and make it available to your environment.
- Set up a consumptive meter or pay-as-you-go meter to handle the overage.

For more information about Copilot Credits, refer to the [Copilot Credit Guide](https://go.microsoft.com/fwlink/?linkid=2368800).

Learn more about [managing Copilot Studio Credits and capacity in the Power Platform admin center](/en-us/power-platform/admin/manage-copilot-studio-messages-capacity). Find guidance on [governing Copilot Credit consumption for agents powered by the Microsoft Copilot harness](../guidance/govern-credit-consumption).