# Paolo Bonaccorsi, Real Estate

The website for Paolo Bonaccorsi, a real estate salesperson serving Fremont and
the East Bay.

**Live:** https://somehippie.github.io/paolo-bonaccorsi-re/

## About

A small static site, a one-offer homepage plus Buying, Selling, Options and
Fremont pages, built on the shared Paolo Bonaccorsi design system, "re" flavor. Its character comes from the East Bay itself: drafting film,
survey ink and the gold of the hills in summer.

| | |
|---|---|
| Typeface | Public Sans, the US civic typeface, with tabular figures for licence numbers |
| Ground | Faceplate grey in light, charcoal in dark, shared with the Small Tech LLC site |
| Accent | A sky blue taken from the Small Tech LLC hero photo, darkened for contrast in light mode; used for links, the primary button and the focus ring |
| Mark | The ridge line in summer-hills gold (`favicon.svg`), used only for the mark |
| Signature component | The TitleBlock: the licence and broker disclosure, drawn like the title block on a survey drawing |

Corners follow meaning: square for records like the TitleBlock, 3px for buttons,
6px for panels. There are no shadows; depth comes from stepping paper, surface
and surface-2.

## Licensing disclosure

The site carries the required California DRE disclosures:

- Paolo Bonaccorsi, DRE #02339106
- American United Mortgage Corp, DRE #01864229

Both numbers link to the DRE public lookup, in the top bar and in the TitleBlock
in the footer, on every page. If either number or the brokerage affiliation
changes, update every page and `404.html`, then redeploy. These are regulatory
details, not decorative copy.

## Stack

No build step, no dependencies, no framework. Five HTML pages plus the design
system's stylesheets, one page stylesheet (`site.css`) and one script
(`site.js`) for the calculators, checklists, map, email composer and theme switch.

| | |
|---|---|
| Fonts | Public Sans, via Google Fonts |
| Hosting | GitHub Pages, deployed from `main` at root |
| Theming | CSS custom properties, light and dark, following the system preference; a switch in the masthead overrides it, remembered in `localStorage` |

## Structure

```
index.html               homepage: the free plan, four doors, recent work, contact
buy/ sell/ options/      one page each, each ending with the same offer
fremont/                 the town map and the market snapshot
404.html                 not-found page with the navigation
site.css, site.js        page styles, and the script for calculators, checklists, map and contact
hills.jpg                hero photo; outlook-dining.jpg the recent-work photo (each with a 640px copy)
design/tokens.css        design system tokens and type styles (generated, do not edit)
design/components.css    flavor roles, Button and TitleBlock styles
design/components/       usage notes and examples for Button and TitleBlock
```

## Local development

Serve the folder and open it in a browser; links between pages need a server.

```bash
python -m http.server 8000
# then visit http://localhost:8000
```

## Deploying

Pages rebuilds automatically on every push to `main`. A deploy takes roughly
thirty seconds. The CDN caches for ten minutes, so hard-refresh when verifying a
change.

## Accessibility

Every text colour is checked against its background and meets WCAG AA at
minimum in both themes. Keyboard focus shows a solid 2px sky-blue outline.
The pages have no scroll animations, so there is no motion to reduce.

## v3: one offer up front, tools one click deeper

**Promoted to the homepage on Dec 14, 2026.** The root pages are now v3. `v3/` and `v2/` are leftover folders: since Dec 19, 2026 their pages are noindex stubs that forward to the live pages, so old preview links still land somewhere current. Delete the folders when convenient.

The one-page site didn't point to one core service, and most visitors skim. v3 leads with one offer, a free move plan (one conversation; the visitor leaves with their numbers, their options and their next three steps, in writing), and moves the tools onto their own pages. The calculators, steps, map, snapshot and recent work are the live site's own blocks, carried over with their headings fitted to the new pages and the rates refreshed to December 10.

