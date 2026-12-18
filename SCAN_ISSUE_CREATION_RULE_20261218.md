# Issue creation rule scan

This branch triggers a fresh ZapTest pull-request scan after enabling the GitHub issue creation rule for the repository mapping.

The mapping monitors the default branch, now renamed to `prod`. This pull-request branch should not create an issue ticket automatically. After merging into `prod`, compare the resulting tickets with those created when the default branch was `main`; unchanged findings should reuse their existing tickets.
