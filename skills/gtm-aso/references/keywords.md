# Keywords

Find the words people type, keep the ones the app delivers on, and place
each where it counts. Everything here works without a paid tool.

## Where the words come from

In this order. Write every candidate into `keywords.csv` with its source.
All of it is agent work: none of it needs the founder.

1. **Reviews**, the app's (`asc reviews`) and its competitors' (their public
   pages): the words users use for the problem, not the words the team uses
   for the feature. Low-star reviews of competitors name what people wanted
   and didn't get.
2. **Competitors' titles and subtitles**, from the search API below: they
   paid to learn what works. Their keyword fields stay hidden; don't guess
   them.
3. **The questions other workflows already found.** A `gtm-seo` backlog is a
   list of what the same people ask on the web, in more words.
4. **Apple Ads popularity** (`asc ads`, or the Apple Ads keyword planner) if
   the founder has an Apple Ads account: the one volume signal from Apple.
   Record it in `volume` with `volume_source=apple-ads`.
5. **The store's autocomplete**, only if a browser or a device is at hand:
   Apple has no public endpoint for it any more. A suggestion is a search
   people made.
6. **A paid keyword tool** only if the founder already pays for one. Never
   buy one for this.

## Ranks, for free

Apple's public search API answers "who ranks for this word in this country"
with no key, close to what the store shows:

```bash
curl -s "https://itunes.apple.com/search?term=vocab+flashcard&country=us&entity=software&limit=200" \
  | python3 -c "import json,sys; r=json.load(sys.stdin)['results']; print([(i+1, a['trackName']) for i, a in enumerate(r) if a['bundleId']=='<bundle id>'])"
```

Read the app's position for each candidate word before a change and on its
day 7 and day 14: that is the read that works for a young app with too few
impressions for conversion numbers. It is an approximation of the store's
ranking, so compare it with itself over time, not with other tools.

## Scoring

Relevance comes first: a word the app doesn't deliver on brings installs that
churn and reviews that hurt. Score each candidate:

| Column | Values | How |
|---|---|---|
| `relevance` | 1 to 5 | would someone searching this be glad to find this app? |
| `suggest` | yes / no / blank | did the store's autocomplete offer it, when you could check |
| `volume` | a number, or `no data` | only with `volume_source` filled in |
| `difficulty` | low / mid / high | how strong are the first five results? Big brands with 100k+ ratings: high |
| `rank` | a number, or blank | from the search API above, per country |

Pick in this order: relevance 4 or 5, then words competitors put in their
titles, then low difficulty. A word at relevance 3 or less waits, whatever its volume.

## Placement, Apple

1. **Title:** the brand, then the one phrase the app is about.
   `Brand: Main Thing`. Lead with the word if the brand is unknown.
2. **Subtitle:** the benefit, carrying a second keyword. No word from the
   title.
3. **Keyword field:** the rest, highest first, until 100 characters are used.
   Singular, no spaces, no repeats.
4. Long phrases don't need to sit together: Apple combines words across the
   three fields, so `vocab` in the title and `flashcard` in the keyword field
   can rank for "vocab flashcard".

## More keyword space: extra localizations

A storefront reads more than one localization. Apple's list says which; for
example the US store reads English (US) and Spanish (Mexico), and several
English storefronts read English (UK) too. Each localization brings its own
100-character keyword field, title and subtitle. For an app that sells in
English, that is two or three times the keyword space, for one draft.

1. Read the current list on
   [Apple's localization page](https://developer.apple.com/help/app-store-connect/reference/app-store-localizations/):
   it changes.
2. For each storefront that matters, list the localizations it reads that
   the app doesn't have yet.
3. Draft them with the next-best keywords: none repeated from the
   localizations the same storefront already reads, since a word counts once.
   Title and subtitle can stay the same as the main language.
4. The founder approves the set like any other change.

## Placement, Google Play

1. **Title:** the brand and the main phrase, no banned claims.
2. **Short description:** the benefit, with the second phrase, in a sentence.
3. **Full description:** the main phrases in the first lines, then each one
   again where it reads naturally. Never a block of keywords.

## Review the list

Each quarter, and after each change's day 14 read: drop words the app didn't
rank for after two changes, promote words that rose, and look again at
autocomplete, which follows the season.
