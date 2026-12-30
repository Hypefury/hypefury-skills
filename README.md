# Hypefury Content Manager

[Download the skill ZIP](https://github.com/Hypefury/hypefury-skills/releases/latest/download/hypefury-content-manager.zip) · [Release history](https://github.com/Hypefury/hypefury-skills/releases) · [Send feedback](https://github.com/Hypefury/hypefury-skills/issues/new)

Use your AI assistant to develop ideas, turn an article into posts for different networks, or plan around your Hypefury Queue. The skill gives your assistant writing and scheduling instructions. You can start with your own notes in chat. To use your saved voice, read the Queue or save and schedule posts, connect Hypefury separately.

**Public beta.** We checked the examples against Hypefury's tools locally. End-to-end behavior in ChatGPT and Claude is still being evaluated. Start in chat, review the proposed posts and check the account, media and local time before approving anything.

## Installation

Download **hypefury-content-manager.zip** from the link above. Keep it zipped. GitHub's source archive contains the whole repository and is different from this file. You can [inspect the instructions](skills/hypefury-content-manager/SKILL.md) before installing.

- **Claude** — Open **Customize → Skills**, choose **+ → Create skill → Upload a skill**, select the ZIP and enable it. See [Claude's skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
- **ChatGPT** — In **Plugins → Skills**, choose **Add → Upload from your computer** and select the ZIP. Install it if prompted. [Skills availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) depends on your plan and workspace settings.
- **Other clients with local skill support** — Extract the `hypefury-content-manager` folder into the client's skills directory. Keep `SKILL.md` and `references/` together.

If your assistant doesn't offer uploads, check your organization's settings. You can still use the Hypefury connection without this skill.

## Connect Hypefury

Already connected? Keep your existing connection. Otherwise install [Hypefury in Claude](https://claude.ai/directory/hypefury) or [Hypefury in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b22cdbf7ef08191958decf84d8cf7d4), then sign in and choose the right workspace. For manual setup, follow [Hypefury's instructions](https://hypefury.com/mcp) using `https://app.hypefury.com/mcp`. Never paste passwords or access tokens into chat.

Installing the ZIP alone doesn't connect an account. Available actions depend on your Hypefury plan, connected accounts, permissions and assistant. Instagram and TikTok drafts require compatible media. If your assistant can't transfer a file, ask for the Hypefury upload picker or keep the caption in chat.

## Try it

Start a fresh chat with the skill enabled. These prompts keep the work in chat.

- “Use Hypefury Content Manager to write one LinkedIn post from these notes. Use only these details. We started holding office hours after customers asked for live demos. We haven't measured attendance yet.”
- “Turn those notes into a three-part X thread and a standalone Threads post. Show me both here.”
- “Check my Hypefury Queue and propose three LinkedIn posts for next week in my workspace timezone. Don't schedule anything.”

When you're ready to make a change, specify the exact action.

- “Save the LinkedIn version to Hypefury Drafts. Leave it unscheduled.”
- “Save this caption and the attached workshop photo as an Instagram draft. If the photo is missing, stop.”
- “Schedule the approved Threads version in the next free slot. Confirm the account and the local date and time.”

Check the result in Hypefury. If the assistant loses a response, check Queue, Drafts and History before trying again to avoid duplicates.

## Updates and feedback

For a manual installation, download the latest skill ZIP and replace your previous copy. Keep only one copy enabled. If your assistant already includes this skill in a plugin, use the bundled version instead.

[Open an issue](https://github.com/Hypefury/hypefury-skills/issues/new) with the release version, assistant, a fictional example prompt, what you expected and what happened. Tell us where the voice sounded wrong or where a step was unclear. Issues are public. Leave out private posts, account details, screenshots with personal data and upload links. For account help, use [private support](https://hypefury.crisp.help/en-us/).

[License](LICENSE) · [Privacy](https://hypefury.com/privacy-policy/) · [Terms](https://hypefury.com/terms-of-service)

## Maintenance

This repository is the source of truth for the skill, examples, tests and release packages.
See the [release guide](docs/releases.md), [offline evaluation](docs/evaluation.md) and
[client walkthrough](docs/walkthrough.md).