| Page | What's on it |
|---|---|
| `index.html` | The offer and one button, how the free plan works in three steps, four doors to the pages below, who you'll work with, the recent sale, and the email composer |
| `buy/` | Monthly cost calculator (30-year, 15-year, 7-year ARM) with save and compare, the buyer steps and checklist, what I do for buyers |
| `sell/` | Net proceeds calculator, the seller steps and checklist, what I do for sellers, the recent sale |
| `options/` | Down-payment programs, the 7-year ARM, co-buying, ADUs and 2 to 4 units, and the tax rules for sellers; each card shows its key facts, with who it fits, the fine print and the sources folded under Details and sources |
| `fremont/` | The town map with its history, and the market snapshot |
| `404.html` | The not-found page with the navigation and links to the four pages |

The recent-work card on the homepage and the Selling page carries Paolo's own photo of the 6035 Outlook Ave dining room (`outlook-dining.jpg`, with a 640px copy). The room keeps the colored lighting it had; the garden seen through the back door is brightened in natural colors, and the power cord on the floor by the fridge and a paper sign on the window are retouched out. No location data is in the files.

Because objects were removed, the caption says the photo is digitally altered, names the light edits, and links the unaltered photo (`outlook-dining-unaltered.jpg`). Only the edited photo shows on the page; visitors open the original by clicking. California Business and Professions Code section 10140.8 (AB 723, in effect since January 1, 2026) requires this for edited images in real estate advertising. Any photo with objects added, removed or changed needs the same note beside it and a link to the original; changes to lighting, color, white balance, exposure, cropping or straightening alone do not.

Every inner page ends with the same offer. Old links keep working: a `#numbers?...` link opens the matching calculator page, and `#area`, `#services`, `#process`, `#work`, `#saved` and `#town-...` on the homepage forward to where those sections live now. A calculator link the visitor ran can ride along in the email from the homepage.

### Promotion

Done with `python v3/promote.py`, which wrote the pages to the root with their paths moved up a level, dropped the noindex lines, and replaced `site.css`, `site.js` and `404.html`. From here on, edit the root pages.

### Refresh list

| What | Where it lives | Source | When |
|---|---|---|---|
| County and Bay Area medians, county sales change, California days to sell | `.snapshot` in `fremont/index.html`, its "Prices:" line, and the one-sentence summary above the figures (`.snapshot-lede`) | C.A.R. monthly Home Sales and Price Report | Monthly, after C.A.R. publishes (mid-month) |
| 30- and 15-year rates | `.snapshot` in `fremont/index.html`; the rate field and its help text in `buy/index.html`; `RATES` and `RATE_SRC` in `site.js`; the 7-year ARM card in `options/index.html` | Freddie Mac Primary Mortgage Market Survey | With the monthly refresh |
| 7-year ARM (7/6) rate | `.snapshot`; `RATES.arm7` and `RATE_SRC.arm7` in `site.js`; the 7-year ARM card and the `rate=` in its "Try it" link in `options/index.html` | Mortgage Research Center averages, reported by Fortune | With the monthly refresh |
| Example price | `b-price` and `s-price` values and help text in `buy/` and `sell/` | The C.A.R. county median | With the monthly refresh |
| Property tax default | `b-tax` value and help text in `buy/index.html` | Alameda County, tax rate area 12-013 | Each July |
| Options facts | `options/index.html`: the "as of" date in the intro, each card's Status row and its sources | CalHFA, AC Boost, City of Fremont, Fannie Mae, IRS, Board of Equalization | Quarterly, and whenever a program opens or closes (Dream For All, AC Boost) |
| Recent-work status | The Status record on the 6035 Outlook Ave card, in `index.html` and `sell/index.html` (keep the two in step), and the Recent work line in the homepage's why-me row | Paolo | When the sale moves: in escrow, then closed |

### Skim pass (Dec 19, 2026)

Most visitors skim, so this pass cut and chunked the copy and moved detail one tap deeper, following Nielsen Norman Group's web-writing research (concise, scannable text tested 124% more usable combined) and its guidance on deferring secondary content on mobile.

