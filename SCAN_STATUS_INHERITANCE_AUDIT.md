# Branch status inheritance audit verification

Trigger a fresh ZapTest pull-request scan without changing the existing findings or their fingerprints.

Check that matching findings marked Ignored or Snoozed on `main` inherit that status on this branch, with a new status-change log identifying the default branch as the source. Findings marked Fixed on `main` should appear as New if detected here. Existing comments and history should not be copied.

This pull request is for scan verification only; do not merge it.
