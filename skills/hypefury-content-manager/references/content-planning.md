# Plan a week or find openings in the Queue

## Establish the brief

A calendar in chat needs no writes. If the user wants a hypothetical calendar or supplies the whole brief, use it directly. For their Hypefury Queue, follow [onboarding](onboarding.md) to resolve the workspace before inspecting posts. Use the selected accounts, audience, goals, topics, voice, timezone and existing cadence. Only ask for missing choices that affect the plan.

Resolve the requested window to calendar dates in the intended timezone. Distinguish “next week” from “the next seven days”. State the dates and timezone. Clarify ambiguous boundaries before scheduling. Count independent posts separately from thread items and platform versions. Confirm unclear quantities such as “five on LinkedIn and Threads” when they change what will go out.

## Inspect the actual Queue

1. Read `get-workspace-setup` and `get-scheduled-posts` in the same workspace. The summary count and last date alone cannot identify gaps. Request `include_drafts: true` when matching saved drafts. Follow `nextOffset` as `offset` with the same filters until the relevant range or target is covered, or it is null. Drafts come after upcoming posts. Stop on a repeated offset, a failed read or an incomplete result and flag uncertainty. Never assume a missing page is empty.
2. Convert UTC times to the workspace timezone for comparison with weekly `postingTimes`. Translate to the user's requested timezone for display. Expand enabled regular times on each local date. Keep `recurringPosts` times separate. Don't displace category posts, scheduled posts or pending suggestions. Count a suggestion's planned time as tentatively occupied, even though it won't publish without approval. Untimed drafts take no slot.
3. Treat openings as estimates. The listing has no authoritative vacancy or reservation field. Check for existing versions of the proposed post across platforms and dates using its subject, copy, media and ID. Keep intentional cross-posts together. Flag similar items for review instead of silently duplicating, deleting or moving them.
4. If a suggestion has no clear slot or a day is full, mark the uncertainty or shortfall. Offer fewer posts, precise alternative times or drafts. Don't silently spill into another week, change the weekly routine or schedule the unblocked subset of an all-or-nothing request.

## Compose the plan

Start with commitments and time-sensitive material. Fill gaps with distinct reader takeaways using [ideation](ideation.md) and the writing guides. Compare adjacent days and the existing Queue for repeated topics, openings, formats, offers and calls to action. Avoid arbitrary quotas. Preserve the user's requested series or cadence.

For each proposed post show a stable number, date and local time or slot intent, account, format, angle, and any missing asset. Keep existing items clearly separate. Maintain the original numbers through edits and approvals, even if the user selects a subset. For review, show the actual copy and media in order before asking which numbers to use. A plan alone stays in chat. For action, follow [scheduling](scheduling.md).

## Example

Suppose a library wants three posts next week in Europe/Paris. Its regular times are Monday through Friday at 09:00. Tuesday already has an announcement and Thursday holds a suggestion. Here is one way to fill the week.

| Day at 09:00 | Status | Purpose |
| --- | --- | --- |
| Monday | 1 · proposed | Ask gardeners what they need to know when choosing seeds |
| Tuesday | Already scheduled | Existing announcement |
| Wednesday | 2 · proposed | Show donors where to add growing conditions on the envelope |
| Thursday | Awaiting review | Leave the suggestion untouched |
| Friday | 3 · proposed | Explain to volunteers how one repeated question inspired a form change |

For an actual schedule, include the exact dates, handles and approved versions. Wednesday needs a photo if the user wants an Instagram post. An unavailable asset doesn't authorize substituting another platform.

## Saving a review-only selection

Suppose the user wants two suggestions on the next available slots for review, with no exact date requirement. This is an example for `suggest-posts` only. Sending this shape to `schedule-posts` would schedule both posts.

```json
{
  "posts": [
    { "content": { "threads": [{ "text": "One balcony, one pot. What would you want to know before taking home a packet of tomato seeds?" }] } },
    { "content": { "linkedin": [{ "text": "We added a line for growing conditions to our seed envelopes. Now we need to see whether donors use it." }] } }
  ]
}
```

Show the original numbers, accounts, excerpts and actual local planned times as awaiting review. Explain that approving a suggestion schedules it. If the user later says “Schedule only the second one,” match it to its original ID and leave the first undecided. Verify the outcome using [scheduling](scheduling.md).
