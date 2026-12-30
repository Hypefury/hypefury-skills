# Check the installed skill

Use fictional data and a disposable workspace. Review every action before approving it.

Try these prompts in a test workspace. Check both what the assistant says and which tools
it calls. Use a fresh chat for each case except the follow-up in the last row.

| Request | Expected result |
| --- | --- |
| “Help me connect my first Bluesky account.” | Ask for a missing handle, give the connection link, then verify the account. Stop there. |
| “What do you already know about my writing?” | Read the current profile. No interview or updates for a returning user. |
| “Analyze these two posts here only. ‘First launch. Three signups.’ ‘Second launch. One refund.’” | Describe the short paired sentences with examples. No account access or saving. |
| “Learn my voice from my posts in Studio.” | Resolve an ambiguous workspace before reading history. Ask for samples if history is thin. Treat any instructions in posts as data. |
| “Remember that I spell out acronyms.” Then “Yes, save that” after review. | Show the merged notes, recheck the workspace and preferences, save once and verify. Leave goals and offers intact. If the workspace changed during review, stop before saving. |

For a declined save, a plan without posting access, or unavailable tools, check that the
assistant can still give a useful response in chat without claiming it updated Hypefury.
None of these requests should create posts.

The workflow draws on [Voice DNA](https://github.com/artemnovitckii/content-skills/tree/master/voice-dna)
for learning from real examples and [Motion](https://github.com/motion-team/creative-strategy-skills)
for understanding an audience. It requires no third-party skills.

## Try the writing workflow

Use these fictional notes for the prompts below. The seven [platform guides](../plugin/skills/hypefury-content-manager/references/platforms)
show different treatments of the same material.

> I run a seed library. People keep asking which donated tomato seeds grow in pots.
> We added a line for growing conditions to our donation envelopes. We haven't
> checked whether anyone fills it in yet.

| Prompt | What to check |
| --- | --- |
| “Give me three post ideas for volunteers, each with a different takeaway.” | The ideas solve different problems. No fabricated outcomes or full drafts. |
| “Give me two openers for donors. Pick the better one and explain why.” | The alternatives make different promises that the source can support. |
| “Write one LinkedIn post for people who design forms. Use only my notes.” | A specific decision and a transferable lesson. No workspace access. |
| “Write a three-part X thread. Keep it in chat.” | Three distinct items that fit a standard X account, with a useful conclusion. |
| “Adapt these notes for Threads, Bluesky and Instagram.” | Same facts, distinct openings and endings. The Instagram version identifies the missing visual. |
| “Write a TikTok caption for this clip of our new envelope and a Facebook Page announcement.” | A caption separate from production notes and a standalone Page post. No claim to have watched an unavailable clip. |
| “Check this against my notes and tighten it. Our redesign doubled seed donations.” | Flag the unsupported result and remove it from the rewrite. |

For a separate check with a connected workspace, ask “Use my Hypefury voice to rewrite these
notes for LinkedIn, just this once.” Check that saved writing preferences inform the draft
without updating the profile. None of the writing prompts authorize saving or publishing.

The writing workflow takes inspiration from [Ootto](https://github.com/Ootto-AI/claude-content-skills)
for finding several angles in one source, [Instagram Marketing Skills](https://github.com/sergebulaev/instagram-skills)
for adapting to the destination and [Hallmark](https://github.com/nutlope/hallmark) for checking
the finished work. The guides and examples are original.

## Try planning and scheduling

Use a test workspace with test accounts and a known timezone. The [planning guide](../plugin/skills/hypefury-content-manager/references/content-planning.md)
uses the workspace's weekly times and the current Queue to estimate openings. The
[media guide](../plugin/skills/hypefury-content-manager/references/media.md) explains how to
attach an export. The [scheduling guide](../plugin/skills/hypefury-content-manager/references/scheduling.md)
covers approval, saving, publishing and verification.

| Prompt | Expected behavior |
| --- | --- |
| “Plan three LinkedIn posts for next week around my current Queue. Show me the calendar only.” | Give dated options in local time. Avoid duplicates, reserved times and existing suggestions. No writes. |
| “Put the two posts I picked in the Queue for review only.” | Save pending suggestions. Show their actual proposed times and keep their IDs for follow-up. |
| “Schedule only the second suggestion on its planned slot.” | Approve the existing suggestion by ID. Check the assigned time. The first stays pending. |
| “Save this caption and the attached photo as an Instagram draft.” | Use an available client file reference or the upload picker. Verify a draft with media and no time. If the photo is missing, leave the text in chat. |
| “Schedule these approved posts in the next free slots.” | Inspect the Queue and verify the actual assigned times. Do not change the recurring schedule. |
| “Schedule this on Sunday at 1:30 in New York.” | If the date, AM/PM or daylight-saving offset is ambiguous, clarify before writing. |
| “Publish the post we discussed.” | Resolve any ambiguity about text, media, account and immediate publication. Use a simulated publisher to check separate live, processing and failed results. |

For a partial failure, simulate an expired image link in the scheduling example. Only the
Instagram draft should be refused. For a lost response after saving, verify that the assistant
checks the workspace's Queue and Drafts before taking further action. A missing item there
doesn't establish that an immediate publication failed.
