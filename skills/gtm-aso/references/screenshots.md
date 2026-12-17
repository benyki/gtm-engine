# Screenshots

Search results show the icon, the title, the subtitle and the first three
screenshots. For most people, that is the whole decision.

## What to show

1. **One benefit per screenshot,** in the order a new user would care: the
   main promise first, then the two strongest reasons, then the rest.
2. **A two-part headline:** a verb that says what the user does (`TRACK`,
   `REMEMBER`, `SPLIT`), then what they get (`EVERY WORD YOU LEARN`). Short
   enough to read at thumbnail size: about 6 words, 3 lines at most. Put a
   main keyword in it when it reads naturally: some ASO tools report Apple
   now reads screenshot text for search (Apple hasn't confirmed it), and the
   words help conversion either way.
3. **The real app on the screen.** A simulator capture of the screen that
   proves the headline. Apple rejects screenshots that don't show the app in
   use (guideline 2.3.3), and a mock that the app can't match loses the
   install a minute later.
4. **The same background and type across the set,** so the three in search
   results read as one strip.
5. **No prices, no "free", no ratings or awards** you can't show proof for,
   and no other platform's devices.

## The free compositor

`scripts/screenshots/compose.py` makes an upload-ready screenshot from a
simulator capture: the headline, the phone with the capture on its screen,
cards lifted off the screen, a soft shadow, a faint pattern. No image model,
no account, no cost. It needs Python 3 and Pillow.

One screenshot:

```bash
python3 <skill>/scripts/screenshots/compose.py \
  --bg "#1F6FEB" --verb "Remember" --desc "every word you look up" \
  --screenshot raw/01-home.png --output screenshots/out/01.png \
  --device "iPhone 17 Pro Max - Silver" --pattern grid \
  --lift 116,1110,204,140 --lift 920,1124,280,136
```

The whole set, from `screenshots/plan.csv` (one row per screenshot, columns
`file,verb,desc,screenshot,bg,lift`, paths relative to the CSV, several lifts
separated by `;`, the cell in quotes or with spaces instead of commas:
`"116,1110,204,140;920,1124,280,136"`). Options on the command line apply to
every row:

```bash
python3 <skill>/scripts/screenshots/compose.py --plan screenshots/plan.csv \
  --device "iPhone 17 Pro Max - Silver" --pattern grid
```

Then a side-by-side preview to show the user before anything is uploaded:

```bash
python3 <skill>/scripts/screenshots/showcase.py --screenshots screenshots/out/0{1,2,3}.png --output screenshots/out/showcase.png
```

### The phone

- **A real frame (best).** [Koubou](https://github.com/bitomule/koubou)
  (MIT) downloads photoreal Apple device frames to `~/.koubou/frames/`:
  `pip install koubou`, then `kou setup-frames`. Pick one by name with
  `--device` (`kou list-frames` lists them; match the capture's device, a Pro
  Max capture in a Pro Max frame). The frames stay on your machine; check
  their terms in Koubou's repo before publishing.
- **Any frame image** with a transparent screen: `--frame-png path.png`. The
  screen is found automatically.
- **A drawn phone**, when there is no frame: real proportions, side buttons,
  the Dynamic Island with its lens. `--frame black|natural|white`. Simulator
  captures don't include the island, so it is drawn; if a capture already
  shows one, pass `--no-island`.
- `--fit full` (default) puts the phone right under the headline, running
  just off the bottom; `--fit bleed` keeps it at a fixed width and lets more
  of it run off.

### Lifted cards

The look that sells a card-based screen: two or three cards from the capture
float off the phone, bigger, tilted, with a shadow, while the screen behind
stays whole. Give each card's box on the capture's own pixels:
`--lift x,y,w,h[:angle[:scale]]`. Defaults: 1.8 times bigger, tilted 4.5 to 6
degrees away from the phone's centre, hanging about 30% past the frame but
still covering its own place, so it is never seen twice.

Finding the boxes is your job, not the founder's: render the capture with a
labelled grid, look at it, and read each card's box off it.

```bash
python3 <skill>/scripts/screenshots/grid.py raw/01.png --output /tmp/01-grid.png
```

Lift only complete cards that prove the headline, at most three, never over
the top quarter where the headline sits. In a plan, write the boxes with
spaces (`116 1110 204 140;920 1124 280 136`) so the CSV needs no quotes.

### Size, background, font

| `--size` | Pixels | For |
|---|---|---|
| `iphone-6.9` (default) | 1290 × 2796 | the required iPhone set |
| `iphone-6.9-large` | 1320 × 2868 | the same set, at the largest size |
| `iphone-6.9-small` | 1260 × 2736 | the same set, at the smallest size |
| `iphone-6.5` | 1242 × 2688 | the optional 6.5" set |
| `play-phone` | 1080 × 1920 | Google Play phone screenshots |

`--pattern grid|dots` adds a faint pattern in a lighter tone of `--bg`.
`--fg` sets the headline colour.

**The brand, from the repo.** Without `--font`, the script uses the heaviest
font the project already ships (Black, ExtraBold, Heavy), then common system
fonts, and says which it used. Take `--bg` from the app's theme file or app
icon, not a default; offer the founder two or three colours only if the app
has no clear one.

**The captures are yours to take,** per locale, so a German headline sits
over German UI:

```bash
xcrun simctl boot "iPhone 17 Pro Max"
xcrun simctl status_bar booted override --time 9:41 --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3
xcrun simctl launch booted <bundle id> -AppleLanguages "(de)" -AppleLocale de_DE
xcrun simctl io booted screenshot raw/de/01.png
```

Reach each screen with the app's deep links or a launch argument the app
reads; if it has neither, add one behind a debug flag rather than tapping by
hand. Fill the screen with realistic content, never personal data. Check each
tool's `--help` first. For Google Play, capture on an Android emulator
(`adb exec-out screencap -p > raw/01.png`): an iOS status bar on a Play
screenshot shows another platform, which Google rejects. On `play-*` sizes
the script draws an Android-style phone and refuses iPhone frames.

## Localized sets

One `plan.<locale>.csv` per language, with captures taken in that language
(above): the headline and the UI change together. Translate the headline for
meaning, not word for word, and check the longest language first: German and
French run long, and the script warns past 4 lines.

## Going further

An image model can add depth or elements breaking out of the frame. It is
optional, it costs per image, and it can change the text: compare its output
with the plain version before using it, and keep the plain one as the
fallback.

The compositor is adapted from
[claude-skill-aso-appstore-screenshots](https://github.com/adamlyttleapps/claude-skill-aso-appstore-screenshots)
by Adam Lyttle (MIT), keeping only its deterministic, model-free stage.
