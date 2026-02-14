# PRD: TJ's Ship Log — A Builder's Portfolio Site

## Introduction

A static portfolio site that documents what TJ builds, learns, reads, and thinks about products. It serves as living proof of a PM who ships, reflects, and develops taste. The site is generated from markdown files with YAML frontmatter using a Python build script, Jinja2 templates, and a single CSS file. Updating the site means writing a markdown file and running `python build.py`.

## Goals

- **Primary**: Create a portfolio site that communicates "builder who ships" in under 90 seconds to a hiring manager or collaborator
- **Secondary**: Provide a low-friction authoring experience — adding a new entry takes under 5 minutes (write markdown, run build)
- **Tertiary**: Build a compounding body of evidence over time; every entry is a node in a growing network of work

## User Stories

### Add a New Project Entry
**Description:** As TJ, I want to create a markdown file in `content/projects/`, run `python build.py`, and see the project appear on the site so that I can document what I ship with minimal friction.
**Acceptance Criteria:**
- [ ] Creating a `.md` file with valid frontmatter in `content/projects/` produces a project card on `/projects/` and a detail page at `/projects/{slug}/`
- [ ] The home page shows the 3 most recent projects automatically
- [ ] Total time from writing to seeing it on site is under 5 minutes

### Browse Projects as a Visitor
**Description:** As a hiring manager, I want to see a grid of project cards with status badges, tags, and summaries so that I can quickly assess what TJ has built.
**Acceptance Criteria:**
- [ ] Projects index page shows all projects as cards, most recent first
- [ ] Each card displays: title, date, status badge (shipped/wip/idea), tags as pills, summary text
- [ ] Status badges are visually distinct: shipped = solid, WIP = outline/dashed, idea = light/dotted
- [ ] Clicking a card navigates to the full project detail page

### Read a Project in Detail
**Description:** As a visitor, I want to read the full project write-up including what was built, what was learned, and links to demos/repos so that I can evaluate depth of thinking.
**Acceptance Criteria:**
- [ ] Project detail page renders full markdown content as HTML
- [ ] Metadata (date, status, tools, tags) displayed cleanly at top
- [ ] Demo/repo links shown as buttons if provided in frontmatter
- [ ] "What I Learned" section is visually distinct (callout box or different background)
- [ ] Back navigation to projects index

### Browse Thinking Notes
**Description:** As a visitor, I want to read TJ's product notes and observations to understand how he thinks about products.
**Acceptance Criteria:**
- [ ] Thinking index page shows notes in reverse chronological order
- [ ] Each entry shows: title, date, type badge, tags, summary
- [ ] Notes under 100 words render inline on the index page (no separate detail page needed)
- [ ] Notes over 100 words link to a `/thinking/{slug}/` detail page
- [ ] Type badges distinguish: product-note, design-observation, opinion

### View Reading List
**Description:** As a visitor, I want to see what TJ reads and recommends so that I can gauge his influences and learning habits.
**Acceptance Criteria:**
- [ ] Reading page has three sections: Reading Now, Read, Want to Read
- [ ] "Reading Now" entries displayed prominently at top
- [ ] "Read" entries grouped reverse chronologically by date_finished
- [ ] Each entry shows: title, author, rating stars, one-line summary
- [ ] Rating display: highly-recommended = 3 stars, recommended = 2 stars, basic = 1 star
- [ ] Books vs. articles distinguished by a small icon or label

### View Now Page
**Description:** As a visitor, I want to see what TJ is currently focused on.
**Acceptance Criteria:**
- [ ] Now page renders markdown content from `content/now.md`
- [ ] "Last updated: {date}" displayed prominently
- [ ] Brief explanation of what a "now page" is (credit to Derek Sivers)

### View About Page
**Description:** As a visitor, I want to understand who TJ is and why this site exists.
**Acceptance Criteria:**
- [ ] About page renders markdown content from `content/about.md`
- [ ] Includes a "Colophon" section describing the tech stack (Python, Jinja2, Markdown, GitHub Pages)
- [ ] Links to LinkedIn, GitHub, etc. if provided

### Home Page as Entry Point
**Description:** As a first-time visitor, I want the home page to communicate what this site is about within 5 seconds.
**Acceptance Criteria:**
- [ ] Short 2-3 sentence positioning statement at top (not a bio)
- [ ] "Latest Projects" section showing 3 most recent project cards
- [ ] "Latest Thinking" section showing 3 most recent notes (title + date + summary)
- [ ] "Currently Reading" showing entries with `status: reading`
- [ ] "Now" section pulling excerpt from the Now page
- [ ] Clear navigation to all sections

## Functional Requirements

1. **Build script** (`build.py`) reads all markdown files from `content/`, parses YAML frontmatter and markdown body, renders Jinja2 templates, and outputs a complete static site to `output/`
2. **Frontmatter parsing** uses `python-frontmatter` library; markdown-to-HTML conversion uses `markdown` library
3. **Template inheritance**: all pages extend `base.html` which contains shared nav, footer, and CSS
4. **Content sorting**: projects and thinking notes sorted by `date` descending; reading entries grouped by `status` then sorted by `date_finished` or `date_added`
5. **Short thinking notes** (under 100 words in markdown body) render inline on the thinking index page; longer notes get their own detail page
6. **Static assets** (`static/` directory) copied to `output/static/` during build
7. **Build is idempotent**: running `python build.py` clears `output/` and regenerates everything from scratch
8. **No runtime dependencies**: the output is pure HTML/CSS, no JavaScript required for core reading experience
9. **Favicon**: simple generated favicon included in the build output
10. **Colophon**: About page includes a "Built with" section describing the tech stack

