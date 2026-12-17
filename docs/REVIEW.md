# Owner decisions and visual review

Use the [owner-action queue](https://github.com/Sentralis-Labs/Lumenburrow-Foundry/issues?q=is%3Aissue+is%3Aopen+label%3Aowner-action) only when Cam has a specific decision, approval, review or action to take. Include a direct link, the question and what can proceed independently. Remove the label as soon as Cam's part is done, even if the issue remains open. Recheck it when triaging issues and before closing them. Being queued, under development, awaiting routine CI or ready for ordinary code review is insufficient. A Discord Done click does not close the issue.

## Preview handoff

1. Render a contact sheet or showcase on a standard hosted runner. Include the collection name, version and prototype status where applicable. Verify source hashes, visibility and framing. Use the original render for quality checks.
2. The hosted jobs use tools.review_png.compact on opaque PNGs. Check review-images.json against the run commit, full-size original and compressed sheet. The inventory covers contact sheets only. Keep the long edge at most 1600 px, the short edge at least 256 px and the file at most 220 KiB. Preserve source art and full-size artifacts separately. Inspect the compressed image for lost detail.
3. Commit a single current image such as `showcase/wayside-v0.1.0-contact-sheet.png` to the collection development branch. Use lower-case ASCII names with the suffix `-contact-sheet.png` or `-showcase.png`. The hosted sheet check accepts these files under showcase/ or previews/. Keep the link in the issue pinned to the commit for stability.
4. Review visuals and technical checks autonomously. Original Foundry assets have standing CC0 authorization. Escalate only genuine decisions, including unresolved rights conflicts. The existing Cloudflare Worker handles Discord delivery independently of release publication. Avoid webhook duplication. Treat a posted preview as review material only. Release approval remains separate.
