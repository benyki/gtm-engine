# Pushing a change and reading it

## Push exactly what was approved

The founder approves the exact text, field by field. Before pushing, prove
that only that text changes:

1. Pull the live listing again (SKILL.md, Start, step 4).
2. Diff it with the file about to be pushed. The diff must show the approved
   fields and nothing else. Anything more (another locale, a description
   someone edited): stop, and ask.
3. Push with whatever the project already uses:

| The project has | Push with |
|---|---|
| the `asc` CLI | `asc metadata plan`, then `asc metadata apply ... --confirm`: the plan shows the exact change first |
| EAS (`store.config.json`) | `eas metadata:push`: it pushes the whole file, which is why step 2 matters |
| fastlane (`fastlane/metadata/`) | `fastlane deliver`, metadata only (its skip options are in `fastlane deliver --help`) |
| none of these | the App Store Connect or Play Console form: the founder pastes the approved text |

Check each tool's `--help` before running it: flags change. Commit the repo
file in the same step, so it never drifts from the store.

What goes live when:

- **Apple promotional text:** right away, no review.
- **Apple title, subtitle, keywords, description, screenshots:** with the
  next version submitted for review. Plan keyword changes with releases.
- **Google Play listing:** after Play's review, usually hours to a few days.

## Read it

One row in `log.csv` per change, the day it went live, and two scheduled runs
(day 7 and day 14) that fill in the reads themselves:

- **Ranks**, for the words the change was about: the free search API in
  `keywords.md`, per country. This works at any size.
- **Apple:** `asc analytics` or `asc insights`: impressions, product page
  views, conversion from App Store Search.
- **Google Play:** Play Console's store performance (listing visitors,
  acquisitions, conversion by search), read in the browser if no API access
  is set up. The founder signs in once; you read.

Compare with the 14 days before the change, the same weekdays. A result is
"won", "lost" or "flat". Under about 1,000 impressions a week, conversion
numbers are noise: judge by ranks alone, and say so in the row.

## One change at a time

Two changes in one window can't be told apart. Order them by what moves
the most: the title, then the screenshots, then the subtitle and keywords,
then the description. Screenshots and icons can also run as a product page
test (Apple) or store listing experiment (Play) instead: the store splits
the traffic, and the answer comes faster.
