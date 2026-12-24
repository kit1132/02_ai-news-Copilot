---
title: Model availability in Copilot Studio (Microsoft Copilot) - Microsoft Copilot Studio | Microsoft Learn
description: Learn which AI models are available for Copilot Studio agents that use the Microsoft Copilot harness, including release types, retirement dates, model providers, data processing, and admin settings.
canonicalUrl: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability
updated_at: 2026-12-22T01:04:00.0000000Z
platformId: 20d7d943-3a37-fd6b-f7ba-aefc366008aa
---

# Model availability in Copilot Studio (Microsoft Copilot) - Microsoft Copilot Studio

Note

The harness used to build this agent uses usage-based billing. Using, building, testing, and evaluating agents might consume Copilot Credits. Learn more in [Overview of usage-based billing](billing-credit-overview).

Microsoft Copilot Studio supports AI models from multiple providers, each with different capabilities and availability requirements. If your agent uses the Microsoft Copilot harness, check Available models to see which models you can choose. Your region and your organization's settings affect which models you can use and where your data is processed.

If you receive a retirement notice, find your model's replacement and [test it before the migration date](prepare-agent-for-model-retirement).

## Model release types and availability labels

Release types describe production readiness. Lifecycle and availability labels describe a model's status or conditions for use.

### Release type

| Release type | Description |
| --- | --- |
| Experimental | Used for experimentation, and not intended for production use. Subject to preview terms and limitations on availability and quality. |
| Preview | Might eventually become a generally available model, but currently not intended for production use. Subject to preview terms and limitations on availability and quality. |
| Generally available (GA) | Models without a release tag are generally available. You can use these models for scaled and production use. In most cases, generally available models have no limitations on availability and quality, but some might still have some limitations, like regional availability. |

### Lifecycle and availability labels

| Other label | Meaning |
| --- | --- |
| Retiring soon | Still available, but will retire on a set date. Switch your agent to the replacement model before that date. To see the date and replacement for each model, see Model retirement lifecycle. |
| Retired | You can no longer use the model unless an exception applies. Check your retirement notice to find out whether your agent switches automatically. See Model retirement lifecycle. |
| Early access environment | Only available in early release cycle environments. These environments receive new updates and features first. Learn more in [Early release cycle environments](/en-us/power-platform/admin/early-release). |

## Model lifecycle summary

Find your model by provider, and then check the Model retirement lifecycle section for retirement dates and replacements. Your region and provider settings determine which models you can select.

### Available models

**Available since** indicates when a model became available in Copilot Studio. Availability might vary by region and environment.

#### OpenAI

| Model | Release type | Available since | Lifecycle note |
| --- | --- | --- | --- |
| GPT-6.3 Astra | GA | December 16, 2026 |  |
| GPT-6.2 Astra | GA | November 18, 2026 |  |
| GPT-6 Astra | GA | October 9, 2026 |  |
| GPT-6 Luna | GA | October 9, 2026 |  |
| GPT-6.2 Sol | GA | November 18, 2026 |  |
| GPT-6.1 Sol | GA | October 9, 2026 |  |
| GPT-6 Sol | GA | October 9, 2026 | Retiring February 15, 2027 |
| GPT-6.1 Terra | GA | November 4, 2026 |  |
| GPT-5.6 Terra | GA | October 20, 2026 |  |

#### Anthropic

| Model | Release type | Available since | Lifecycle note |
| --- | --- | --- | --- |
| Claude Fable 5.2 | GA | November 17, 2026 |  |
| Claude Fable 5.1 | GA | September 30, 2026 |  |
| Claude Fable 5 | GA | September 4, 2026 |  |
| Claude Haiku 5.5 | GA | October 15, 2026 |  |
| Claude Opus 5.5 | GA | October 9, 2026 |  |
| Claude Opus 5 | GA | August 7, 2026 | Retiring February 15, 2027 |
| Claude Opus 4.8 | GA | August 7, 2026 | Retiring February 15, 2027 |
| Claude Sonnet 5.5 | GA | October 9, 2026 |  |
| Claude Sonnet 5 | GA | August 7, 2026 | Retiring February 15, 2027 |
| Claude Sonnet 4.6 | GA | August 7, 2026 | Retiring February 1, 2027 |

#### SpaceXAI

| Model | Release type | Available since | Lifecycle note |
| --- | --- | --- | --- |
| Grok 4.6 | GA | October 27, 2026 |  |

#### Mistral

