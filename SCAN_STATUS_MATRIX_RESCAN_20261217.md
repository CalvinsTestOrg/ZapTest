# Local branch-status rescan

This change triggers another scan of this pull-request branch without changing either
scanner fixture. Existing branch findings should keep their vulnerability IDs and statuses.

Test-only pull request; do not merge.

Second rescan: verify a finding marked Fixed on this branch reopens when the unchanged
scanner fixture is detected again. A separate ignored finding is used to test default-
branch precedence on a future pull request.
