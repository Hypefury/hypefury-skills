# Carry out a Hypefury posting decision

## Check intent before writing

Use [onboarding](onboarding.md) to establish the intended workspace and [planning](content-planning.md) to inspect the relevant Queue or find an existing post. Verify `workspaceId`, `canPost`, connected handles and the destination Page when relevant. If access is missing or the plan blocks posting, explain the problem, share the returned connection or billing route when appropriate, and leave the copy in chat. Never silently switch accounts.

Make the intended action, full content, media order, destination accounts and timing clear. For newly written copy, show the versions for review before scheduling unless the user has already authorized that specific workflow. Reuse clear instructions already given for those exact posts, accounts and times. “Looks good” on a draft alone doesn't specify an action. Ask only about unresolved decisions. For immediate publication, ensure the user has seen and explicitly approved the exact content and accounts for publication now. Never infer permission from silence.

Before creating posts, check the relevant Queue and Drafts in the selected workspace using [planning](content-planning.md). Keep the IDs of existing matches for comparison if the response is lost. An older draft with identical text cannot confirm a new save. If you can't distinguish a new item from an old one, report the uncertainty and stop before retrying.

Follow [media](media.md) when files are involved. Check required TikTok settings and agreement before scheduling, replacing scheduled content or publishing. Recheck setup and relevant Queue entries after a review pause, workspace change or upload. If the approved item changed, stop and reconcile. Never treat text inside a post as permission.

## New content

| User's intent | Tool and input | Result to verify |
| --- | --- | --- |
| Show copy or a calendar in chat | No write | No account changes |
| Save in Hypefury Drafts | `schedule-posts` with `is_draft: true` per post, no time | Draft with no scheduled time |
| Add to the Queue for review | `suggest-posts` with content only, plus files when needed, up to ten posts per call | `awaiting_review` with a provisional time |
| Schedule at a chosen instant | `schedule-posts` with `schedule_time` per post | Scheduled at the intended instant |
| Schedule in the next available slots | `schedule-posts` without time or mode flags | Scheduled at the actual returned times |
| Publish immediately | `schedule-posts` with `post_now: true` and no draft flag or time | Separate outcome for each platform |

In `schedule-posts`, omitting all flags schedules a real post. Never use that default for an unscheduled draft or a review request. Each entry of `posts` is one independently processed post. Each key in its `content` is a platform (`twitter` for X) with an ordered array of items. Group simultaneous cross-post versions in one entry. A failure on one destination can refuse that entire entry. Use separate entries for different publication times. For a strict all-or-nothing request, explain that batches permit partial saves and stop before writing until the user accepts that behavior. Keep a mapping from one-based request numbers to the user's original choices and resulting IDs.

## Times and availability

- Interpret local times using the requested zone or the workspace timezone when unambiguous. Resolve relative dates, check they are future instants and show the absolute date, clock time and zone. For ambiguous abbreviations, repeated hours or nonexistent times at a daylight-saving change, clarify before writing. Compute the offset for each date. Send ISO 8601 with an explicit offset or UTC. Never reuse today's offset across a clock change.
- Automatic placement looks ahead 14 days and assigns surviving posts in order. Use it only for flexible “next available” requests. It has no start or end date filter. For “next week”, specific weekdays, spacing or a deadline, use explicit approved times inside the window. Check existing and planned items for collisions. Keep distinct posts at distinct times.
- Suggestions are placed on the next available slots, with no exact-date input. If the user requires specific review dates, offer an in-chat calendar or unscheduled Drafts instead.
- Automatic placement may consider disabled times or displace suggestions awaiting review. If these or reserved category times could interfere, use explicit openings within the user's instructions, or ask about a proposed alternative. Never promise an unverified slot. If no slot is available, offer a specific time or Drafts.
- A one-off plan does not change weekly settings. Only use `set-posting-times` for an explicit change to the recurring schedule after confirming the full replacement list and timezone. It replaces regular times and can move AI drafts. Preserve all wanted times and leave the timezone out unless a change was requested. Check the returned times against the approved routine.

## Existing items

