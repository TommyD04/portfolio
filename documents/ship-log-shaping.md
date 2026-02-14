# Ship Log — Shaping Doc

**Status:** Shape A selected (specified by author in PRD)

---

## Frame

### Source

> A static portfolio site that documents what I build, what I learn, what I read, and what I think about products. It serves as living proof that I'm a PM who ships, reflects, and develops taste — not just someone who writes specs for other people to build.

> The site is generated from markdown files with YAML frontmatter. A Python build script reads those files, applies HTML templates, and outputs a deployable static site.

### Problem

- No central, shareable artifact that demonstrates TJ ships real things (not just specs)
- Adding to a portfolio should feel like writing in Obsidian, not fighting a CMS
- A hiring manager needs to "get it" in 90 seconds — most portfolio sites fail this test
- Work compounds over time but there's no system to capture and present it

### Outcome

- A live site that communicates "builder who ships" within 90 seconds
- Adding a new entry takes < 5 minutes (write markdown, run build)
- The site itself is a taste statement — clean, intentional, not generic
- At least 8–10 pieces of real content at launch
- Deployed and shareable via URL

---

## Requirements (R)

| ID | Requirement | Status |
|----|-------------|--------|
| R0 | A stranger understands what TJ does within 90 seconds of the home page | Core goal |
| R1 | Adding a new content entry takes < 5 minutes (create markdown file, run build) | Must-have |
| R2 | Output is pure static HTML/CSS — no server, no database, no runtime dependencies | Must-have |
| R3 | Content authored as markdown files with YAML frontmatter (Obsidian-compatible) | Must-have |
| R4 | Projects displayed as cards with title, date, status badge, tags, summary, optional thumbnail | Must-have |
| R5 | Project status visually distinct: shipped = solid, WIP = outline/dashed, idea = light/dotted | Must-have |
| R6 | Short thinking notes (< 100 words) render inline on index; longer notes get own page | Must-have |
| R7 | Reading page grouped by status (reading now / read / want-to-read) with star ratings | Must-have |
| R8 | Home page aggregates latest from every section (projects, thinking, reading, now) | Must-have |
| R9 | Responsive — single column mobile, tasteful layout desktop | Must-have |
| R10 | No JavaScript required for core reading experience | Must-have |
| R11 | Typography-forward design: distinctive heading + clean body font, "ink on good paper" aesthetic | Must-have |
| R12 | Muted teal/sage accent on warm neutral base; CSS variables for all colors (future dark mode) | Must-have |
| R13 | Max content width ~720px, generous whitespace | Must-have |
| R14 | Single CSS file, no preprocessor | Must-have |
| R15 | Deploy to GitHub Pages with GitHub Action on push to main | Must-have |
| R16 | At least 8–10 pieces of seed content at launch | Must-have |
| R17 | "What I Learned" section on project detail pages visually distinct (callout box) | Nice-to-have |
| R18 | Favicon included | Nice-to-have |
| R19 | Colophon / "Built with" section on About page | Nice-to-have |
| R20 | Tag filtering via JS | Out (v2) |
| R21 | Dark mode toggle | Out (v2) |
| R22 | RSS feed | Out (v2) |

---

## A: Python Static Site Generator

The solution specified in the PRD. A Python build script reads markdown content, applies Jinja2 templates, and produces a deployable folder of HTML files and static assets.

### Parts

| Part | Mechanism | Flag |
|------|-----------|:----:|
| **A1** | **Build pipeline** — `build.py` clears `output/`, reads `content/**/*.md`, parses frontmatter + body via `python-frontmatter`, converts markdown→HTML via `markdown` lib, sorts/groups by type and date, renders Jinja2 templates, writes HTML to `output/`, copies `static/` to `output/static/` | |
| **A2** | **Content schemas** — Five frontmatter schemas: Project (title, slug, date, status, tags, tools, hero_image, demo_url, repo_url, summary, learning), Thinking (title, slug, date, tags, type, summary), Reading (title, author, slug, date_added, date_finished, status, type, rating, url, summary), Now (title, updated), About (title). Markdown body is freeform for all types. | |
| **A3** | **Template hierarchy** — `base.html` defines shared layout (nav, footer, `<head>`, CSS link). Eight child templates extend it: `home.html`, `projects_index.html`, `project_detail.html`, `thinking_index.html`, `thinking_detail.html`, `reading.html`, `now.html`, `about.html`. Jinja2 `{% extends %}` + `{% block %}` for inheritance. | |
| **A4** | **Design system** — Single `style.css` using CSS custom properties for colors (warm neutrals + teal/sage accent) and typography (Google Fonts heading + body pair). Responsive via media queries. Card component styles. Status badge variants. Tag pill styles. Star rating display. Max-width 720px content container. | |
| **A5** | **Home page assembly** — `home.html` template receives context: 3 most recent projects, 3 most recent thinking notes, all reading entries with `status: reading`, first paragraph of `now.md`. `build.py` prepares this aggregated context before rendering. | |
| **A6** | **Project pages** — `projects_index.html` iterates over all projects (sorted date desc) rendering cards. `project_detail.html` renders one project's full HTML body with metadata header, demo/repo links, and a visually distinct "What I Learned" callout. | |
| **A7** | **Thinking pages** — `thinking_index.html` iterates over all notes. For each: if word count < 100, render body inline; else render summary + link to `/thinking/{slug}/`. `thinking_detail.html` renders one note's full content. | |
| **A8** | **Reading page** — `reading.html` receives reading entries pre-grouped into three lists (reading, read, want-to-read). Renders each entry with title, author, star rating (1/2/3 based on rating field), type icon, summary. | |
| **A9** | **Static pages** — `now.html` renders `content/now.md` with prominent "Last updated" date + Derek Sivers credit. `about.html` renders `content/about.md` with colophon section. | |
| **A10** | **Seed content** — 4 project entries (Twitter Bookmark Scraper, YouTube TUI, Ship Log, Samurai Fax Machine), 2 thinking notes, 3–5 reading entries, now page, about page with colophon. All drafted with real content. | |
| **A11** | **Deployment** — GitHub repo with `.github/workflows/deploy.yml`: on push to main, install Python deps, run `build.py`, deploy `output/` to GitHub Pages via `actions/deploy-pages`. `.gitignore` excludes `output/`. | |

