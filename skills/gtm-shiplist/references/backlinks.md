# Backlinks setup

Easy backlinks to the landing page: high-authority sites where a profile, page or post,
free on most of them, can carry a link to the product. Do them once, around launch day (the
**evening, optional** row in `shiplist.md`). They help search and discovery, not
day-one traffic.

DR is the Ahrefs Domain Rating as last quoted. It moves; check it in Ahrefs if it
matters.

| Site | DR | Where the link goes |
|---|---|---|
| [chromewebstore.google.com](https://chromewebstore.google.com) | 99 | Website field of a Chrome extension listing. Only if the product ships an extension; one-time developer registration fee |
| [pages.github.com](https://pages.github.com) | 96 | A page hosted on `<user>.github.io` (docs, changelog, a mirror) linking to the product |
| [climate.stripe.com](https://climate.stripe.com) | 94 | The public climate page Stripe gives a business that joins Stripe Climate. Needs a Stripe account, and joining means giving a share of revenue |
| [medium.com](https://medium.com) | 94 | Profile bio, and a post about the build |
| [behance.net](https://www.behance.net) | 92 | A project showing the product's design, plus the profile website field |
| [about.me](https://about.me) | 92 | Profile page |
| [linktr.ee](https://linktr.ee) | 92 | Link-in-bio page |
| [crunchbase.com](https://www.crunchbase.com) | 91 | Company profile, website field |
| [dribbble.com](https://dribbble.com) | 91 | A shot of the product, plus the profile website field |
| [dev.to](https://dev.to) | 90 | Profile website field, and the build story post |
| [producthunt.com](https://www.producthunt.com) | 90 | Product page, done on launch day |
| [gumroad.com](https://gumroad.com) | 90 | Profile or product page |
| [carrd.co](https://carrd.co) | 89 | A free one-page site on `<name>.carrd.co` |
| [hashnode.com](https://hashnode.com) | 88 | Profile and a blog post |
| [substack.com](https://substack.com) | 88 | Publication about page, and a post |
| [mssg.me](https://mssg.me) | 88 | Link-in-bio page |
| [taplink.cc](https://taplink.cc) | 86 | Link-in-bio page |
| [indiepa.ge](https://indiepa.ge) | 67 | Indie maker page listing the founder's products |

## How to run it

- **The founder creates the accounts and pastes.** The agent drafts the name, the
  one-line description and the bio once, from the Pitch block in `shiplist.md`, and
  reuses them everywhere, the same on every site.
- **Use the one link everyone gets**, with `?utm_source=<site>` so any visits show
  up per source.
- **Skip what doesn't fit**: no extension, no Chrome Web Store; no design work to
  show, no Behance or Dribbble.
- **Many profile links are nofollow.** They still get the product found and indexed;
  don't spend more than a few minutes on any one site.
- Log each live page URL under **Log** in `shiplist.md`.

## Get cited by AI tools

Assistants answer from search indexes, so a new site has to be in the ones they read.
Do these in order, right after the site is live. Source:
[@arthuryuzbashev](https://x.com/arthuryuzbashev/status/2130051524709716296), Dec 2026;
the notes are what we checked ourselves.

| # | Do | Where | Notes |
|---|---|---|---|
| 1 | Submit the site to Brave Search | <https://search.brave.com/submit-url> | Claude's web search is reported to run on Brave's index. It is a crawl request, not a guarantee, and Brave has no webmaster console to check it in |
| 2 | Add the site to Bing Webmaster Tools, submit the sitemap, turn on IndexNow | <https://www.bing.com/webmasters>, <https://www.bing.com/indexnow/getstarted> | Bing's index feeds ChatGPT search, Copilot and Yahoo. IndexNow: a key file at the site root, then POST each new or changed URL. Bing, Yandex, Naver, Seznam and Yep take it; Google does not |
| 3 | Reddit | the subreddit row in `shiplist.md` | Every assistant reads Reddit. The launch post counts; so do honest answers in threads where people ask for a product like this. Rules in `launch-announcement/references/reddit.md` |
| 4 | Check the product in Yahoo Scout | <https://scout.yahoo.com> | Yahoo's answer engine. It has no submit form: it reads Bing's index, so step 2 is the work. Ask it the question the product answers and see what it cites |
| 5 | AEO articles | the product's own blog or docs | AEO is answer engine optimization. One page per question a buyer would ask an assistant ("best X for Y", "X vs Z", "how to do Y"), the answer in the first two sentences, then the detail. Skill: `gtm-seo`. After launch day, not on it |
| 6 | Backlinks | the table above | |

Steps 1 and 2 take about 15 minutes and are the agent's to prepare: the founder signs in
and verifies the domain. Log what was submitted, with the date, under **Log** in
`shiplist.md`.
