# Store rules

Every limit and rule this skill checks, with where it comes from. Stores
change their rules: when one of these looks wrong against App Store Connect
or Play Console, the console wins, and this file gets fixed.

## Apple App Store

| Field | Limit | Indexed for search | Notes |
|---|---|---|---|
| App name (title) | 30 | yes, the strongest | unique; no prices, no competitor names |
| Subtitle | 30 | yes | no claims you can't back |
| Keyword field | 100 | yes, hidden | commas, no spaces; per localization |
| Promotional text | 170 | no | changes without a review |
| Description | 4,000 | no | written to convert, plain text |
| What's New | 4,000 | no | required after the first version |
| In-app purchase name | 35 | yes | shows in search |

- **Each word counts once** across title, subtitle and keyword field. A
  repeated word wastes characters and ranks no better.
- **Keyword field:** `word,word,word`. Singular forms: Apple matches the
  plural. No "app", no category name, no app name (the title already holds
  it), no competitor brands (guideline 2.3.7).
- **The 100 is characters, not bytes,** in App Store Connect's own
  validator, for Chinese, Japanese, Korean and Arabic too, whatever the help
  page says. Check the counter in App Store Connect before submitting.
- **Each localization is its own set of 100,** and some storefronts index
  more than one localization (the US store reads English (US) and Spanish
  (Mexico), for example). Apple's list of which storefront reads which
  localization changes; check it on the
  [App Store Connect help page](https://developer.apple.com/help/app-store-connect/reference/app-store-localizations/)
  before using a second localization for more keywords.
- **Screenshots:** 1 to 10 per device. The 6.9" iPhone set is required:
  1260 × 2736, 1290 × 2796 or 1320 × 2868 portrait. The 13" iPad set is
  required for iPad apps: 2064 × 2752 or 2048 × 2732. PNG or JPEG, no
  transparency.
- **App previews:** up to 3, 15 to 30 seconds, autoplay muted.
- **Product page tests** (A/B): up to 3 treatments against the original, one
  test at a time, up to 90 days. Icons, screenshots and previews only: the
  title, subtitle and keywords can't be tested this way.
- **Custom product pages:** up to 70, each with its own screenshots,
  promotional text and deep link, reachable from ads and, since 2025, from
  organic search through keywords assigned to them.
- **Review prompts:** `SKStoreReviewController` shows at most 3 times in 365
  days, and the system decides when.

Metadata that gets an app rejected (App Review Guidelines 2.3): hidden or
misleading features, undisclosed in-app purchases, screenshots that don't
show the app in use, keyword stuffing with trademarks or prices, another
platform's name or imagery, a generic What's New for a big change.

## Google Play

| Field | Limit | Indexed for search | Notes |
|---|---|---|---|
| Title | 30 | yes, the strongest | |
| Short description | 80 | yes | visible without expanding |
| Full description | 4,000 | yes | read as natural language |

- **Banned in the title, icon and developer name:** emoji, all caps (unless
  it's the brand), "best", "top", "#1", "free", "no ads", calls to action
  ("download now"). The short description has the same bans on claims and
  calls to action.
- **The full description is indexed,** and Google reads it as language:
  repeat the important words where they read naturally, never in a list.
- **Screenshots:** 2 to 8 per device, at least 320 px a side, the long side
  at most twice the short one (1080 × 1920 is the safe phone size), PNG or
  JPEG with no transparency, 8 MB each.
- **Feature graphic:** 1024 × 500 exactly. Required for featuring.
- **Store listing experiments:** up to 3 variants, run at least 7 days.
  Unlike Apple, the descriptions can be tested.
- **Android vitals:** a user-perceived crash rate over 1.09% or ANR rate over
  0.47% lowers the app's visibility. A listing can't fix that.

## Where the leading ASO skills disagree

Three widely used agent skills were read for this file (Corey Haines'
[`aso`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/aso),
Appeeky's [`aso-skills`](https://github.com/appeeky/aso-skills),
alirezarezvani's
[`app-store-optimization`](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/app-store-optimization)).
They agree on everything above. Where they don't, this skill takes the
stricter side:

| Question | The split | This skill |
|---|---|---|
| Play keyword density | 2 to 3%, or up to 5% | no target: write it to read well, never a list |
| "free" in the keyword field | banned, or a modifier to add | banned |
| A keyword score | volume-led, or relevance-led | relevance first, see `keywords.md` |
| Search volume | a paid API, your estimates, or "none" | only with a named source, else "no data" |

## Sources

- [Apple: product page](https://developer.apple.com/app-store/product-page/),
  [search](https://developer.apple.com/app-store/search/),
  [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications/),
  [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play: metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842),
  [preview assets](https://support.google.com/googleplay/android-developer/answer/9866151),
  [Android vitals](https://developer.android.com/topic/performance/vitals)
