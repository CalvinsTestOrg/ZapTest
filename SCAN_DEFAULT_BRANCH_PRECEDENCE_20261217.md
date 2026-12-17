# Default-branch status precedence check

This test-only change triggers a full scan on a new branch. For the same finding,
the default branch has New status while a different pull-request branch has
Ignored status. The new branch should use the default-branch decision and stay New.

No scanner finding is intentionally changed. Do not merge this pull request.