| Change | Where |
|---|---|
| Each Options card leads with its one or two key facts (status, how much, the deadline); who it fits, the fine print and the sources fold under Details and sources. Printing opens every fold | `options/index.html`, `site.css` (`.opt-facts`, `.opt-more`), `site.js` (beforeprint) |
| The recent-work card gained a Status record: four records, two by two on tablets and one row on desktop | `index.html`, `sell/index.html`, `site.css` |
| Shorter copy: the four homepage doors, the About paragraphs, two buyer steps, the financing card, the Options intro note, the Fremont intro and town paragraph | All five pages |
| The seller services card became three labelled rows: pricing, prep, marketing | `sell/index.html` |
| The market snapshot opens with one plain sentence; November C.A.R. figures and the December 17 rates | `fremont/index.html`, `buy/`, `sell/`, `site.js` |

| Measured locally at 390px | Before | After |
|---|---|---|
| Options page, words shown before any tap | 1,233 | 771 |
| Options page height | 11,354 px (13.5 screens) | 8,273 px (9.8 screens) |
| Fremont page, words on the first screen | 134 | 106 |
| Homepage words | 465 | 449 |

### Value at a glance (Dec 19, 2026)

Goal: a buyer, seller or industry professional who skims the first screen knows who Paolo is, why him, and how to reach him. NAR's 2026 Profile found 75% of buyers interviewed only one agent and 40% found theirs through a referral, so the site has to confirm a referral fast; buyers' top reasons for picking an agent are experience, honesty and reputation (NAR 2025 Generational Trends), and Nielsen Norman Group finds a page has about 10 seconds to make its value clear.

| Change | Where |
|---|---|
| The hero lede names Paolo first: a Fremont native and licensed agent | `index.html` |
| A why-me row under the offer: Fremont native, Numbers first, Recent work, Quick replies. Before the photo on phones, across the hero's foot on desktop | `index.html`, `site.css` (`.hero-proof`) |
| "Get my free plan" is the last item in every page's header, as the primary button (hidden on the homepage below 960px, where the hero's button sits right under it) | Every page and `404.html`, `site.css` (`.nav-cta`) |
| A reply promise: within one business day, in the why-me row, the contact intro and every closing offer | `index.html` and the four inner pages |
| An optional phone field in the email composer; the number goes only into the visitor's own email | `index.html`, `site.js` (composer) |
| One key phrase per block in full ink: the plan steps, the About, the reply promise | `index.html`, `site.css` |
| The search and share description leads with who | `index.html` |

The background line names the role without employers: "most recently as a technical program manager". Keep the reply promise only while it holds; if replies slow down, change it in all six places at once.

### How v3 was built

Designed and built by Claude Opus 5.5 (Anthropic) in a Cowork session on December 13, 2026, from Paolo's brief (one core service up front, tools deeper, for visitors who skim) and a research pass: Nielsen Norman Group's F-pattern and scrolling studies, NAR's 2026 Profile of Home Buyers and Sellers, agent-site conversion guidance, and the program and tax sources cited on the Options page.

| Measured locally in Chromium at 390px | Live homepage | v3 homepage |
|---|---|---|
| Page height | 13,298 px | 5,919 px |
| DOM elements | 1,275 | 208 |
| HTML, page CSS and JS, gzipped | 40.8 KB | 20.4 KB |
| Requests, excluding font files | 7 | 7 |
| Cumulative layout shift | 0 | 0 |
| Colour pairs below WCAG AA, light and dark | 0 | 0 on all six pages |
| Console errors | 0 | 0 on all six pages |

## v2 preview

**Promoted to the homepage on Nov 27, 2026.** The root files (`index.html`, `site.css`, `site.js`, `og.png`, `404.html`) are now the live site. `v2/` is a leftover noindex copy at https://somehippie.github.io/paolo-bonaccorsi-re/v2/ and can be deleted; edit the root files from here on.

