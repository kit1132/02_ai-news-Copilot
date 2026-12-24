---
title: Standard harness licensing - Microsoft Copilot Studio | Microsoft Learn
description: Overview of licensing and billing for Microsoft Copilot Studio agents and agent flows powered by the standard harness.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing
updated_at: 2026-12-14T19:04:00.0000000Z
platformId: d4022383-577b-6d07-0773-89fa624ae023
---

# Standard harness licensing - Microsoft Copilot Studio

Note

This article describes features used in agents or agent flows powered by the [standard harness](harnesses-overview#standard-harness).

Important

This article includes information about *Azure Bot Service skills*, a code-based way to extend the capabilities of an agent in the standard harness. Azure Bot Service skills are different from:

- *Agent skills*, instruction-based skills that you add to agents powered by the Microsoft Copilot or Customer Conversation harness. Learn more in [Skills overview for agents](agents-experience/skills-overview).
- *Plugin skills*, a capability that a Microsoft Copilot plugin can include. Learn more in [Skills as plugin capabilities](/en-us/microsoft-365/copilot/extensibility/plugin-type-skills).

This article covers licensing details for agents powered by the standard harness.

Important

- For the most complete and up-to-date Copilot Studio licensing and billing information, refer to the [Microsoft Copilot Studio Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2320995).
- For the most complete and up-to-date Copilot Credits licensing and billing information, refer to the [Copilot Credits Guide](https://go.microsoft.com/fwlink/?linkid=2368800).
- Forecast your [agent's Copilot Credits](agent-usage-estimator) volume using the [Microsoft Copilot Studio agent usage estimator](https://microsoft.github.io/copilot-studio-estimator/). Create estimates and potential consumption impacts by selecting from agent type, traffic, orchestration, knowledge, and tools.

If you already have a Copilot Studio user license, see [Assign licenses and manage access to Copilot Studio](requirements-licensing).

Copilot Studio is [available in the US Government Community Cloud (GCC) plan](requirements-licensing-gcc).

Copilot Credits are the common currency across Copilot Studio capabilities. You can get them through pay-as-you-go meters, prepurchase plans, and Copilot Credit prepaid pack subscriptions.

Important

Starting on September 1, 2025, the common currency for agents changed from *messages* to *Copilot Credits*. There's no change in the quantity per prepaid pack or to the pay-as-you-go rate.

## Get started in Copilot Studio

To use Copilot Studio, you need one of the following configurations:

- Copilot Studio user license (free). The admin assigns this license to the maker in the [Microsoft Admin Center](https://admin.microsoft.com/#/users). Learn more in [Assign licenses and manage access to Copilot Studio](requirements-licensing).

    Note

    You need a Copilot Studio tenant [prepaid Copilot Credit pack subscription](requirements-licensing#buy-a-tenant-license) before you can get this user license.
- **Copilot Studio pay-as-you-go users** tenant setting in Power Platform admin center.

    - Create the [security group in Azure portal/Entra](/en-us/azure/virtual-network/manage-network-security-group?tabs=network-security-group-portal) and assign users to the group.
    - In [Power Platform admin center](/en-us/power-platform/admin/tenant-settings), assign the security group to the **Copilot Studio pay-as-you-go users** setting.
- Microsoft 365 Copilot license
- Copilot Studio [trial license](requirements-licensing-subscriptions).

Note

The **Copilot Studio pay-as-you-go users** setting grants access for applicable pay-as-you-go scenarios. It doesn't revoke access provided by another license. To block a user from authoring in Copilot Studio, remove the user from the configured security group and remove any Copilot Studio per-user, trial, and Microsoft 365 Copilot licenses. Learn more in [Users outside the Copilot Studio authors security group can access Copilot Studio](/en-us/troubleshoot/power-platform/copilot-studio/licensing/authors-access).

## Get access to Copilot Studio

The following sections describe the different ways you can use Copilot Studio, based on how you license Copilot Studio and purchase Copilot Credits.

### Copilot Studio prepaid Copilot Credits subscription

The standalone Copilot Studio subscription lets you build agents on any supported channel and connect to any data using premium connectors.

[Get a standalone Copilot Studio subscription](requirements-licensing#buy-a-tenant-license) from the Microsoft 365 admin center. Learn more in [Assign licenses and manage access to Copilot Studio](requirements-licensing).

### Copilot Studio pay-as-you-go

Use [pay-as-you-go](/en-us/power-platform/admin/pay-as-you-go-overview) to pay for Copilot Studio through an Azure subscription. This payment method helps you get started building agents without any license commitment or upfront purchasing. By using the pay-as-you-go meter, at the end of each month, your organization pays only for the actual number of Copilot Credits its agents use during the month.

In the Power Platform admin center, you can link environments to an Azure subscription by using a billing policy. Create a [billing policy associated with your Azure subscription](/en-us/power-platform/admin/pay-as-you-go-set-up) in Power Platform admin center.

Linking an environment to an Azure subscription turns on billing through Azure meters. Any app usage or Dataverse and Power Platform usage that exceeds the included amounts is billed to the Azure subscription.

You can unlink your environment from the Azure subscription at any time. After you unlink the environment, usage isn't billed.

Note

For instructions on how to set up your pay-as-you-go consumptive meter, see [Set up pay-as-you-go](/en-us/power-platform/admin/pay-as-you-go-set-up?tabs=classic).

### Copilot Credits prepurchase plan

This plan is a one-year, prepaid option for Copilot Credits. A pool of Copilot Credit Commit Units (CCCUs) is usable across Microsoft eligible products. You can purchase this option in the Azure portal. You need to create a [billing policy associated with your Azure subscription](/en-us/power-platform/admin/pay-as-you-go-set-up) in Power Platform admin center.

### Microsoft Copilot

A Microsoft 365 Copilot license lets you use Copilot Studio to build agents for the [Microsoft Copilot harness](harnesses-overview#microsoft-copilot-harness).

### Copilot Studio trial license

The [trial license](requirements-licensing-subscriptions) lets you sign up for Copilot Studio as an individual.

Admins can [assign the trial licenses in the Microsoft Admin Center](requirements-licensing#assign-licenses-to-users) and [block the ability to sign up](admin-block-viral-signups).

Note

The trial license gives you access to Copilot Studio to create agents. You can test your agents using the test chat panel. However, you can't publish the agent.

## Billed Copilot Credits

Copilot Credits measure the time and effort your agent needs to retrieve information, respond to prompts, and use any actions or custom Azure Bot Service skills. The number of [Copilot Credits counted for each response or action](requirements-messages-management#copilot-credits-billing-rates) depends on the complexity of the task the agent completes.

## Capacity enforcement

Copilot Studio enforces purchased capacity monthly, and unused Copilot Credit don't carry over to the next month. If you exceed your purchased capacity, adjust your quantity per standard Microsoft terms to stay in compliance. Monitoring, reporting, and alerting help you manage Copilot Studio capacity. If your usage exceeds your purchased capacity, [technical enforcement applies](requirements-messages-management#overage-enforcement) and can result in service denial.

## Billing for Microsoft 365 Copilot license holders

If you have a Microsoft 365 Copilot license, using agents in Copilot Chat, Microsoft Teams, or SharePoint for *classic answers*, *generative answers*, or *Microsoft Graph tenant grounding* isn't charged when the agent runs with your authenticated identity. This usage can appear as non-billed credits in consumption reports, and it isn't billed to a pay-as-you-go meter. Footnote 1 of the [Copilot Credits billing rates](requirements-messages-management#copilot-credits-billing-rates) table provides more details about this rule, including how it applies to agent flows.

A Microsoft 365 Copilot license includes these features and capabilities:

- Microsoft Copilot Chat, including Pages
- Copilot in Microsoft 365 apps, including Teams
- SharePoint agents
- Agent capabilities in Copilot Studio when used in Microsoft Copilot, Teams, or SharePoint
- Copilot Analytics (Microsoft Copilot Dashboard, customizable prebuilt business impact reports, and advanced analytics from Viva Insights)
- SharePoint Advanced Management