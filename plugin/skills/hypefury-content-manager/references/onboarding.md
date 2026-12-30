# Onboarding and workspace discovery

## Establish the connection

Use the Hypefury connection already available in the assistant. If it is missing or authorization expired, ask the user to connect or reconnect Hypefury in their assistant and complete sign-in in the browser. For a client that accepts a remote MCP URL, they can copy it from Hypefury's AI assistant setup. Never ask for passwords or tokens. If the user supplied samples, offer to analyze them here while disconnected.

## Identify the workspace

1. For the current workspace, call `get-workspace-setup`. If the user names a workspace, asks to switch or the intended account is unclear, use `list-workspaces` to resolve it first. Match the name and `current` flag. If two choices fit, ask which one before reading posts.
2. For a different workspace, explain that changing it affects other chats on this connection and invalidates pending media uploads. Only for a clearly requested switch, pass the chosen entry’s `workspaceId` as `workspace_id` to `switch-workspace`. If `canSwitch` is false, describe the reconnect option. If `available` is false, explain the access restriction. Never substitute another workspace.
3. Read setup again after switching or connecting an account. Check `workspaceId` against the selected workspace. Discard the previous workspace's context. Stop on a mismatch.

## Use what Hypefury already knows

- Match `connectedAccounts` by platform and username. Primary is a useful default to mention, never permission to act on that account. Distinguish where someone posts from where they want to post next.
- Read `voice` including any notes, goals and offers even when `saved` is false. Check actual fields. `onboardingCompleted` belongs to the user and doesn't establish that this workspace has a usable voice.
- Use `timezone` and enabled `postingTimes` to understand cadence. Separate recurring category times from regular times. They describe a routine. A time may already be taken. Ask about preferred platforms or frequency only if missing and relevant. Keep preferences for this conversation unless the user requests a settings change.
- If `canPost` is false, skip history analysis through `get-voice-material` and writes through `save-voice`. Explain the limitation and share `billingUrl` if the blocked action was requested. Existing preferences and user-supplied samples still work in chat.

## Pick up where the user is

**Returning user.** Use the available profile straight away. For “What's already set up?” give a short summary of accounts, voice and cadence in local time. For a specific task go straight to it. Avoid a repeat interview.

**New user.** For a walkthrough, start with their preferred platform if known. Otherwise ask “Where do you post most often?” If they only want a voice profile, they can use samples or answers without linking a social account.

**Missing account.** When they want to connect, check the available `get-connect-link` tool and its supported providers. For Bluesky, get the handle first. If the tool or provider is unavailable, point them to Settings → Connections in Hypefury. When the tool succeeds, share its returned `url` as given. For `kind: settings`, explain that they can review the cost there. For `kind: connect`, the private link works once for an hour. Wait for them to finish, then verify the requested account in setup. If it's absent, say so and help resolve it before depending on it.

**Voice missing or incomplete.** Follow [voice analysis](voice-analysis.md). After a full setup request, return to the server's next relevant step. If the user only wanted to connect an account or check settings, finish there.
