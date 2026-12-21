---
title: Purchase and manage Copilot Credits in usage-based billing - Microsoft Copilot Studio | Microsoft Learn
description: This article describes how to manage and buy Copilot Credits in usage-based billing.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-manage-buy-credits
updated_at: 2026-12-05T01:03:00.0000000Z
platformId: 563f9e70-5eb3-9073-101f-44f68db64a96
---

# Purchase and manage Copilot Credits in usage-based billing - Microsoft Copilot Studio

This article describes how to manage and buy Copilot Credits.

## How to purchase Copilot Credits

The following sections describe the different ways you can purchase Copilot Credits. A Copilot Studio administrator in the Power Platform admin center allocates and manages Copilot Credits. If you need credits assigned to your environment, contact your administrator. Learn more in [Manage Copilot Credits and capacity for Copilot Studio](/en-us/power-platform/admin/manage-copilot-studio-copilot-credits-capacity).

To learn more about Copilot Credits, consult the [Copilot Credits Guide](https://go.microsoft.com/fwlink/?linkid=2368800). Estimate your agent's credit consumption by using the [Copilot Studio agent-use estimator](https://microsoft.github.io/copilot-studio-estimator/).

### Copilot Studio pay-as-you-go

[Pay-as-you-go](/en-us/power-platform/admin/pay-as-you-go-overview) is a way to pay for Copilot Studio by using an Azure subscription. This payment method helps you get started building agents without any license commitment or upfront purchasing. By using the pay-as-you-go meter, at the end of each month, your organization pays only for the actual number of Copilot Credits its agents use during the month.

In the Power Platform admin center, you can link environments to an Azure subscription by using a billing policy. Create a [billing policy associated with your Azure subscription](/en-us/power-platform/admin/pay-as-you-go-set-up) in Power Platform admin center.

Linking an environment to an Azure subscription turns on billing through Azure meters. Any app usage or Dataverse and Power Platform usage that exceeds the included amounts is billed to the Azure subscription.

You can unlink your environment from the Azure subscription at any time. After you unlink the environment, usage isn't billed.

Learn more in [Set up pay-as-you-go](/en-us/power-platform/admin/pay-as-you-go-set-up).

### Copilot Credits prepurchase plan

The Copilot Credits prepurchase plan is a one-year, prepaid option for Copilot Credits. A pool of Copilot Credit Commit Units (CCCUs) is usable across Microsoft eligible products. You can purchase this option in the Azure portal. You need to create a [billing policy associated with your Azure subscription](/en-us/power-platform/admin/pay-as-you-go-set-up) in the Power Platform admin center.

## How to manage Copilot Credits

You manage Copilot Credits in the [Power Platform admin center](/en-us/power-platform/admin/manage-copilot-studio-messages-capacity). Learn more in [Manage costs for agents powered by the Microsoft Copilot harness](/en-us/power-platform/admin/manage-copilot-studio-copilot-credits-capacity) and [Govern Copilot Credit consumption for agents powered by the Microsoft Copilot harness](../guidance/govern-credit-consumption).