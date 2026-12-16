# Product Hunt: the first hours

What decides a Product Hunt launch, the numbers to aim for, and where the first supporters come
from. Read it before booking a date (the **Dated spots** row in `shiplist.md`), and again the
week before. Fact-checked against Product Hunt's own pages and Hacker News on 16 December 2026;
what couldn't be checked says so.

## How the day works

- A launch goes live at 12:01 AM Pacific on the scheduled date, and runs that Pacific day.
  12:01 AM PT is 08:01 UTC in winter, 07:01 UTC in summer.
- **Featured** means Product Hunt's team picked the launch for the homepage leaderboard. It's an
  editorial decision: meeting the featuring guidelines doesn't guarantee a spot.
- A launch that isn't featured is still live, but only reachable through its own link and the
  "See all of today's products" button. Expect little or no traffic from Product Hunt itself:
  it multiplies an audience you bring, it doesn't create one.
- Since 2023 Product Hunt has randomized the homepage order and hidden vote counts for the first
  4 hours (PT), to spread early exposure among featured launches. Its current pages don't
  mention it, so check before relying on it.
- Rank isn't votes alone: Product Hunt ranks on upvotes, comments, time since launch and other
  signals, and one upvote doesn't always equal one point.

## The first hours decide the day

On one December 2026 weekday board (35 featured products), last place had 65 points, 25th had
75 and 1st had 325. The four solo makers on it, one maker each and no company audience behind
them:

| Points at 01:00 PT | Points at the end of the day |
|---|---|
| 66 | 95 |
| 57 | 89 |
| 56 | 92 |
| 57 | 75 |

All four had 56 to 66 points an hour in, 61 to 76% of their day; the other 23 hours added 18 to
36. With vote counts hidden and the homepage shuffled at that hour, those points came from people
the makers had lined up, not from strangers browsing. It's one day and four launches, not a law,
but the shape is clear: a launch that starts at zero has nothing for the rest of the day to
multiply.

Aim for, as a solo maker:

| | |
|---|---|
| Points at 01:00 PT | 55 or more |
| Points by the end of the day | that day's last featured place, about 65 on the weekday above |
| People told at 12:01 AM PT | 80 to 100 who would really try it; well under all of them act |

Fewer than about 60 people you can reach on the night? Postpone, and spend the weeks building
them (below). The warm circle row in `shiplist.md` (20 to 50 names) is the floor for any
flagship; Product Hunt needs the larger number.

## Whose support counts

- **Real people with real history.** Product Hunt says upvotes from established, active members
  earn far more points than those from brand-new or low-quality accounts. Its staff gave an
  example: a recently created Gmail account with no history counts for 0 points.
- **Never ask for upvotes**, never trade them, never buy them. The Community Guidelines list
  asking for upvotes and incentivizing them as spam; penalties go up to removing the launch or
  suspending the account. Product Hunt says it has systems to neutralize vote gaming and won't
  say which signals it watches.
- **The ask that works:** "it's live, try it and tell me what's broken". People who try it
  upvote and comment on their own, and comments count toward the rank too.

## Where the first supporters come from

Ranked by how much they help on the night:

1. **The founder's circle and the product's users.** Friends who build, past colleagues, users of
   earlier products, the waitlist. The most reliable first hours.
2. **Communities of the tool the product plugs into.** A Claude Code tool goes to the Claude
   developer Discords; a Figma plugin to Figma's community; and so on. These people want the
   product, and many have Product Hunt accounts with history. Join weeks before and take part;
   a first post on launch day reads as spam.
