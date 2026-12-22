# Issue-link branch scan

This change triggers a scan on a new ZapTest pull-request branch without changing
the existing findings on `main`.

The scan should produce branch-specific vulnerability instances. With the issue
tracker mapping set to monitor the default branch, it should not create GitHub
issues for this pull-request branch.
