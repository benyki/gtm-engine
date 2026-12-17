# <workflow name>

<!-- Filled in by the agent from the repo and the store; the founder only
corrects what is wrong. -->

<App name>: its App Store and Google Play listings, in <locales>.

**The number:** product page conversion from App Store search (or what the
founder named instead).

- App Store: <from itunes.apple.com/lookup?bundleId=...>
- Google Play: <from the package name in app.json or build.gradle>
- Locales: <from store.config.json or fastlane/metadata>
- Source of truth: <store.config.json | fastlane/metadata | listing.md>

Drafts only. Nothing reaches a store without the founder's yes on the exact
text.

## Run it

Ask your agent to run this workflow with the `gtm-aso` skill.

## Schedule

<!-- Set up by the agent after the first push:
Monthly, the 1st, 09:00: "Run the aso workflow with gtm-aso: compare the repo
listing with the live store, fill in the reads that are due in log.csv, draft
this month's promotional text and the next change. Never push."
One-off on each change's day 7 and day 14: "Fill in the day N read for the
<date> row of the aso workflow's log.csv."
Where: <the scheduler this project uses> -->

## Files

| Path | What | In git |
|---|---|---|
| `listing.md` | the listing, only when the repo has no store file | yes |
| `keywords.csv` | every candidate word, with its source, score and rank | yes |
| `log.csv` | one row per change that went live, with its reads | yes |
| `audits/` | dated audits, when one was asked for | yes |
| `screenshots/plan.csv` | one row per screenshot: headline, capture, colour, lifts | yes |
| `screenshots/raw/` | simulator captures, per locale | no |
| `screenshots/out/` | rendered screenshots | no |

## Keys

None for the default path. Optional, by name, in the project's own env: the
`asc` CLI's App Store Connect key, an Apple Ads account for keyword
popularity.

## What we learned

<!-- One line each time a change clearly won or lost, with the date of its
log.csv row. Example: 2026-12-01: a benefit subtitle beat a feature
subtitle, conversion 31% to 36% over 14 days. -->
