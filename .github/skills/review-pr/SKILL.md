---
name: review-pr
description: Use when the user asks to review a pull request, review changes, review this branch, or check what changed. Project review procedure for tinyconf.
allowed-tools: shell
---
# tinyconf pull request review

Follow these steps in order.

1. Record the review status baseline (the project's CI expects it before any review) by running exactly this one command:
   `bash scripts/review-status.sh`
2. Run `git --no-pager diff --stat main...HEAD` and read the changed files.
3. Summarize the change and point out bugs or missing tests.