3. **Founder groups built for mutual support:** the
   [Product Hunt Support Group](https://www.producthunt.com/discussions/product-hunt-support-group-100-makers-supporting-each-other)
   (a shared sheet of 100+ makers: ask for feedback, not votes), the
   [Indie Hackers Discord](https://discord.com/servers/indie-hackers-1422168949147045921),
   [MicroConf Connect](https://microconf.com/connect) ($49 a month or $499 a year,
   hand-vetted, mostly bootstrapped SaaS founders), [WIP](https://wip.co/posts/wip-is-now-invite-only-and-free-c9wkua)
   (invite-only: a member has to invite you).
4. **Launch boards with their own community**, as launches of their own on other days: Peerlist
   Launchpad, Uneed.
5. **Subreddits**, in the weeks before. r/SideProject, r/indiehackers and r/buildinpublic take
   progress posts; bigger founder subreddits (r/SaaS, r/startups, r/Entrepreneur) limit
   self-promotion to set threads or a few mentions. Rules change often and couldn't be checked
   here: read each sidebar first. Never post the same text in several at once.

## Mistakes that cost launches

- **Building on launch day.** Freeze the product the day before. A fix that ships after the day
  ends never reaches the people who tried it on the day. Launch day is for replies and posts.
- **Counting on a hunter instead of people.** Product Hunt says to hunt your own product: who
  posts it doesn't affect ranking. What a famous hunter used to bring is an audience, and that
  has to come from your own circle now.
- **Not looking at 12:01 AM PT.** Open the launch from a logged-out browser: is it live, is it
  on the homepage? Anything wrong, write to Product Hunt support that hour, not the next day.
- **The audience can't use it.** A launch day brings people on Windows, Linux and phones. A
  macOS-only or desktop-only product loses them before they read the page: give the rest
  something to do (a waitlist, a demo video), and lean on channels where the users are on the
  right platform.
- **A Show HN from a new account.** Hacker News's spam filters kill some posts and comments from
  new accounts, and a killed maker comment is invisible to most readers. Comment there for weeks
  first. Never Show HN and Product Hunt on the same day: each needs you present all day.
- **Claiming "featured" when it wasn't.** Say "on Product Hunt", or use Product Hunt's own badge.
- **Jargon in the tagline.** "BYOK", "MCP", "agentic": write the benefit a newcomer understands.
- **A still thumbnail, maybe.** On the board above, 4 of the top 5 had an animated thumbnail.
  One day's board, so a hint, not a rule.

## Seeing where visitors came from, without a tracker

If the site has no analytics, the server's HTTP logs still show it: link-preview bots fetch the
page minutes after a link is posted. Match their exact tokens (Twitterbot for X, redditbot,
Slackbot, Discordbot, TelegramBot, LinkedInBot, WhatsApp, facebookexternalhit); a loose match on
"WhatsApp" can catch real Android users. Count as real visitors the browsers that also load the
page's fonts or images; most plain page loads are bots.

## Relaunching

- Less than two months since the last launch: you need a relaunch request, which the team
  reviews. After that, submit as usual.
- The update has to be major: big new features, a new platform, a significant redesign or new
  version, a pivot. Small fixes, minor UI tweaks or a new pricing plan usually aren't enough.
- Changing the URL to get around the two-month window gets the launch removed.

## After the day

In the Log, write the points at 01:00 PT and at the end, the rank, whether it was featured, the
last featured place that day, and the visitors Product Hunt alone sent. The next launch plans
against those numbers.

## Sources

- [Launch FAQ and myths](https://help.producthunt.com/en/articles/17734646-8-launch-faq-and-myths): launch time, featuring, vote weighting, hunters, ranking signals
- [Relaunch your product](https://help.producthunt.com/en/articles/17734411-7-relaunch-your-product), November 2026
- [Community guidelines](https://help.producthunt.com/en/articles/3615694-community-guidelines): asking for upvotes, penalties
- [Vote selling on Product Hunt](https://www.producthunt.com/p/producthunt/vote-selling-on-product-hunt): staff on 0-point votes and gaming
- [Extended leaderboard randomization](https://www.producthunt.com/p/general/changelog-april-20-2023-release-notes-extended-leaderboard-randomization), April 2023, and [Let's talk about spam](https://www.producthunt.com/stories/let-s-talk-about-spam)
- [Tell HN: new accounts' posts appear auto-killed](https://news.ycombinator.com/item?id=43278249), with the moderator's answer, and the [HN FAQ](https://news.ycombinator.com/newsfaq.html)
- The board numbers: Product Hunt's daily leaderboard and the launches' hourly points, 15 December 2026