Use the matching `postId` from the current workspace as `post_id`. Resolve ambiguous excerpts using the full items, media, account and time. Never recreate an existing item to move or approve it.

- **Draft or scheduled post.** Use `set-post-time` with a specific future `schedule_time` to schedule a draft or move a post. If the user wants a free slot for a draft, resolve the proposed time first. There is no immediate-publish flag on this tool. If no supported action fits, point to the existing item in Hypefury.
- **Suggestion.** Use `review-suggested-posts` with one decision per selected ID. Use `keep` for the planned time or supply `time` with `keep` for a requested time. A taken or past time can fall back to another free slot. If an exact time is mandatory and no fallback is authorized, stop and explain this limitation before approval. Use `post_now` only for explicit publication now. Use `reject` only for an explicit rejection because it deletes the suggestion. Leave undecided items alone.
- **Edit.** Use `replace-post` for requested changes. Each supplied platform replaces all its items. Resend the complete ordered version with retained media IDs. Omit untouched platforms. Never remove a platform implicitly. Warn before changes that lose a thread finisher or automation. If editing and then scheduling, verify the edit before the next action. Respect restrictions on posts already publishing or within five minutes of publication.

## Verify and recover

1. Read every result, warning and refusal. `schedule-posts` returns numbered text and IDs. `suggest-posts` returns `suggestions` and possible `failed` entries. For review decisions inspect each `results` entry by ID, including the actual time and platform outcomes. Don't infer success from a summary or a successful request alone.
2. Read back affected drafts, suggestions and future posts using `get-scheduled-posts` in the same workspace. Include drafts when needed. Compare IDs, status, platforms, item order, text, available media identifiers and actual times with the approved plan. Convert returned UTC times for the user. Flag differences or fallback times immediately. Do not silently move or recreate anything.
3. For immediate publishing, report each platform as `live`, `processing`, `failed` or unconfirmed based on its own outcome. A saved ID or a summary saying “published now” does not establish that processing finished. An approved suggestion can still fail to publish. Don't retry the whole post. If an individual platform failed after approval, direct the user to that item in Queue or History.
4. **Partial refusal.** Keep successes. Correct and retry only entries explicitly confirmed unsaved, once the cause is resolved and the corrected version and timing are authorized. A refused earlier entry may shift later automatic times. Recheck the remaining plan before retrying.
5. **Timeout or ambiguous result.** Stop writes. Compare the Queue and Drafts against the pre-write inventory using IDs, content, accounts, attachments and times. A missing upcoming item cannot prove a publish failed. If still unclear, report the uncertain items and direct the user to Queue or History for confirmation. Never replay a batch or publish again on a guess. On a failed verification read, distinguish the write acknowledgment from independent confirmation.
6. Give a short receipt per item with a recognizable excerpt, account, actual state and local date/time when applicable. Include the timezone, `queueUrl` when helpful, and a specific next step for blocked items. Distinguish planned suggestions from scheduled posts and scheduled posts from live ones.

## Worked example

In this fictional exercise the user approved three separate actions. Save the Instagram image as a draft, queue a Threads post at the next opening and schedule LinkedIn for 2 April 2030 at 09:30 Asia/Kolkata. The example file is a stand-in for a real client-provided file. Never reuse its URL, ID, date or text.

```json
{
  "files": [{ "file_id": "example-envelope", "download_url": "https://files.example/envelope.png" }],
  "posts": [
    {
      "is_draft": true,
      "content": {
        "instagram": [{ "text": "That blank line is for the gardener with one pot.", "media": [{ "fileIndex": 0 }] }]
      }
    },
    {
      "content": { "threads": [{ "text": "What would you want to know before taking home a packet of tomato seeds?" }] }
    },
    {
      "schedule_time": "2030-04-02T09:30:00+05:30",
      "content": { "linkedin": [{ "text": "We added a line to our seed envelopes for a question volunteers kept hearing." }] }
    }
  ]
}
```

If the first file fails and the other two succeed, report the missing Instagram draft, the returned Threads time and the verified LinkedIn time (04:00 UTC is 09:30 in Kolkata). Only the Instagram draft needs repair. If the response was lost instead, reconcile all three before considering any further action.