| Model | Release type | Available since | Lifecycle note |
| --- | --- | --- | --- |
| Mistral Large 4 | GA | December 7, 2026 |  |

### Model retirement lifecycle

Find your model's retirement date and replacement under its provider. Check your retirement notice to see whether your agent switches automatically.

#### General model lifecycle guidance

| Lifecycle policy | Standard harness | Microsoft Copilot harness |
| --- | --- | --- |
| Length of time model is available in Copilot Studio | 6 months from GA | 6 months from GA |
| Length of official notice before retirement | 60 days | 60 days |

Note

We aim to keep each model available in Copilot Studio for six months after it becomes generally available. In some cases, a model might need to retire sooner, for example, when the model provider retires it or for security, compliance, legal, or capacity reasons. If that happens, we'll let you know as early as we can and point you to a replacement model.

#### OpenAI retirements

| Model | Lifecycle status | Retirement date | Replacement model |
| --- | --- | --- | --- |
| GPT-6 Sol | Retiring soon | February 15, 2027 | GPT-6.2 Sol |
| GPT-5 Chat | Retired | November 12, 2026 | GPT-6 Luna |
| GPT-5.6 Sol | Retired | November 12, 2026 | GPT-6.1 Sol |
| GPT-5.6 Luna | Retired | November 12, 2026 | GPT-6 Luna |
| GPT-5.5 Chat | Retired | October 31, 2026 | GPT-6 Luna |

Note

GPT-5 Chat retired on November 12, 2026, and agents that used it now run on GPT-6 Luna. Some environments can continue using GPT-5 Chat while you prepare:

- **FedRAMP environments**: GPT-5 Chat will remain available until further notice.
- **Australia, India, Singapore, and the United Kingdom**: GPT-5 Chat will remain available for a limited time in environments where [data movement across regions](/en-us/power-platform/admin/geographical-availability-copilot) is turned off.

To get the most from the upgrade, test your agents with GPT-6 Luna.

#### Anthropic retirements

| Model | Lifecycle status | Retirement date | Replacement model |
| --- | --- | --- | --- |
| Claude Sonnet 4.6 | Retiring soon | February 1, 2027 | Claude Sonnet 5.5 |
| Claude Opus 4.8 | Retiring soon | February 15, 2027 | Claude Opus 5.5 |
| Claude Opus 5 | Retiring soon | February 15, 2027 | Claude Opus 5.5 |
| Claude Sonnet 5 | Retiring soon | February 15, 2027 | Claude Sonnet 5.5 |

#### Mistral retirements

| Model | Lifecycle status | Retirement date | Replacement model |
| --- | --- | --- | --- |
| Mistral Medium 3.5 | Retired | November 30, 2026 | Mistral Large 4 |

## AI model providers and data processing

Copilot Studio supports AI models from OpenAI, Anthropic, SpaceXAI, and Mistral. The models available to you depend on your region, your organization's AI provider settings, and your Power Platform administrator's environment configuration.

### OpenAI models

Either Microsoft or OpenAI can operate GPT models. The OpenAI subprocessor setting controls whether you can use GPT models that OpenAI operates in Copilot Studio.

- **GPT models operated by Microsoft**: The OpenAI subprocessor setting doesn't affect these models.
- **GPT models operated by OpenAI**: You can use these models only when the OpenAI subprocessor setting is turned on.

