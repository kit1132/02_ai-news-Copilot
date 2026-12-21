---
title: Harnesses in Copilot Studio - Microsoft Copilot Studio | Microsoft Learn
description: Learn what an agent harness is in Microsoft Copilot Studio, how it shapes what you build, and how the Microsoft Copilot, standard, and Customer Conversation harnesses differ.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview
updated_at: 2026-11-27T19:03:00.0000000Z
platformId: 98db7314-035b-548e-b239-ffee428e7607
---

# Harnesses in Copilot Studio - Microsoft Copilot Studio

Whatever you build in Microsoft Copilot Studio, a harness powers it behind the scenes. You design your agent or workflow, while the model you select supplies the reasoning and generation. The harness is a *runtime* that exists between the two: it determines when to call the model, what components to send it, interprets what comes back, and calls the right tools.

Note

This article applies to multiple [harnesses](harnesses-overview). The harness you use affects the billing, features, and capabilities of what you build.

## What runs on a harness

Everything you build in Copilot Studio runs on a harness:

- The **Microsoft Copilot harness** powers agents and workflows built for reasoning-heavy, multi-step work.
- The **Customer Conversation harness** powers agents that answer questions and resolve issues for customers over voice and chat.
- The **standard harness** powers rule-based agents and agent flows.

The rest of this article focuses on how the three harnesses differ so you can choose the right one for what you're building.

## Why the harness matters

The harness you build on affects several things you care about as a builder:

- **How your work gets done.** Some harnesses follow the rules, branches, and steps you define in an agent or workflow. Others can take a goal, break it into steps, and adjust as they go.
- **How much work you can automate end to end.** A more capable harness can handle longer, multistep business processes across tools, files, and intermediate decisions, and recover when something doesn't go as planned.
- **What experiences you can build out of the box.** Capabilities like creating and editing files, using skills, remembering context, and orchestrating tool calls depend on the harness.
- **How your usage is billed.** Different harnesses use different pricing. Learn more in [Usage-based billing](agents-experience/billing-credit-overview) and [Licensing for agents powered by the standard harness](billing-licensing).

## Microsoft Copilot harness

The Microsoft Copilot harness is the most capable option, built for reasoning-heavy agents and workflows that need to complete complex business processes. Instead of following only a fixed script, it can take a goal, break it into steps, call the right tools across connectors, knowledge, MCP, and [connected agents](authoring-add-other-agents), and adjust when a step fails or a request changes. It natively creates and edits Word, Excel, PowerPoint, and PDF files, supports [skills](agents-experience/skills-overview) and [memory](agents-experience/memory-overview), and runs each task in a secure sandbox governed by Copilot Studio. Agents and workflows on this harness use Copilot Credits. It's the best fit for scenarios such as an accounts payable process, where an agent or workflow reads invoices, matches them to purchase orders, and routes exceptions for approval.

## Customer Conversation harness

The Customer Conversation harness is best when your agent needs predictable responses for defined topics while still providing a fluid, natural-language conversation over voice or chat. It uses a multi-agent architecture with specialized sub-agents that can each have their own escalation path to reach human representatives, like in contact centers or customer service. The harness can call tools across connectors, knowledge, MCP, and connected agents, and it supports skills and memory. Use it when you want to publish an agent on a website so customers can chat with it, or assign it a phone number so customers can call it. If the agent can't resolve a customer's question or issue, it can route the conversation to a human representative through the appropriate escalation path. Agents on this harness use [Copilot Credits](agents-experience/billing-credit-overview). Learn more in [Agents powered by the Customer Conversation harness overview](agents-experience/overview-customer-conversation).

## Standard harness

The standard harness is a dependable option for rule-based agents and structured, repeatable workflows or conversations, where you want predictable behavior for well-understood requests. You define the topics, prompts, and paths so the experience responds consistently, and it can draw on your existing prompt library and enterprise knowledge. It's a good fit for scenarios such as an internal help-desk experience that answers common questions and routes simple requests through a workflow.

Learn more in [Access standard agents and agent flows](agents-experience/switch-experiences).

## Compare harnesses

Choose the harness based on what you're building:

- **Microsoft Copilot harness** when your agent needs to reason through longer tasks, work across several tools, handle files, or automate a real business process end to end.
- **Customer Conversation harness** when your agent needs to answer questions and resolve issues for your customers over voice and chat, with the option to escalate to a human representative.
- **Standard harness** when your scenario is well-defined and rule-based, and you want consistent, predictable answers.

| Considerations | Microsoft Copilot harness | Customer Conversation harness | Standard harness |
| --- | --- | --- | --- |
| **Best for** | Complex, multi-step business processes | Customer-facing, contact-center-style scenarios over voice and chat | Rule-based agents and structured conversations |
| **How it works** | Reasons through a goal on its own, step by step | Multi-agent architecture that can escalate to a human representative | Follows the topics and rules you define |
| **Recovers from problems** | Retries and finds alternative paths automatically | Escalates to a human representative through a defined path | Follows the paths you built |
| **Works with files** | Creates, edits, and reasons over Word, Excel, PowerPoint, and PDF files | Not a focus | Not a focus |
| **Skills and memory** | Yes | Yes | Not a focus |
| **Publishing** | Internal teams or external customers | Website chat or a phone number | Internal teams or external customers |
| **Billing** | [Overview of billing for agents powered by the Microsoft Copilot harness](agents-experience/billing-credit-overview) | [Copilot Credits](agents-experience/billing-credit-overview) (usage-based) | Described in [Licensing for agents powered by the standard harness](billing-licensing) |

## Related information

- [Agents overview](agents-overview)
- [Workflows overview](workflows-experience/flows-overview)
- [Agents powered by the Customer Conversation harness overview](agents-experience/overview-customer-conversation)
- [Microsoft Copilot Plugin Catalog](https://aka.ms/plugins)
- [Copilot Studio licensing](billing-licensing)
- [Usage-based billing](agents-experience/billing-credit-overview)
- [Compare Copilot Studio agent harnesses](guidance/choose-harness)