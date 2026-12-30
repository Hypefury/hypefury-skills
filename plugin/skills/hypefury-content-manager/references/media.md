# Prepare and review attachments

Use this guide for saved drafts, Queue suggestions, scheduling and publishing. Writing a caption or discussing footage in chat requires no upload.

## Before transferring anything

Resolve the workspace and destination accounts first. Confirm which final files belong to each post, platform and item, in what order. Prefer a filename, thumbnail or description the user can recognize. Check the actual visual when available. If it can't be inspected, say so and ask the user to verify the selection when needed. Never claim to have watched an inaccessible clip.

A B-roll library, project file, storyboard or carousel outline is source material. Ask for the selected exported image or video from the user's editor or complementary skill. Hypefury MCP does not organize footage, edit video, render slides or retrieve arbitrary private chat files. Never transfer a file to an unrelated hosting service.

Check destination rules in the tool schema. Instagram and TikTok require compatible media even to save a draft. Facebook targets the selected Page for publishing. Keep TikTok photos and video separate. For TikTok scheduling or publication show the applicable settings and the tool’s current consent notice with its links, and obtain agreement. Follow the connected server’s batch instructions when available. Confirm shared settings once and preserve any per-post exceptions. Ask for missing decisions instead of saving unrequested drafts. Don't choose privacy, commercial disclosures or Instagram trial Reel settings for the user.

## Choose one reference per attachment

Use the least disruptive available route. An item's `media` is an ordered array. Each entry has exactly one reference.

| Source | How to attach |
| --- | --- |
| Existing file in this workspace | Use its real `mediaId`, for example from `get-scheduled-posts`. Carry over only the ID, omitting the listing's `type`. |
| Public direct file | Use `url` with a downloadable HTTPS file. A page, private Drive link or login prompt won't work. |
| Client-provided ChatGPT file | Only when the client supplies the actual file reference, include its `file_id` and `download_url` in the request's top-level `files` array. Use zero-based `fileIndex` on the corresponding item. Remap indexes when splitting a batch. |
| Local file, Claude attachment or generated export | Use the upload flow below if the client can provide the bytes or the user can select the file. |

Never invent a reference or send local paths, base64 or sandbox links. Keep upload tokens, temporary download links and signed URLs out of post text and summaries.

## Upload flow

1. Use one `create-media-upload` session per file. For an authorized client that can read the bytes and make HTTP requests, supply both `mimeType` and the exact byte `size`. PUT the unchanged bytes to the returned `uploadUrl` with its `contentType`. Never send Hypefury credentials to storage.
2. Otherwise omit both fields and share only the returned private `pickerUrl` with the user. Ask them to select the file and tell you when the upload finishes. Never poll while they are choosing.
3. After a successful PUT or the user's confirmation, call `get-media-upload` with the returned `uploadToken`. For `pending`, ask the user to check completion and pause. Do not loop. For `ready`, use the returned `media` object unchanged. If expired (one hour) or the workspace changed, stop and resolve the intended workspace before starting a fresh upload. If upload tools are unavailable, offer a supported file reference or leave the copy in chat.
4. Check that every required attachment is ready before handing off to [scheduling](scheduling.md). An upload alone never creates a post. A ready file can still fail destination validation.

MCP accepts up to 50 MiB per file, 100 MiB per request including converted copies, and at most 100 attachments. Platform restrictions can be tighter. Hypefury converts still PNG or WebP to JPEG when needed and flattens transparency onto white. It doesn't resize or transcode videos. If a file fails, explain the needed export change. Preserve all successful posts and never drop media to force a submission.