[![Diagram showing that turning off the OpenAI setting blocks OpenAI-operated GPT models while Microsoft-operated GPT models stay available.](media/authoring-agent-model-availability/openai-subprocessor-setting.png)](media/authoring-agent-model-availability/openai-subprocessor-setting.png#lightbox)

If you turn off the OpenAI subprocessor setting, you can't use GPT models that OpenAI operates, but GPT models that Microsoft operates aren't affected.

### Models from other providers

Provider settings control models from Anthropic, SpaceXAI, and Mistral. Each setting determines whether you can use models from that provider in Copilot Studio. Some provider settings are turned on by default, while an administrator must turn on others. For each provider's setting and default, see Provider settings and terms.

### Provider settings and terms

Providers work as either Microsoft subprocessors or independent processors. Subprocessors, such as OpenAI and Anthropic, are covered by the Microsoft Product Terms, the Microsoft Data Protection Addendum (DPA), and Enterprise Data Protection. Independent processors, such as SpaceXAI and Mistral, operate under their own terms, which an admin must accept before their models are available.

| Provider setting | Models it turns on | On by default | Setup and terms |
| --- | --- | --- | --- |
| AI providers operating as Microsoft subprocessors: OpenAI | GPT models operated by OpenAI. GPT models operated by Microsoft stay available when this setting is off. | Yes | [OpenAI as a subprocessor in Microsoft Online Services](/en-us/copilot/implement/openai-subprocessor) |
| AI providers operating as Microsoft subprocessors: Anthropic | Claude models | Yes, except in the EU/EFTA and the United Kingdom | [Claude models from Anthropic in Microsoft Online Services](/en-us/copilot/implement/connect-to-ai-subprocessor) |
| Anthropic models with data retention | Claude Fable models | No | [Claude models from Anthropic in Microsoft Online Services](/en-us/copilot/implement/connect-to-ai-subprocessor) |
| AI providers operating as independent processors: SpaceXAI | Grok models | No | [Connect to SpaceXAI models](/en-us/copilot/implement/connect-to-ai-models) |
| AI providers operating as independent processors: Mistral AI | Mistral models | No | [Connect to Mistral AI models](/en-us/copilot/implement/connect-mistral-ai-models) |

### How admins make models available

Enabling a provider setting doesn't guarantee access to every model from that provider. Model availability also depends on regional support and environment-level settings managed by your Power Platform administrator.

Admins can turn on a provider's setting for all users or for specific users and groups. Turning on a provider's setting in the Microsoft 365 admin center doesn't automatically make its models available in Copilot Studio. A Power Platform admin must also allow the provider's models in each environment or environment group in the Power Platform admin center. For steps, see [Allow external language models for generative responses](/en-us/power-platform/admin/allow-llm-generative-responses). If a model you need isn't available, contact your admin.

### Where your data is processed

Depending on your region and the model, your data might be processed outside your country or region. In-country processing keeps your data within your country, while in-region processing, such as the EU Data Boundary, keeps it within a broader geographic region.

GPT models operated by OpenAI aren't included in in-country data processing commitments. Admins can use the **Generative AI Features: Move data across regions** setting in the Power Platform admin center to restrict cross-region data movement, but not all models follow this setting. To find it, go to **Manage** &gt; **Environments**, select your environment, and then select **Edit** in the **Generative AI features** card. GPT-5 Chat is currently the only model with in-country capacity, and only in specific countries. It's available only when cross-region data movement is turned off. Learn more in [Move data across regions for Copilots, AI agents, and generative AI features](/en-us/power-platform/admin/geographical-availability-copilot).

### EU Data Boundary

For organizations in the EU/EFTA, GPT models are included in the EU Data Boundary, except as noted in the EU Data Boundary documentation. Claude models are currently processed outside the EU Data Boundary.

## Automatic model selection (Auto)

With **Auto**, Copilot Studio selects a model your agent can use from a list of recommended models. To compare Auto with a specific model, see [Choose a model for your scenario](authoring-select-agent-model#choose-a-model-for-your-scenario).

## Limitations of experimental and preview models

Experimental and preview models are intended for evaluation and testing, not production use. They might vary in response quality, latency, performance, and message consumption. They might time out or become unavailable. These models are subject to [preview terms](https://go.microsoft.com/fwlink/?linkid=2321468).

If you publish an agent that uses an experimental or preview model, usage is billed at the applicable established rates. Review current [billing guidance before publication](billing-credit-overview).

Important

Don't use models labeled *Experimental* or *Preview* for production workloads. Such models might be subject to limited capacity, slowdowns, timeouts, or future availability changes.

## Troubleshoot model access

If a model you want to use isn't available, your admin might need to turn it on:

- **Microsoft 365 admin center**: An admin must allow the model's provider. For example, Claude models require the Anthropic provider setting, and Grok and Mistral models require the admin to accept the provider's terms. Learn more in Provider settings and terms.
- **Power Platform admin center**: Some preview and experimental models require an admin to turn on the [Preview and experimental AI models](/en-us/power-platform/admin/settings-features?tabs=new#preview-and-experimental-ai-models-formerly-ai-builder) setting for your environment.

For help, contact your admin.

## Related information

- [Select an agent model](authoring-select-agent-model)
- [Preview terms](https://go.microsoft.com/fwlink/?linkid=2321468)
- [Early release cycle environments](/en-us/power-platform/admin/early-release)
- [Preview and experimental AI models](/en-us/power-platform/admin/settings-features)
- [Geographical availability and data movement](/en-us/power-platform/admin/geographical-availability-copilot)
- [Billing and credits](billing-credit-overview)