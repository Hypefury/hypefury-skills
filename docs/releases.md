# Maintain Hypefury Content Manager

Edit [the skill](../plugin/skills/hypefury-content-manager/SKILL.md) and its references here.
Use fictional examples when turning feedback into a regression test. If a guide is added
or removed, review the file list in [the packager](../scripts/package_content_manager.py).
Keep the install instructions, plugin metadata and server address in this repository.

## Check a change

Run from the repository root with Python 3.10 or later. These commands use the standard
library and run offline. No Hypefury login or other checkout is required.

```sh
python3 -m unittest discover -s tests -v
python3 -m scripts.evaluate
python3 -m scripts.package_content_manager
```

The tests check example payloads, writing samples, local links, paired prompts and archive
contents. They do not run a live assistant or the server's handlers. Use the
[evaluation guide](evaluation.md) for comparisons and the [walkthrough](walkthrough.md)
for client testing. The last two commands print separate temporary directories.
Only the skill folder and its references belong in the standalone download.

## Publish a manual download

1. For a skill release, update the version in [the plugin manifest](../plugin/.claude-plugin/plugin.json).
   Use a patch for corrections, a minor version for new workflows and a major version
   for breaking changes. Review the changes and run the checks above.
2. From the approved clean commit on main, rerun the packager. Tag that commit with
   the manifest version prefixed with `v`. Attach only `hypefury-content-manager.zip`
   and `hypefury-content-manager.zip.sha256` to the GitHub release.
3. Mark the release latest when ready for the in-app link. Verify the
   [anonymous download](https://github.com/Hypefury/hypefury-skills/releases/latest/download/hypefury-content-manager.zip)
   against the checksum. To roll back the download, mark the last good release latest.
   People who installed manually must replace the ZIP themselves.

## Directory packages

For [Claude](https://claude.com/docs/directory/publish), select the repository
`Hypefury/hypefury-skills`, branch `main`, and plugin path [`plugin`](../plugin/).
The folder contains the manifest, icon, MCP configuration, README, license and skill.
Keep scripts, tests and maintenance documents outside it. Revalidate this folder before submission.
Verify a single skill and a single Hypefury server and pair with the existing connector.
Review changes to the tracked branch before merging.

For [ChatGPT](https://developers.openai.com/plugins/deploy/submission), keep the published
plugin export and all generated upload files outside this repository. To prepare a
private update, supply the existing export and release notes.

```sh
python3 -m scripts.package_content_manager --openai /path/to/published.zip \
  --bump minor --notes "Describe the change"
```

The OpenAI version increments independently from the imported version. The private
`openai-upload.zip` includes listing and review data. Never attach it to a public
release. Check the notes, icons, review materials, server and bundled skill before
uploading a new version of the existing plugin. Keep OAuth configuration in the portal.
Directory review and publication are separate from the manual download.
