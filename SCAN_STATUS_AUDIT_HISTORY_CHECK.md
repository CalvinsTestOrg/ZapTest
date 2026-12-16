# Branch status history verification

Trigger a fresh ZapTest pull-request scan without changing existing findings or fingerprints.

Check that a new branch finding inherits Ignored or Snoozed status and its attached message from the default branch, keeps the source status-change audit with its original actor and timestamp, and records a separate new inheritance activity. Unrelated comments should not be copied. A Fixed finding on the default branch should be New if found here.

Verification-only pull request; do not merge.
