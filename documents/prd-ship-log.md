# PRD: TJ's Ship Log — A Builder's Portfolio Site

## Overview

A static portfolio site that documents what I build, what I learn, what I read, and what I think about products. It serves as living proof that I'm a PM who ships, reflects, and develops taste — not just someone who writes specs for other people to build.

The site is generated from markdown files with YAML frontmatter. A Python build script reads those files, applies HTML templates, and outputs a deployable static site. Content lives in a folder structure that mirrors the site's information architecture. Updating the site means writing a markdown file and running `python build.py`.

---

## Audiences & Jobs to Be Done

| Audience | What they need | Time on site |
|---|---|---|
| **Me, weekly** | Low-friction way to log what I built and learned. Must feel like writing in Obsidian, not fighting a CMS. | 15-30 min to add an entry |
| **Hiring manager / collaborator** | Proof I can think clearly, ship things, and learn fast. Needs to land in 90 seconds. | 60-90 seconds |
| **Future me (portfolio career)** | A compounding body of evidence. Every entry is a node in a growing network that says "I've been doing this for years." | Ongoing |

---

## Site Architecture

```
Home (landing page — hero + latest from each section)
├── /projects/          Ship Log — what I've built
│   ├── /projects/{slug}/   Individual project page
│   └── index page with filterable cards
├── /thinking/          Product notes & observations
│   ├── /thinking/{slug}/   Individual note
│   └── index page, reverse chronological
├── /reading/           Books & canonical articles
│   └── Single page, grouped by status
├── /now/               What I'm focused on right now
│   └── Single page, updated monthly-ish
└── /about/             Who I am and why this site exists
    └── Single page
```

---

## Content Types & Frontmatter Schemas

### Projects (Ship Log)

Each project is a markdown file in `content/projects/`.

```yaml
---
title: "Twitter Bookmark Scraper"
slug: twitter-bookmark-scraper
date: 2025-02-10
status: shipped          # shipped | wip | idea
tags: [python, cli, api, obsidian]
tools: [claude-code, python, tweepy]
hero_image: twitter-scraper.png   # optional, in /static/images/
demo_url: ""             # optional, link to live demo or repo
repo_url: ""             # optional, link to GitHub
summary: "A CLI tool that pulls my Twitter bookmarks and saves them as tagged markdown files for use in Obsidian."
learning: "Pipeline architecture — extract, transform, load as distinct steps."
---

## What it does

(Free-form markdown body — as long or short as you want.)
Describe the what and why. Screenshots welcome.

## What I learned

Architectural lessons, things that surprised you, mistakes you made.
This is the section that demonstrates growth.

## What's next

Optional — where you'd take this if you had more time.
```

### Thinking (Product Notes & Observations)

Each note is a markdown file in `content/thinking/`.

```yaml
---
title: "Why Obsidian's Plugin Architecture is Brilliant"
slug: obsidian-plugin-architecture
date: 2025-02-12
tags: [architecture, developer-experience, obsidian]
type: product-note       # product-note | design-observation | opinion
summary: "Obsidian treats plugins as first-class citizens. Here's what other tools get wrong."
---

(Free-form markdown body. Can be 3 sentences or 3 paragraphs.
Short and opinionated > long and thorough.)
```

### Reading

Each book/article is a markdown file in `content/reading/`.

```yaml
---
title: "Inspired: How to Create Tech Products Customers Love"
author: "Marty Cagan"
slug: inspired-marty-cagan
date_added: 2025-01-15
date_finished: 2025-02-01    # empty if not finished
status: read                  # read | reading | want-to-read
type: book                    # book | article
rating: highly-recommended    # highly-recommended | recommended | basic
url: ""                       # optional, link for articles
summary: "The clearest articulation of why product discovery matters and how most companies skip it."
---

(Optional longer notes. Most entries will just have the summary line above.)
```

### Now Page

A single markdown file at `content/now.md`.

```yaml
---
title: "Now"
updated: 2025-02-13
---

What I'm focused on right now. Updated roughly monthly.

(Free-form markdown.)
```

### About Page

A single markdown file at `content/about.md`.

```yaml
---
title: "About"
---

(Free-form markdown. Who you are, the portfolio career thesis,
what this site is and why it exists.)
```

---

## Design Direction

**Aesthetic**: Clean, modern, intentional. Inspired by digital gardens and indie dev blogs but without the "under construction" vibe. Think: a well-organized workshop, not a pristine showroom. The site itself should be a taste statement — it says "I care about clarity and craft."

**Specific design principles**:

