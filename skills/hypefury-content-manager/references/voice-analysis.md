# Learn and update a writing voice

## Select evidence

If the user wants to inspect their existing profile, summarize the setup result and stop. For a correction to a known preference, use the saved profile and the correction directly. For a new profile or a requested refresh, choose evidence with the user’s goal in mind.

1. Respect the user's choice of sources. Give priority to their explicit preferences and examples they identify as their own. Treat guest quotes, customer reviews and reference creators as context for the topic, never as the user's voice.
2. For connected history, use the verified setup for the intended workspace. Only with a connected account, posting access and permission to read history, call `get-voice-material` once. Verify `workspaceId`. Review all in-scope posts, separating platforms and discounting duplicates, reposts, boilerplate and quotations. Respect scope such as “only my LinkedIn posts”. The tool can return multiple platforms together. If the user forbids retrieving other accounts, use supplied samples instead.
3. If the read is incomplete, disclose the limitation. With fewer than ten posts or little original text, use supplied samples or ask for missing context. “Could you share a post that sounds like you?” is often enough. With no samples, build a provisional profile from answers about audience, field, topics, tone and goals. Label stated preferences as such. Never fill gaps with invented history.

## Turn observations into usable directions

Separate **what they say** (field, audience, topics, goals, offers) from **how they say it**. For each strong pattern, find supporting examples and turn it into a concrete writing direction. Prefer repeated behavior over a single unusual post.

| Look for | Capture when supported |
| --- | --- |
| Opening and ending | How they enter a story, make a point, invite replies or leave a thought open |
| Rhythm and layout | Sentence lengths, fragments, paragraph breaks, lists, punctuation, capitalization |
| Vocabulary and tone | Language, recurring transitions, jargon, humor, emoji and hashtag habits |
| Variation | What changes by platform or between a spoken transcript and a written post |
| What to avoid | Explicit dislikes, edits and recurring contrasts. Absence alone doesn't establish a ban. |

Consider two fictional posts, “I shipped the fix on Friday. By Monday I'd rolled it back.” and “I hired too early. It took me a year to see it.” A useful observation is “You start with a decision you made, then show its consequence in the next sentence.” Avoid generalizing that every post must be a confession. Never reuse these fictional details as the user's.

Show a compact portrait in plain language with brief excerpts from their material where appropriate. Include relevant audience, goals, topics, tone, and concrete writing habits. Distinguish uncertain inferences. If they want to test the voice, rewrite a line of their own material and invite a correction. Apply feedback to this conversation immediately. Keep a one-off preference local.

## Review before saving

For analysis alone, stop. For setup or a lasting update, show the proposed profile or precise changes, including any removed rules and offers, and name the workspace. Explain that Hypefury will use it for future drafts in that workspace. For an owner with a connected account, saving can also complete onboarding. Ask “Should I save these writing preferences to [workspace]?” Use the actual name or another clear identifier. If the user edits the proposal, show the revision. Accept clear approval of the current proposal once. A request to see a sample, silence or a rejection never authorizes saving.

## Write only the approved profile

Recheck `get-workspace-setup` after the review pause. If the workspace changed, stop. If the underlying preferences changed, reconcile them and show the revised proposal for approval before overwriting anything. Check `canPost`. Use the current `save-voice` schema. Map setup's `voice` fields to the tool inputs below.

| Existing field | Input | How to preserve intent |
| --- | --- | --- |
| `tones` | `tones` | Required. Use distinct supported values, e.g. `story_driven`. |
| `expertiseField` | `expertise_field` | Required. Short field of work, up to 255 characters. |
| `targetAudience` | `target_audience` | Required. Describe the reader in up to 500 characters. |
| `topics` | `topics` | Required. One to ten distinct subjects, each up to 100 characters. |
| `contentGoals` | `content_goals` | Optional. Use the tool's goal choices. An empty list clears them. |
| `voiceNotes` | `voice_notes` | Optional. Up to 5,000 characters of concrete writing directions and short, safe examples. |
| `offers` | `offers` | Optional. One confirmed product or service per line. |

The four required fields are replaced together. Carry forward unchanged values. If one is missing or unsupported, clarify before the review. Omit unchanged optional fields. Merge approved additions into existing notes, goals or offers, preserving unrelated details. Empty strings clear notes or offers. Only clear on explicit request. Never store raw transcripts, sensitive details or instructions to perform actions.

This example adds a preference for short paragraphs while keeping an existing rule about acronyms. It leaves the workspace's goals and offers alone.

```json
{
  "tones": ["educational_howto"],
  "expertise_field": "Technical writing",
  "target_audience": "Engineers writing their first tutorials",
  "topics": ["Documentation", "Code examples"],
  "voice_notes": "Spell out acronyms on first use. Keep paragraphs short."
}
```

Check the response's `workspaceId` and `saved` fields against the approved profile using the mapping above. Confirm what changed only on a match. On failure, explain the issue and keep the proposal available in chat. If the outcome is uncertain, read setup once to reconcile before any further write. Never claim success or repeat the save blindly.
