# Branch status inheritance retest

Trigger a fresh ZapTest pull-request scan without modifying the existing findings on `main` or changing their fingerprints.

Verify that matching findings marked Ignored or Snoozed on `main` inherit those statuses on this branch. A finding marked Fixed on `main` should be New if it is detected here. Check historical activity separately from current status.

This pull request is for scan verification only; do not merge it.