A next-generation version of the same page, built on the same design system: no new colours, fonts, sizes, spacing values or radii, no shadows, gradients or scroll effects. Everything is static and runs in the visitor's browser. Nothing a visitor types leaves the page.

| Addition | What it does |
|---|---|
| Fremont is five towns | A survey-style schematic map of the five towns that became Fremont in 1956. Each label is a button; picking one draws its outline and shows sourced facts. That outline is the page's one motion moment, and it respects reduced motion. |
| Run the numbers | Buying (monthly cost) and selling (estimated proceeds) calculators, shareable links (`#numbers?...`), save-to-compare, and print layouts that carry the DRE disclosures. |
| Where the market stood | A dated, sourced snapshot: C.A.R. county and regional figures, Freddie Mac rates. |
| How it works now | The post-2024 path for buyers and sellers, including the written buyer agreement, with checklists saved in the visitor's browser. |
| Contact | Writes the email in the visitor's own mail app, with an optional link to their calculator numbers. |
| Under the hood | JSON-LD (`RealEstateAgent`), an Open Graph image generated from the ridge mark (`v2/og.py`), a skip link, no-JavaScript fallbacks, and a custom 404 page ready for promotion (`v2/404.html`). |

### Promote v2 to the homepage

```
python v2/promote.py
```

It copies the v2 files to the root, rewrites the `../` paths, removes the preview's noindex line and points the link-preview image at the root. Then check `index.html` at 390px and 1280px in light and dark, delete `v2/`, and commit.

### Refresh the market snapshot monthly

| What | Where it lives | Source |
|---|---|---|
| Alameda County and Bay Area medians, county sales change, California days to sell | `.snapshot` in `index.html` | C.A.R. monthly Home Sales and Price Report, county table |
| 30- and 15-year rates | `.snapshot`, the rate field and its help text in `index.html`, `RATES` in `site.js` | Freddie Mac Primary Mortgage Market Survey, weekly |
| 7-year ARM (7/6) rate | the `.snapshot` record and `RATES.arm7` / `RATE_SRC.arm7` in `site.js` | Mortgage Research Center daily ARM averages (Fortune publishes them as "Current ARM mortgage rates report"); caps from Fannie Mae's Standard ARM Plan Matrix, plan 4928 |
| Example price | `b-price` and `s-price` values and their help text | The same C.A.R. county median |
| Property tax default | `b-tax` value and help text | Alameda County rate for tax rate area 12-013, new each fiscal year |

Change the "Updated" date in the snapshot when you do.

### If the brokerage changes

Update the broker's name and DRE number in the disclosure bar, the masthead lockup and the TitleBlock on every page and in `404.html`, in the About paragraph and the JSON-LD block on the homepage, and in the Financing context card on `buy/`, and update both DRE lookup links. A new palette goes in `design/tokens.css`, which is generated from the design kit.

### How this was built

Designed and built by Claude Opus 5.5 (Anthropic) in a Cowork session on November 27, 2026, from Paolo's brief, the design system, and a research pass: 2026 agent-site patterns, DRE advertising guidelines (RE 27), MLO endorsement rules, AB 2992 and the NAR practice changes, fair-housing language, and Fremont's history. The credit lives here rather than on the page, so a later model's refresh can be compared against the same baseline.

Baseline, measured locally in Chromium:

| | Live homepage | v2 |
|---|---|---|
| HTML, page CSS and JS, gzipped | 4.1 KB | 25.4 KB |
| Requests, excluding font files | 6 | 8 |
| Cumulative layout shift | 0 | 0 |
| DOM elements | 109 | 837 |
| Page height at 390px | 3,797 px | 11,715 px |
| Colour pairs below WCAG AA | 0 | 0 |
| Console errors | 0 | 0 |

## Rights

Copyright Paolo Bonaccorsi. All rights reserved.

This repository is public so the site can be served by GitHub Pages. That is not
an invitation to reuse the design or copy.
