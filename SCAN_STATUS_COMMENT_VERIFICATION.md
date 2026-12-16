# Branch status comment verification

Trigger another ZapTest pull-request scan while leaving existing findings and their fingerprints unchanged.

On this branch, confirm that Ignored and Snoozed findings inherit their status and the attached ignore or snooze message from the default branch. The new status-change activity should show the source branch by name, with the inherited message on that same activity; unrelated historical comments should not be copied. Findings marked Fixed on the default branch should be New when detected here.

Verification only; do not merge.
