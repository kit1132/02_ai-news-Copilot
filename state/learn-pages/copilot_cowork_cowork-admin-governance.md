---
title: Manage Copilot Cowork for your organization | Microsoft Learn
description: Learn how to manage Microsoft Copilot Cowork for your organization.
canonicalUrl: https://learn.microsoft.com/en-us/copilot/cowork/cowork-admin-governance
updated_at: 2026-12-18T19:11:00.0000000Z
platformId: e77b8bee-b751-fb20-c4ba-b4ac966d0958
---

# Manage Copilot Cowork for your organization

Learn how to manage plugins, models, browser use, security and compliance, and usage-based billing in Copilot Cowork.

Important

This article describes worldwide administration. Learn about government tenant enablement, feature differences, and feedback restrictions in [Use Copilot Cowork in Government Community Cloud (GCC)](cowork-government). Don't use the worldwide spending policy or migration procedures in this article as government setup instructions.

Note

Cowork is now an *agentic system* (different from an *agent*). You can access it in the Microsoft 365 admin center by selecting **Agents** &gt; **All Agents**, and then selecting **Cowork** from the dropdown menu to the right.

## Allow access to Cowork

To allow users to access Cowork, admins must enable usage-based billing. Learn how to set up and enable usage-based billing in [Managing AI experiences enabled by usage-based billing](/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-credits).

Important

- A spending policy is an access control, not only a budget. Users in the scope of a spending policy that selects Cowork can use Cowork. To remove access for a user, remove them from every spending policy that includes Cowork. A low credit limit doesn't block access. Learn how access is determined across policies, discovery, and model settings in [How access to Copilot Cowork is determined](cowork-access).
- The agent-based access control from the Frontier and Preview versions is deprecated for access control. Copilot Cowork is generally available and is no longer managed by selecting **All Agents** &gt; **Cowork** in the Microsoft 365 admin center. The **Cowork** agent entry is still visible under **Agents** &gt; **All Agents**, but any configuration on it has no effect on who can use Cowork. Access is granted only through a spending policy that selects Cowork.

Learn about Copilot admin settings in [Microsoft Copilot app features that admins can control](/en-us/microsoft-365/copilot/microsoft-365-copilot-app-admin-settings).

### Migrate from Frontier or preview access control

If you managed Cowork access during the Frontier or preview program, the control you used has changed.

- **What the agent control used to do**: In the preview version, you allowed or blocked users by configuring the **Cowork** agent entry under **All Agents** in the Microsoft 365 admin center.
- **What replaced it**: At general availability, access is granted by the presence of a spending policy that includes the user and selects Cowork as a service. The agent entry no longer controls access.
- **How to re-express a previous allow list as a spending policy**:

    1. Put the users from your previous allow list into a security group in Microsoft Entra ID.
    2. In the Microsoft 365 admin center, go to **Copilot** &gt; **Cost Management** &gt; **Configuration** and select **+ Add spending policy**.
    3. On the **Scope user and group** step, choose **Specific groups** and select the security group.
    4. On the **Select agents and services** step, select **Cowork**.
    5. Set limits, choose a billing method, and create the policy.

    Users in the group's scope then have access to Cowork, and users outside every Cowork-selecting policy don't. Get the policy authoring steps in [Managing AI experiences enabled by usage-based billing](/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-credits).

## Make Cowork discoverable to end users

IT admins can control Cowork's discoverability for end users. Learn more in [Discovery setting for AI experiences enabled by usage-based billing](/en-us/microsoft-365/copilot/discovery-setting-ai-experiences).

If an admin makes Cowork discoverable to end users but doesn't enable usage-based billing, end users can request to access Cowork directly in the app. Admins need to review and approve requests based on policy, cost, and compliance.

## Manage plugins

Cowork supports plugins from the Microsoft 365 App Store that add skills and connectors to extend what Cowork can do. As an admin, you control which plugins are available, how they're deployed, and who can use them.

Get the admin guide on plugin deployment, availability controls, connector authentication, and monitoring in [Manage plugins for Cowork](cowork-manage-plugins) and [Manage plugins, skills, and MCP servers](/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers).

