---
title: Choose a model for your agent (Microsoft Copilot) - Microsoft Copilot Studio | Microsoft Learn
description: Learn when to use Auto, how to compare models for your scenario, and how to change your agent's model in Microsoft Copilot Studio.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-select-agent-model
updated_at: 2026-12-16T01:04:00.0000000Z
platformId: eaa7a7a4-2515-3f32-9a64-870028d9037d
---

# Choose a model for your agent (Microsoft Copilot) - Microsoft Copilot Studio

The model your agent uses affects its reasoning capabilities, response quality, and performance. You can select and change your agent's model from the **Build** tab in the components panel. For most new agents that use the Microsoft Copilot harness, start with **Auto**. You can also choose a specific model to meet your organization's requirements or balance answer quality, response time, and cost.

Note

The harness used to build this agent uses usage-based billing. Using, building, testing, and evaluating agents might consume Copilot Credits. Learn more in [Overview of usage-based billing](billing-credit-overview).

## About model selection

Use **Auto** to let Copilot Studio select a model, or compare specific models against the tasks your users perform most often.

### Let Auto choose a model for your agent

If **Auto** is selected by default, you can start building without choosing a model. Copilot Studio selects the first generally available model on Microsoft's recommended list that your agent can use. As Microsoft updates the list, your agent can use newer models without requiring you to change its settings.

Auto is a good starting point for agents that handle a mix of questions, knowledge searches, and actions. For example, a returns agent might explain a policy, look up an order, and start a return.

Note

Auto respects your organization's provider settings. For example, if your organization doesn't allow Anthropic, Auto skips Claude models.

### Choose a model for your scenario

Choose a specific model if your organization requires a particular provider or your tests show that one model works better for your users. Use these examples to decide which models to compare.

| Category | Tasks to try | Example models |
| --- | --- | --- |
| Powerful | Compare contracts, identify policy exceptions, or summarize findings across long documents. | GPT-6 Astra, Claude Fable models |
| Versatile | Troubleshoot a problem across several systems, research a question, or complete a multistep workflow. | GPT-6.1 Sol, Claude Opus 5.5, Grok 4.6 |
| Efficient | Draft replies, summarize support tickets, translate text, or answer frequently asked questions. | GPT-6 Luna, GPT-6.1 Terra, Claude Sonnet models, Claude Haiku 5.5 |

Run the same conversations with **Auto** and with the model you're considering. Compare task completion, response time, and credit use. For a repeatable comparison, [create a test set (preview)](analytics-agent-evaluation-create).

## Available models

Review [available models](authoring-agent-model-availability#available-models) for providers, release types, and upcoming retirements. If you don't see a model in your environment, see [Troubleshoot model access](authoring-agent-model-availability#troubleshoot-model-access).

### Limitations of experimental and preview models

You can explore and test experimental and preview models, but don't use them for production:

- They might show variability in performance, response quality, latency, or message consumption, and might time out or be unavailable.
- If you publish an agent with an experimental or preview model, and users use the agent, that use is billed at the [established rates](../faq-billing-licensing).

Experimental and preview models are subject to [preview terms](https://go.microsoft.com/fwlink/?linkid=2321468). Microsoft makes these models available before an official release so that you can get early access and [provide feedback](https://powerusers.microsoft.com/t5/Forums/ct-p/pva_forums). If you're building a production-ready agent, see [Copilot Studio overview](../fundamentals-what-is-copilot-studio).

## Change your agent's model

1. Open your agent in Copilot Studio.
2. Select the **Build** tab.
3. In the components panel, select the **Model** list.
4. Select **Auto** or a specific model.
5. Select **Save** to apply the change.

Tip

Before you publish, test the conversations your users rely on most. For example, check that a returns agent finds the correct policy and asks for confirmation before it submits a return.

## Admin controls for AI model selection

Administrators can allow or block makers from adding preview and experimental AI models to agents by using the following settings:

- Administrators can choose to allow or block preview and experimental models in an environment. To use these models, the [Preview and experimental AI models](/en-us/power-platform/admin/settings-features?tabs=new#preview-and-experimental-ai-models-formerly-ai-builder) setting must be turned on for your environment.
- Data processed within a preview or experimental model might be processed and stored outside of your organization's geographical boundaries. To make experimental models available, your environment must have the [Move data across regions](/en-us/power-platform/admin/geographical-availability-copilot?tabs=new#copilots-and-generative-ai-features-that-depend-on-data-movement-across-regions) setting turned on. The tenant administrator manages this environment-level setting in the Power Platform admin center.

### Admin controls and requirements for external models

Admins control whether makers can add external models to agents. To grant access to external models, admins must complete the following actions:

- [Turn on external models](/en-us/power-platform/admin/allow-llm-generative-responses) in Power Platform admin center for the environment or the environment group.
- Allow access to each external model provider in the Microsoft 365 admin center. Learn more in the Microsoft 365 admin center documentation:

    - [Connect to Anthropic LLM](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor)
    - [Connect to Mistral](/en-us/microsoft-365/copilot/connect-mistral-ai-models)
    - [Connect to xAI](/en-us/microsoft-365/copilot/connect-to-ai-models)

Preview models and external models are two different sets that can overlap but aren't the same, and their settings are separate. For example:

- Admins can block external models but allow preview or experimental models. In this case, makers can't use external models but can use preview, experimental, and generally available internal models.
- Admins can block preview or experimental models but allow external models. In this case, makers can't use any preview or experimental models, but can use any generally available external and internal models.

## Related information

- [Prepare your agents for model retirement](prepare-agent-for-model-retirement)
- [Run and validate a model migration](../guidance/manage-agent-model-migration)
- [Model availability in Copilot Studio](authoring-agent-model-availability)
- [Build an agent](build-new-agent)
- [Configure agent details and instructions](authoring-instructions)
- [Agents overview](overview)
- [Share your agent with others](authoring-share-agent)
- [Select a model for an agent (Customer Conversation)](authoring-select-agent-model-customer-conversation)