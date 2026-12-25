---
title: Choose a model for Copilot Cowork | Microsoft Learn
description: Pick the right model for your task in Microsoft Copilot Cowork.
canonicalUrl: https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
updated_at: 2026-12-25T01:03:00.0000000Z
platformId: b02bb786-f406-8de4-eb5a-bd3f839db04e
---

# Choose a model for Copilot Cowork

Copilot Cowork includes many models so you can match the model to the work. Most of the time, leave the picker on **Auto** so Cowork can choose the model for your task.

**For admins**: You can disable models, including [Anthropic models](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor#disable-connection-to-anthropics-models), for your organization in the Microsoft 365 admin center under **Copilot** &gt; **Settings**. When users select **Auto**, Cowork chooses from the remaining available models.

## Where you pick a model

The default selection is **Auto**. The available model list reflects the models that your organization makes available to you.

When you choose a model, Cowork keeps that selection on the device you're using until you change it. If you switch back to **Auto**, Cowork returns to the default model selection behavior, which includes surfacing your most recent models at the top.

## When to use Auto

Use **Auto** for most work. You don't need to choose a model before every request.

When you start a new conversation with **Auto** selected, Cowork reviews your first message to understand what kind of request it is and how much work it needs. Requests can range from a quick question or an email draft to a search, an analysis, a scheduling request, a file task, or a coding task. Cowork then picks a suitable model from the models enabled by your organization. Later messages in the same conversation continue on that model, unless the model stops being available.

To check which model Cowork picked, look at the model badge on the response. If you choose a specific model instead of **Auto**, Cowork uses your choice.

Note

In some regions and for scheduled tasks, **Auto** uses the default model instead of picking one based on your request.

## Available models

Select your model from the **Model** dropdown menu in the conversation box. The options can include the following models and model modes. If a newer model isn't available to you, the list shows the previous model from the same family.

| Model | Description | Notes |
| --- | --- | --- |
| **Auto** | Best model for the task. | The default. Includes a **Fast** option for quicker responses. Cowork picks a model based on the type and complexity of your request, from the models enabled by your organization. Learn more in When to use Auto. |
| **GPT 6.2 Sol** | Intelligent and efficient for hard work. | Hosted by Microsoft. Tenants that turn off OpenAI as a subprocessor can still use it. Includes a **Fast** option for quicker responses, which is provided by OpenAI as a subprocessor. More information: [OpenAI as a subprocessor in Microsoft Online Services](/en-us/microsoft-365/copilot/openai-subprocessor) |
| **GPT 6.2 Astra** | Latest model for tough problems. | Provided by OpenAI as a subprocessor. More information: [OpenAI as a subprocessor in Microsoft Online Services](/en-us/microsoft-365/copilot/openai-subprocessor) |
| **Claude Opus 5.6** | For complex, high stakes work. | Includes a **Fast** option for quicker responses. Might require data retention. Learn more in Data retention. Not hosted in the EU. Available in [Anthropic-supported regions](cowork-faq#does-cowork-connect-to-external-models-for-processing). More information: [Anthropic subprocessor](cowork-faq#does-cowork-connect-to-external-models-for-processing) |
| **Claude Opus 5.5** | For complex, high stakes work. | Includes a **Fast** option for quicker responses. Available in [Anthropic-supported regions](cowork-faq#does-cowork-connect-to-external-models-for-processing). More information: [Anthropic subprocessor](cowork-faq#does-cowork-connect-to-external-models-for-processing) |
| **Claude Sonnet 5.6** | Efficient for everyday tasks. | Use when you want a shorter response cycle for common tasks. Not hosted in the EU. Available in [Anthropic-supported regions](cowork-faq#does-cowork-connect-to-external-models-for-processing). More information: [Anthropic subprocessor](cowork-faq#does-cowork-connect-to-external-models-for-processing) |
| **Claude Sonnet 5.5** | Efficient for everyday tasks. | Use when you want a shorter response cycle for common tasks. Available in [Anthropic-supported regions](cowork-faq#does-cowork-connect-to-external-models-for-processing). More information: [Anthropic subprocessor](cowork-faq#does-cowork-connect-to-external-models-for-processing) |
| **Claude Fable 5.2** | Most advanced model for ambitious projects. | Includes a **Fast** option for quicker responses. Might require data retention. Learn more in Data retention. Not hosted in the EU. More information: [Anthropic subprocessor](cowork-faq#does-cowork-connect-to-external-models-for-processing) |
| **Grok 4.7** | Strong on long documents, coding, and multi-step tasks. | Provided by xAI as an independent processor. More information: [Connect to SpaceXAI models (as an independent processor)](/en-us/microsoft-365/copilot/connect-to-ai-models) |
| **Mistral Large 4** | Useful for straightforward requests. | This model is never included in **Auto**. It's provided by Mistral as an independent processor. More information: [Use the Mistral AI Large model in Microsoft Online Services (Copilot Cowork)](https://go.microsoft.com/fwlink/?LinkId=2393119) |

Note

- Model availability might vary based on tenant configuration. For users in the European Union (EU), Cowork processes prompts and responses within the [EU Data Boundary](/en-us/microsoft-365/enterprise/m365-dr-eu-data-boundary?view=o365-worldwide&amp;preserve-view=true) for models hosted by Microsoft, OpenAI, and Anthropic, unless your organization allows [flex routing](/en-us/microsoft-365/copilot/copilot-flex-routing) or selects **Models hosted within and outside the EU** for Claude models.
- Some Claude models aren't hosted in the EU, and the table marks them. Cowork processes prompts and responses for these models outside the EU Data Boundary.
- In Government Community Cloud (GCC), GPT 6.2 Sol is available and hosted in Azure Government. Anthropic models aren't available in GCC. Learn more in [Cowork capabilities in GCC](cowork-government#cowork-capabilities-in-gcc).
- **For admins**: If you select **Models hosted within the EU** for Claude models, Cowork applies the setting only to users it serves from Europe. Those users can select only the Claude models that are hosted in the EU. Other users keep the Claude models that your organization makes available to them. To decide where to serve a user, Cowork uses the location set on the user's account, such as the country or region, or your organization's country or region if the account doesn't have one. Cowork doesn't use the user's physical location. Learn more in [Choose which Claude models are available (for eligible EU Data Boundary customers)](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor#choose-which-claude-models-are-available-for-eligible-eu-data-boundary-customers).

## How model choice affects responses

Changing the model can affect response speed, response depth, and output style. Some models are optimized for faster drafting, while others spend more time on reasoning and review.

Cowork shows a model badge in the conversation so you can learn which model produced a response.

## Set the reasoning effort level to balance quality, speed, and cost

Not every task needs the same level of power. Reasoning effort levels give you more control over how Cowork balances quality, speed, and cost. The level you select persists across future Cowork tasks until you change it.

**Medium** is the default, which gives you a strong balance for everyday work. The default can vary across models to meet the Cowork quality bar. Select **Light** for lighter tasks. Select **High** or **Extra High** when you need deeper analysis, more complex reasoning, or a more thorough response. You can also select **Max** for your hardest work.

Reasoning effort level options are in the dropdown menu next to the model picker in the conversation box. They're available in Copilot Cowork for web, Windows, and macOS.

Note

- Higher reasoning effort is more thorough, but is slower and uses more credits. Usage is based on factors such as model choice, context volume, orchestration, and tools used.

If you change the reasoning effort level, it persists until you change it again. If you change it and later decide to use the auto-assigned reasoning effort level, ensure that you turn on the **Auto adjust effort** toggle.

- When the **Auto adjust effort** toggle is on, Cowork selects the reasoning effort level for the selected model. The model name appears in the conversation box and you don't have the option to change the effort level.
- If the **Auto adjust effort** toggle is off, you can choose your own reasoning effort level. The model name appears in the conversation box with the effort level you chose next to it.

## Open source and open weight models

Model origin and involvement in the open source community can be important criteria for customers. Your choice of models in Copilot Cowork now includes open source and open weight models, with Mistral Large 4 being the first available. These models aren't part of the logic that powers **Auto** model selection, so the choice is always yours. As with any model, your choice affects response speed, response depth, and output style.

## Data retention

Some Claude models might require data retention, and the models table marks them. When a model requires data retention, Anthropic retains your prompts and responses for that model. An admin must opt in before users can select the model, and Cowork shows a banner while the model is selected. Learn more in [Opt-in to allow use of Anthropic models with Data Retention](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor#opt-in-to-allow-use-of-anthropic-models-with-data-retention).

These models without data retention might not be available to all customers. If Cowork doesn't show the banner while the model is selected, the model doesn't require data retention for your organization.

For worldwide Anthropic use, learn about data retention in [Anthropic models in Microsoft Online Services](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor). This integration isn't available in government clouds.

## Models hosted by Microsoft

We might deploy other AI models for Microsoft Copilot to use that are hosted and operated by Microsoft. These models are governed by the same contractual and data protection commitments already in place, including that no data leaves Microsoft. Learn more about models that can be used by Copilot in [Understanding AI functionality and models in Microsoft Online Services](/en-us/microsoft-365/copilot/ai-models-overview).

## Related information

- [How access to Copilot Cowork is determined](cowork-access)
- [Use Cowork](use-cowork)
- [Manage Cowork for your organization](cowork-admin-governance)
- [Anthropic models in Microsoft Online Services](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor)
- [Manage preview AI models in Microsoft Online Services](/en-us/microsoft-365/copilot/manage-preview-ai-models)
- [Responsible AI FAQ for Cowork](/en-us/microsoft-365/copilot/responsible-ai/cowork-responsible-ai-faq)