---

## Fit Check (R × A)

| Req | Requirement | Status | A |
|-----|-------------|--------|---|
| R0 | A stranger understands what TJ does within 90 seconds of the home page | Core goal | ✅ |
| R1 | Adding a new content entry takes < 5 minutes (create markdown file, run build) | Must-have | ✅ |
| R2 | Output is pure static HTML/CSS — no server, no database, no runtime dependencies | Must-have | ✅ |
| R3 | Content authored as markdown files with YAML frontmatter (Obsidian-compatible) | Must-have | ✅ |
| R4 | Projects displayed as cards with title, date, status badge, tags, summary, optional thumbnail | Must-have | ✅ |
| R5 | Project status visually distinct: shipped = solid, WIP = outline/dashed, idea = light/dotted | Must-have | ✅ |
| R6 | Short thinking notes (< 100 words) render inline on index; longer notes get own page | Must-have | ✅ |
| R7 | Reading page grouped by status (reading now / read / want-to-read) with star ratings | Must-have | ✅ |
| R8 | Home page aggregates latest from every section (projects, thinking, reading, now) | Must-have | ✅ |
| R9 | Responsive — single column mobile, tasteful layout desktop | Must-have | ✅ |
| R10 | No JavaScript required for core reading experience | Must-have | ✅ |
| R11 | Typography-forward design: distinctive heading + clean body font, "ink on good paper" aesthetic | Must-have | ✅ |
| R12 | Muted teal/sage accent on warm neutral base; CSS variables for all colors (future dark mode) | Must-have | ✅ |
| R13 | Max content width ~720px, generous whitespace | Must-have | ✅ |
| R14 | Single CSS file, no preprocessor | Must-have | ✅ |
| R15 | Deploy to GitHub Pages with GitHub Action on push to main | Must-have | ✅ |
| R16 | At least 8–10 pieces of seed content at launch | Must-have | ✅ |
| R17 | "What I Learned" section on project detail pages visually distinct (callout box) | Nice-to-have | ✅ |
| R18 | Favicon included | Nice-to-have | ✅ |
| R19 | Colophon / "Built with" section on About page | Nice-to-have | ✅ |
| R20 | Tag filtering via JS | Out | — |
| R21 | Dark mode toggle | Out | — |
| R22 | RSS feed | Out | — |

**Notes:** Shape A passes all in-scope requirements. No flagged unknowns — all mechanisms are concrete and achievable with the specified Python dependencies.

---

## Orthogonal Concerns

Looking at the parts, several are **independent of each other** and can be built in any order:

| Concern | Parts | Why independent |
|---------|-------|-----------------|
| **Build infrastructure** | A1 | Must exist first — everything else depends on it |
| **Content schemas** | A2 | Defines the "contract" between content files and templates |
| **Template system** | A3 | Depends on A1 + A2 but is orthogonal to design |
| **Visual design** | A4 | CSS is independent of build logic and template structure |
| **Page-specific logic** | A5, A6, A7, A8, A9 | Each page type is independent of the others once A1–A3 exist |
| **Content authoring** | A10 | Independent of all code — just markdown files |
| **Deployment** | A11 | Independent of site logic — just CI/CD config |

This reveals a natural dependency chain:

```
A1 (build pipeline) + A2 (schemas)
        ↓
A3 (template hierarchy) + A4 (design system)
        ↓
A5–A9 (individual pages) — all parallel
        ↓
A10 (seed content) — can start anytime but needs schemas
        ↓
A11 (deployment) — last mile
```

---

## Slicing

Shape A has been sliced into 6 vertical increments. See **[ship-log-slices.md](./ship-log-slices.md)** for full slice definitions, affordance tables, and wiring.

| Slice | Name | Demo |
|-------|------|------|
| V1 | First Project Renders | Styled project page in browser |
| V2 | Project Cards + Index | 4 cards with badges, click to detail |
| V3 | Home Page | Hero + latest projects |
| V4 | Thinking Section | Inline short notes + linked long notes |
| V5 | Reading + Static Pages | Full site, every nav link works |
| V6 | Responsive Polish + Deploy | Live URL, looks great on phone |
