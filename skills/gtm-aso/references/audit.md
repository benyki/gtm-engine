# Audit

A scored read of a live listing: where it stands, and the three changes worth
making first. The weights follow Corey Haines'
[`aso`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/aso)
skill, the most careful of the audits read for this skill.

## Before scoring: how known is the app?

Judge a listing against what it needs, not against a textbook.

| Tier | Signals | Read its choices as |
|---|---|---|
| Dominant | a household name, 1M+ ratings | deliberate: a brand-only title is right when people search the brand |
| Established | known in its category, 100k+ ratings | mostly deliberate: brand-first is fine, with a keyword or two |
| Challenger | under 100k ratings, most apps | every character counts: score strictly |

Before marking something down, ask: is this a mistake, or a choice by a team
with data I don't have?

## Six areas, out of 10 each

| Area | Weight | What earns a 10 |
|---|---|---|
| Title and subtitle | 20% | both fields near full, the main keyword in the title, no repeats, reads naturally |
| Description | 15% | the first three lines sell on their own (Apple); keywords read naturally (Play); promotional text in use |
| Visuals | 25% | 5+ screenshots, a benefit headline on each, the first three tell the story, a preview video, a clear icon |
| Ratings and reviews | 20% | 4.5+ average, recent reviews, developer replies to the bad ones |
| Freshness | 10% | updated in the last 3 months, a real What's New, the right category, localized for its markets |
| Conversion signals | 10% | clear pricing and in-app purchases, social proof, no surprises |

Score = the weighted sum, out of 100. 85+ is in good shape: test, don't
rewrite. Under 50 needs the basics first.

## Run it

1. `scripts/check_listing.py` first: its failures are free points.
2. Read the listing as a shopper sees it: the public page
   (`https://apps.apple.com/<country>/app/id<id>`) in a browser, and the
   lookup API (`https://itunes.apple.com/lookup?id=<id>&country=<cc>`) for
   ratings, version date and screenshots. Note what search results show: icon,
   title, subtitle, the first three screenshots.
3. Score each area with one line of evidence each.
4. Competitors, if the user names them or wants them: the same scoring on
   two or three apps that rank for the main keyword, in a table next to
   this app, and the words they hold that this app doesn't.

## The report

Save it to `audits/<date>.md`:

1. The score table.
2. **Three quick wins**: changes under an hour, each written out in full
   ("Subtitle: `<the live text>` → `<the new text>`, 29/30"), never
   "improve the subtitle".
3. Each area's findings, with the fix.
4. What couldn't be measured without paid tools (search volume, exact ranks),
   said plainly.

The quick wins go to the user as drafts, one per measurement window.