## Non-Goals

- No CMS or admin interface — content is managed as files
- No database or server-side runtime
- No JavaScript framework (React, Vue, etc.)
- No CSS preprocessor (Sass, Less) — single vanilla CSS file
- No hot-reload dev server (just run `python build.py` and open the file)
- No tag filtering in v1 (tags are displayed but not clickable/filterable)
- No dark mode in v1 (but CSS variables used so it's easy to add later)
- No RSS feed in v1 (stretch goal for later)
- No comments or interactive features
- No analytics (can be added later with a simple script tag)

## Design Considerations

### Typography
- **Headings**: Curated display font from Google Fonts — chosen for personality and warmth (not Inter, Roboto, or Arial)
- **Body**: Clean sans-serif or serif for readability (e.g., DM Sans, Sora)
- **Font pairing**: selected for "ink on good paper" editorial aesthetic — surprise selection by builder

### Color Palette
- **Base**: Warm neutrals — off-white backgrounds, near-black text (not pure #fff or #000)
- **Accent**: Muted teal/sage — used sparingly for links, tags, status indicators, and hover states
- **System**: CSS custom properties (variables) for all colors, enabling future dark mode

### Layout
- **Max content width**: ~720px for optimal readability
- **Whitespace**: Generous — let content breathe
- **Responsive**: Single column on mobile, tasteful layout on desktop
- **Cards**: Project cards with subtle shadow or border, gentle hover state

### Status Indicators
- **Project status**: shipped = solid badge, WIP = outline/dashed badge, idea = light/dotted badge
- **Book ratings**: highly-recommended = 3 filled stars, recommended = 2 filled stars, basic = 1 filled star
- **Tags**: Small pills/chips, displayed but not clickable in v1

## Technical Considerations

### Dependencies (Python)
- `python-frontmatter` — parse YAML frontmatter
- `markdown` — convert markdown to HTML
- `jinja2` — HTML templating
- `shutil` (stdlib) — copy static assets
- `pathlib` (stdlib) — file path handling

### Folder Structure
```
portfolio/
├── build.py
├── content/
│   ├── projects/
│   ├── thinking/
│   ├── reading/
│   ├── now.md
│   └── about.md
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── projects_index.html
│   ├── project_detail.html
│   ├── thinking_index.html
│   ├── thinking_detail.html
│   ├── reading.html
│   ├── now.html
│   └── about.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
├── output/              # generated (gitignored)
├── prds/
│   └── ship-log.md
├── documents/
│   └── prd-ship-log.md  # original draft
└── README.md
```

### Deployment
- **Target**: GitHub Pages
- **Method**: GitHub Action runs `python build.py` on push to `main`, deploys `output/` directory
- **Custom domain**: optional, can be added later

### Content Seeding (Day 1)
All seed content to be drafted with real details:

**Projects (4 entries)**:
1. Twitter Bookmark Scraper — CLI Python app, shipped
2. YouTube-to-MP3 TUI — TUI Python app, shipped
3. Ship Log (this site) — meta, WIP
4. Samurai Fax Machine — historical trivia card game, WIP

**Thinking (2 entries)**:
1. A note about building with Claude Code
2. A note about a product interaction observation

**Reading (3-5 entries)**:
- Mix of read, reading, and want-to-read statuses
- Use a well-known PM/tech book as the "currently reading" placeholder

**Now page**: 3-5 sentences about current focus
**About page**: 2-3 paragraphs + colophon section

## Success Metrics

1. **Authoring speed**: A new project entry can be added in under 5 minutes (write markdown + run build)
2. **First impression**: A stranger understands what the site is about within 90 seconds of landing on the home page
3. **Taste demonstration**: The site's design itself is a proof point — clean, intentional, not generic
4. **Content volume**: At least 8-10 pieces of real content by end of build weekend
5. **Deployed and shareable**: Live on GitHub Pages with a shareable URL

## Open Questions

1. ~~Should thinking notes shorter than 100 words render inline?~~ **Decided: Yes, inline on index.**
2. ~~RSS feed?~~ **Decided: Not in v1. Stretch goal.**
3. ~~Should tags link to filtered views?~~ **Decided: Visual only in v1.**
4. ~~Favicon?~~ **Decided: Yes, simple favicon.**
5. ~~Colophon on About page?~~ **Decided: Yes.**
6. ~~Font pairing?~~ **Decided: Builder's choice — surprise selection matching "ink on good paper" aesthetic.**
7. ~~Accent color?~~ **Decided: Muted teal/sage.**
8. ~~Deployment target?~~ **Decided: GitHub Pages.**
9. ~~Content seeding approach?~~ **Decided: Draft everything (builder writes all seed content, TJ edits later).**