Learn more in the [Plugins hub](/en-us/plugins/).

## Manage models

Cowork ships with several models, which are described in [Choose a model for Copilot Cowork](cowork-models).

An admin can disable models, including [Anthropic models](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor#disable-connection-to-anthropics-models), for their organization in the Microsoft 365 admin center under **Copilot** &gt; **Settings**. When users select **Auto**, Cowork chooses from the remaining available models. Learn more about managing models and data retention in [Anthropic models in Microsoft Online Services](/en-us/microsoft-365/copilot/connect-to-ai-subprocessor).

### Model availability versus access

Model settings control which models a user sees, not whether the user can use Cowork. The two are separate concerns:

- Turning off the Anthropic model family is a model control and has no effect on whether a user can access Cowork. Access is granted by a spending policy that selects Cowork. Learn more in [How access to Copilot Cowork is determined](cowork-access).
- The Anthropic enablement setting can be scoped to sets of users or groups.
- When the Anthropic family is off, users with Cowork access keep working with the non-Anthropic models your organization allows, such as the GPT models. **Auto** continues to select from the remaining available models, so users aren't blocked from Cowork by this setting.

Get the current list of models and model providers in [Choose a model for Copilot Cowork](cowork-models).

## Browser use

Cowork can complete web tasks for users in Microsoft Edge on their device, using their existing sign-ins and your organization's policies. Because the browser tab runs on the user's machine, browser tasks inherit the same conditional access, DLP, and tenant browsing policies you already apply to your users.

As an admin, you control:

- **Whether browser use is available to users**: Enable tenant browser permission in the Microsoft 365 admin center and scope it to all users or specific users and groups. This permission doesn't replace Cowork access controls.
- **Whether users can change the Edge preference**: Use `CopilotCoworkToolActionsEnabled` to allow or block browser actions in the user's Edge profile.
- **Which sites Cowork can interact with**: Use `CopilotBrowserUseAllowList` and `CopilotBrowserUseBlockList`, supported from Edge 158, to restrict browser actions. Cowork also respects existing browser and network restrictions.
- **Audit visibility**: Each browser task Cowork starts on behalf of a user is recorded in the unified audit log alongside other Cowork activity.

Learn about tenant scoping, Edge policy states, and site-list configuration in [Manage local browser use](cowork-manage-local-browser).

Learn about the *end-user* experience in [Use the local browser with Cowork](cowork-local-browser).

## Usage-based billing

Cowork uses a usage-based billing model. Activities such as model responses, tool and skill calls, image generation, and browser tasks count toward your organization's consumption. Admins see usage in the Microsoft 365 admin center and can set per-user or per-group limits. Learn more about usage-based billing in [Microsoft 365 pay-as-you-go services](https://go.microsoft.com/fwlink/?LinkId=2368212).

Learn more about usage-based billing in the following articles:

- [Copilot Credits Guide](https://aka.ms/CopilotCredits/LicensingGuide)
- [Managing AI experiences enabled by usage-based billing](https://go.microsoft.com/fwlink/?LinkId=2368211)
- Estimate costs in the [Copilot Credit Estimator](https://aka.ms/CustomerCoworkEstimator)
- Gain visibility into how users engage with Cowork in the [Copilot Cowork usage](/en-us/microsoft-365/admin/activity-reports/cowork-usage-report) dashboard
- Understand how Cowork is being used and where it provides value by using the [Value tab](/en-us/microsoft-365/admin/activity-reports/cowork-usage-report#value-tab)
- How to use the Consumption Dashboard in Insights in the [Cowork page](/en-us/viva/insights/org-team-insights/ai-cost-dashboard#cowork-page)

## Automated tasks

Users can create automated tasks that run without a person present: scheduled prompts that run at a set time, and event-driven tasks that run when a matching email or Teams message arrives. Cowork applies the same governance to these tasks that it applies to interactive conversations, with additional safeguards:

- **Runs with the user's permissions**: Each automated task runs as the user who created it. It sees only the data that user can see and acts only through the same governed, enterprise-compliant tools available in an interactive conversation.
- **Approval controls**: By default, Cowork asks the user for approval before an automated task sends an email, posts a message, or changes a shared system. Users can pre-authorize actions when they create a task. Learn more in [Set up event-driven tasks](use-cowork#set-up-event-driven-tasks).
- **Rate limits and loop protection**: Automated tasks have limits on how often they can run, and Cowork guards against tasks that trigger themselves in a loop.
- **Audit visibility**: Automated task activity is recorded in the unified audit log alongside other Cowork activity, and Microsoft Purview data security and compliance policies apply.

In GCC, every action requires explicit approval, including actions in automated tasks and file creation. The preauthorization option described applies to worldwide use. GCC supports only email and calendar triggers. Learn more about [GCC plan and approval requirements](cowork-government#review-the-plan-and-approve-actions) and [Cowork capabilities in GCC](cowork-government#cowork-capabilities-in-gcc).

## Send external email from Cowork

Cowork can send, reply to, and forward email for users, both inside and outside your organization. It asks for the user's approval before sending, so nothing goes out without their OK. Scheduled and event-driven tasks carry over the approvals users give when they set them up. Therefore, recurring emails can run on their own. Learn more in [Manage sending external email from Microsoft Copilot](/en-us/copilot/manage/copilot-external-email). Learn how to create Exchange Online mail flow rules for email that Cowork sends in [Use message headers to control email sent by Copilot Cowork](cowork-email-headers).

## Security and compliance

Microsoft Purview is available to secure and govern Cowork. Learn more in [Use Microsoft Purview to manage data security & compliance for Microsoft Copilot Cowork](/en-us/purview/ai-copilot-cowork) and [What is Copilot Managed Runtime](/en-us/microsoft-365/managed-apps/index).

In GCC, Cowork runs within the GCC boundary, and Purview features aren't yet supported.

### Data residency

Copilot Cowork follows the same data residency model as Copilot. Learn more in [Data residency for Microsoft Copilot](/en-us/microsoft-365/enterprise/m365-dr-service-copilot).

For worldwide use, image generation currently falls outside in-country processing commitments for Japan, whether it uses OpenAI's own service or Microsoft-hosted Azure OpenAI. The OpenAI-operated service falls under the OpenAI exclusion; the Microsoft-hosted service also processes image-generation requests outside Japan. Turning off OpenAI as a subprocessor therefore doesn't provide in-country image processing in Japan. Learn about hosting rules and processing details in [How does Cowork generate images?](responsible-ai/cowork-responsible-ai-faq#how-does-cowork-generate-images).

### How Cowork processes user data during a task

When Cowork runs a user's task, it processes the user's files in a temporary, isolated environment inside the *Microsoft 365 service boundary*. Cowork uses the files only for the duration of the task and removes the temporary environment when the task finishes. Users can't view or access this environment.

The Microsoft 365 service boundary is the security and data-processing boundary of your Microsoft 365 tenant. Learn more in [Microsoft Copilot architecture and how it works](/en-us/microsoft-365/copilot/microsoft-365-copilot-architecture).

## Related information

- [How access to Copilot Cowork is determined](cowork-access)
- [Choose a model for Cowork](cowork-models)
- [Use the local browser with Cowork](cowork-local-browser)
- [Manage local browser use](cowork-manage-local-browser)
- [Manage plugins for Cowork](cowork-manage-plugins)
- [Microsoft Purview data security and compliance protections for Microsoft Copilot](/en-us/purview/ai-m365-copilot)
- [Manage agents in the Microsoft 365 admin center](/en-us/microsoft-agent-365/admin/manage-copilot-agents-integrated-apps)
- [Agent availability settings](/en-us/microsoft-365/copilot/agent-essentials/agent-lifecycle/agent-availability)
- [Deploy agents in Microsoft Copilot](/en-us/microsoft-365/copilot/agent-essentials/agent-lifecycle/agent-deploy)
- [Microsoft Copilot agent installation overview](/en-us/microsoft-365/copilot/copilot-agent-install)
- [Agents admin guide for Microsoft Copilot](/en-us/microsoft-365/copilot/agent-essentials/m365-agents-admin-guide)