- **Typography-forward**: A distinctive but readable display font for headings paired with a clean serif or sans-serif for body text. Google Fonts is fine. Avoid Inter, Roboto, Arial. Consider: DM Sans, Satoshi, or Sora for body; Fraunces, Playfair Display, or Instrument Serif for headings.
- **Color palette**: Warm neutral base (not pure white, not pure black). One or two accent colors used sparingly — for links, tags, status indicators. Think ink on good paper, not a SaaS landing page.
- **Whitespace**: Generous. Let the content breathe. Max content width ~720px for readability.
- **Cards for projects**: Each project gets a card on the index page showing title, date, status badge, tags, summary, and optionally a thumbnail. Cards should feel tactile — subtle shadow or border, gentle hover state.
- **Status indicators**: Visual badges for project status (shipped = solid, WIP = outline/dashed) and book ratings (highly-recommended = ★★★, recommended = ★★, basic = ★). Keep these small and functional.
- **Tags**: Displayed as small pills/chips. Clicking a tag should filter or highlight (stretch goal — for v1, just display them).
- **Responsive**: Must look good on mobile. Single column on small screens, tasteful layout on desktop.
- **No JavaScript required for core reading experience**: Progressive enhancement only. The site should work with JS disabled. If JS is added, it's for nice-to-haves like tag filtering.
- **Dark mode**: Stretch goal for v1, but design the color system with CSS variables so it's easy to add later.

---

## Page-by-Page Specifications

### Home Page

The landing page. It should communicate in 5 seconds: "This is a builder who ships, thinks, and reads."

**Content**:
- A short (2-3 sentence) personal intro/tagline. Not a bio — a positioning statement. Something like: "I'm a PM who builds things. This is where I document what I ship, what I learn, and what I think about products."
- **Latest Projects** — show the 3 most recent project cards
- **Latest Thinking** — show the 3 most recent notes (title + date + summary)
- **Currently Reading** — show whatever has `status: reading`
- **Now** — pull in a brief excerpt or the first paragraph from the Now page
- Navigation to all sections

### Projects Index (`/projects/`)

- All projects displayed as cards, most recent first
- Each card: title, date, status badge, tags, summary, thumbnail if available
- Optional: simple tag filter (JS enhancement, not required for v1)

### Individual Project Page (`/projects/{slug}/`)

- Full markdown content rendered as HTML
- Metadata displayed cleanly: date, status, tools used, tags
- Links to demo/repo if provided
- "What I Learned" section should be visually distinct (a callout box, slightly different background, or a sidebar pull-quote)
- Navigation back to projects index

### Thinking Index (`/thinking/`)

- Simple reverse-chronological list
- Each entry: title, date, type badge, tags, summary
- Clicking goes to the full note page (or, if the note is short enough, just display it inline — design decision for build time)

### Individual Thinking Page (`/thinking/{slug}/`)

- Clean article layout
- Metadata: date, type, tags
- Full markdown rendered

### Reading Page (`/reading/`)

- Single page, three sections:
  - **Reading Now** (status: reading) — displayed prominently
  - **Read** (status: read) — grouped reverse chronologically by date_finished
  - **Want to Read** (status: want-to-read) — simple list
- Each entry: title, author, rating stars, one-line summary
- Books vs. articles distinguished by a small icon or label
- Rating display: ★★★ Highly Recommended | ★★ Recommended | ★ Basic

### Now Page (`/now/`)

- Simple article layout
- "Last updated: {date}" displayed prominently
- Full markdown rendered
- Brief explanation of what a "now page" is (with credit to Derek Sivers)

### About Page (`/about/`)

- Simple article layout
- Full markdown rendered
- Could include links to LinkedIn, GitHub, etc.

---

## Technical Architecture

### Folder Structure

```
ship-log/
├── build.py                 # The build script — reads content, generates HTML
├── content/                 # All content as markdown files
│   ├── projects/
│   │   ├── twitter-bookmark-scraper.md
│   │   ├── youtube-tui.md
│   │   └── ...
│   ├── thinking/
│   │   └── ...
│   ├── reading/
│   │   └── ...
│   ├── now.md
│   └── about.md
├── templates/               # Jinja2 HTML templates
│   ├── base.html            # Shared layout (nav, footer, CSS)
│   ├── home.html
│   ├── projects_index.html
│   ├── project_detail.html
│   ├── thinking_index.html
│   ├── thinking_detail.html
│   ├── reading.html
│   ├── now.html
│   └── about.html
├── static/                  # CSS, images, fonts
│   ├── css/
│   │   └── style.css
│   └── images/
│       └── ...
├── output/                  # Generated static site (gitignored, or deployed)
│   ├── index.html
│   ├── projects/
│   ├── thinking/
│   ├── reading/
│   ├── now/
│   ├── about/
│   └── static/
└── README.md
```

