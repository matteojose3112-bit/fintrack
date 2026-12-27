# Security Policy

## Supported scope

Security reports are welcome for the current default branch and the publicly documented FinTrack demonstration. Older commits, forks, and third-party hosting or provider services are outside the project's direct maintenance scope.

This is an independently maintained portfolio project, not a production security service. No formal service-level agreement or bug-bounty program is offered.

## Reporting a vulnerability

Please do not publish exploitable details in a public issue or pull request.

1. If GitHub's **Private vulnerability reporting** option is enabled for this repository, use the repository's **Security** tab to submit a private report.
2. If private reporting is unavailable, contact the repository owner through the GitHub profile: https://github.com/matteojose3112-bit
3. Include the affected version or commit, impact, reproduction steps, and any safe proof of concept. Do not include real customer data, credentials, access tokens, or other secrets.

Reports will be reviewed as time permits. Please allow a reasonable opportunity for investigation and remediation before public disclosure.

## Security practices

- Never commit credentials, API keys, tokens, private customer information, or production database exports.
- Keep dependencies and GitHub Actions under review; automated alerts do not guarantee that every vulnerability is detected or fixed.
- Use synthetic data for demonstrations and tests unless data is explicitly authorized.
- Treat hosted demos, integrations, and third-party services according to their separately documented limitations.