### Build Script (`build.py`)

**Dependencies** (keep minimal):
- `python-frontmatter` — parse YAML frontmatter from markdown files
- `markdown` — convert markdown to HTML
- `jinja2` — HTML templating
- `shutil` — copy static assets

**Build steps**:
1. Clear the `output/` directory
2. Read all markdown files from `content/`, parse frontmatter + body
3. Convert markdown bodies to HTML
4. Sort/group content by type and date
5. Render each template with the appropriate content context
6. Write rendered HTML to `output/`
7. Copy `static/` to `output/static/`

**Key design decisions**:
- No framework, no dev server, no hot reload. Just `python build.py` and open `output/index.html`.
- All styling in a single CSS file. No preprocessor.
- Templates use Jinja2 for loops and conditionals — the lightest templating that still gives us control.

### Deployment (Stretch Goal)

- GitHub Pages (free, push-to-deploy)
- Or Azure Static Web Apps (TJ has experience here)
- Build script could be triggered by a GitHub Action on push to main

---

## Content Seeding (Day 1)

To avoid launching an empty site, pre-populate with:

### Projects (at least 3)
1. **Twitter Bookmark Scraper** — CLI Python app, shipped
2. **YouTube-to-MP3 TUI** — TUI Python app, shipped
3. **Ship Log (this site)** — Meta! Status: WIP
4. **Samurai Fax Machine** — Historical trivia card game, WIP

### Thinking (at least 2)
1. A short note about something you observed building with Claude Code
2. A short note about a product interaction that impressed or frustrated you recently

### Reading (at least 3-5)
- Seed with books you've actually read or are reading. Even just titles + one-line summaries.

### Now
- Write 3-5 sentences about what you're focused on this month.

### About
- 2-3 paragraphs: who you are, the portfolio career idea, why you built this site.

---

## Scope for 3-Day Weekend

### Saturday: Foundation (must-have)
- [ ] Set up folder structure
- [ ] Write `build.py` with all templates rendering
- [ ] Get base template working (nav, footer, typography, color)
- [ ] Home page rendering with real content
- [ ] Projects index + detail pages working
- [ ] Seed 3-4 project entries

### Sunday: Flesh Out (must-have)
- [ ] Reading page working
- [ ] Thinking index + detail pages working
- [ ] Now page and About page working
- [ ] Responsive design pass
- [ ] Seed reading list and at least 2 thinking notes
- [ ] Visual polish: status badges, rating stars, tag pills

### Monday: Polish & Ship (nice-to-have)
- [ ] Refine typography and spacing
- [ ] Add hero images/thumbnails to project cards
- [ ] Write the About page properly
- [ ] Deploy to GitHub Pages or Azure Static Web Apps
- [ ] Write a "Ship Log" entry about building the Ship Log (meta!)
- [ ] Tag filtering with JS (stretch)
- [ ] Dark mode (stretch)

---

## Success Criteria

1. **I can add a new project entry in under 5 minutes** by creating a markdown file and running the build script
2. **A stranger can understand what I do in 90 seconds** by visiting the home page
3. **The site itself demonstrates taste** — clean, intentional, not generic
4. **It has at least 8-10 pieces of real content** by end of weekend
5. **It's deployed and shareable via URL** by Monday evening

---

## What This Teaches Me (Architectural Principles)

- **Static site generation pattern**: Content (markdown) → Processing (Python) → Output (HTML). Separation of data, logic, and presentation.
- **Template inheritance**: Base layout shared across pages, specific templates extend it. DRY principle in practice.
- **Frontmatter as schema**: Structured metadata alongside freeform content. Same principle behind CMSes, but you own the whole stack.
- **Build vs. runtime**: All computation happens at build time. No server, no database, no runtime dependencies. The output is just files.

---

## Open Questions / Decisions to Make During Build

1. Should thinking notes shorter than ~100 words just render inline on the index page instead of getting their own page?
2. Do I want an RSS feed? (Easy to add, good for credibility, probably a Monday stretch goal.)
3. Should tags link to a filtered view, or just be visual? (V1: visual only. V2: filtered.)
4. Favicon — worth spending 10 minutes on a simple one? (Yes.)
5. Do I want a "colophon" section on the about page explaining the tech stack? (Yes — it's another proof point.)
