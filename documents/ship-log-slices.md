# Ship Log — Slices Doc

**Selected shape:** A (Python Static Site Generator)

---

## Slicing Principle

Every slice ends with demo-able output — you run `python build.py`, open the browser, and see something new working. Slices are ordered so each one builds on the last and adds a complete vertical feature (content + build logic + template + styling).

---

## UI Affordances

| ID | Place | Affordance | Description | Wires Out |
|----|-------|-----------|-------------|-----------|
| U1 | Base layout | Nav bar | Links to Home, Projects, Thinking, Reading, Now, About | → page routes |
| U2 | Base layout | Footer | Site credit, colophon link | |
| U3 | Home | Hero statement | 2-3 sentence positioning text | |
| U4 | Home | Latest Projects cards | 3 most recent project cards | → U8 (project detail) |
| U5 | Home | Latest Thinking list | 3 most recent note titles + dates + summaries | → U11/U12 |
| U6 | Home | Currently Reading | Entries with `status: reading` | |
| U7 | Home | Now excerpt | First paragraph from now.md | → U16 (now page) |
| U8 | Project detail | Project page | Full rendered markdown, metadata header, demo/repo links | |
| U9 | Project detail | Learning callout | "What I Learned" section in distinct callout box | |
| U10 | Projects index | Project cards grid | All projects as cards: title, date, status badge, tags, summary | → U8 |
| U11 | Thinking index | Inline short note | Notes < 100 words rendered in full on index | |
| U12 | Thinking detail | Full note page | Full rendered markdown for longer notes | |
| U13 | Thinking index | Note entry (long) | Title + date + type badge + summary + link | → U12 |
| U14 | Reading page | Status group sections | Three sections: Reading Now, Read, Want to Read | |
| U15 | Reading page | Book/article entry | Title, author, star rating, type label, summary | |
| U16 | Now page | Now content | Full markdown + "Last updated" date + Sivers credit | |
| U17 | About page | About content | Full markdown + colophon "Built with" section | |
| U18 | Project cards | Status badge | shipped = solid, WIP = dashed, idea = dotted | |
| U19 | Project cards | Tag pills | Small chips displaying tag names | |
| U20 | Reading entries | Star rating | ★★★ / ★★ / ★ based on rating field | |

## Non-UI (Code) Affordances

| ID | Place | Affordance | Description | Wires Out |
|----|-------|-----------|-------------|-----------|
| N1 | build.py | clear_output() | Deletes and recreates `output/` directory | |
| N2 | build.py | load_content(content_dir) | Walks `content/`, reads each `.md`, returns list of dicts with frontmatter + html body | → N3, N4 |
| N3 | build.py | parse_frontmatter(file) | Uses `python-frontmatter` to extract YAML metadata + raw markdown body | → N4 |
| N4 | build.py | render_markdown(body) | Uses `markdown` lib to convert markdown string → HTML string | |
| N5 | build.py | group_content(entries) | Separates entries by type (projects, thinking, reading), sorts by date desc | |
| N6 | build.py | render_template(name, context) | Loads Jinja2 template by name, renders with context dict, returns HTML string | |
| N7 | build.py | write_page(path, html) | Writes rendered HTML string to `output/{path}/index.html`, creating dirs as needed | |
| N8 | build.py | copy_static() | Copies `static/` directory tree to `output/static/` | |
| N9 | build.py | build_home(projects, thinking, reading, now) | Prepares home page context (latest 3 projects, latest 3 thinking, currently reading, now excerpt), renders `home.html` | → N6, N7 |
| N10 | build.py | build_projects(projects) | Renders `projects_index.html` + each `project_detail.html` | → N6, N7 |
| N11 | build.py | build_thinking(notes) | Renders `thinking_index.html` + `thinking_detail.html` for long notes (word count >= 100) | → N6, N7 |
| N12 | build.py | build_reading(entries) | Groups by status, renders `reading.html` | → N6, N7 |
| N13 | build.py | build_static_pages(now, about) | Renders `now.html` and `about.html` | → N6, N7 |
| N14 | build.py | main() | Orchestrates: N1 → N2 → N5 → N9–N13 → N8 | |
| N15 | thinking_index.html | word_count filter | Jinja2 filter or template logic: `body.split()|length < 100` to decide inline vs. linked | |
| N16 | GitHub Action | deploy.yml | On push to main: checkout, install deps, run build.py, deploy output/ to Pages | |

---

## Slices

### V1: First Project Renders

**What you demo:** Run `python build.py`, open `output/projects/twitter-bookmark-scraper/index.html` in a browser. See a styled project page with typography, colors, metadata, and full content.

**Parts touched:** A1 (minimal), A2 (project schema), A3 (base + project_detail), A4 (initial CSS)

| Type | Affordances |
|------|------------|
| UI | U1 (nav), U2 (footer), U8 (project page), U18 (status badge), U19 (tag pills) |
| Non-UI | N1, N2, N3, N4, N6, N7, N8, N14 (minimal — just projects path) |

**Content created:**
- `content/projects/twitter-bookmark-scraper.md` — fully drafted
- `templates/base.html` — nav, footer, head, CSS link
- `templates/project_detail.html` — metadata header + rendered body
- `static/css/style.css` — CSS variables, Google Fonts import, typography scale, color palette (warm neutrals + teal/sage), 720px container, status badge styles, tag pill styles
- `build.py` — minimal: clear output, read projects, render detail pages, copy static

**Done when:** A single project page renders in the browser with correct typography, color palette, nav bar, status badge, tag pills, and full markdown content.

---

### V2: Project Cards + Index

**What you demo:** Open `output/projects/index.html`. See 4 project cards with status badges, tags, and summaries. Click a card → lands on its detail page. Click back → index.

**Parts touched:** A6 (full), A10 (partial — 3 more projects)

| Type | Affordances |
|------|------------|
| UI | U10 (cards grid), U18 (badges on cards), U19 (tags on cards), U9 (learning callout) |
| Non-UI | N10 (build_projects renders index + details) |

**Content created:**
- `content/projects/youtube-tui.md` — fully drafted
- `content/projects/ship-log.md` — fully drafted (meta!)
- `content/projects/samurai-fax-machine.md` — fully drafted
- `templates/projects_index.html` — card grid with status/tags
- Update `project_detail.html` — add "What I Learned" callout box styling
- Update `style.css` — card component (shadow, hover), card grid layout, callout box
- Update `build.py` — `build_projects()` renders index + all detail pages

**Done when:** Projects index shows 4 cards. Each card has correct badge and tags. Clicking through to detail works. "What I Learned" section has a distinct callout style.

---

### V3: Home Page

**What you demo:** Open `output/index.html`. See hero positioning statement + 3 latest project cards. Navigation works between home ↔ projects.

**Parts touched:** A5 (partial — projects only for now), A3 (home template)

| Type | Affordances |
|------|------------|
| UI | U3 (hero statement), U4 (latest projects cards) |
| Non-UI | N9 (build_home — projects only initially), N14 (updated orchestration) |

**Content created:**
- `templates/home.html` — hero section + "Latest Projects" section (other sections stubbed with structure but will be populated in later slices)
- Update `build.py` — `build_home()` passes latest 3 projects to home template
- Update `style.css` — hero section typography, home page section spacing

**Done when:** Home page renders with hero text and 3 project cards. Nav links to /projects/ and back. Site feels like a real site.

---

### V4: Thinking Section

**What you demo:** Navigate to `/thinking/`. See one short note rendered inline and one longer note as a title+summary linking to its own page. Home page now shows "Latest Thinking."

**Parts touched:** A7 (full), A5 (adds thinking to home), A10 (partial — 2 thinking notes)

| Type | Affordances |
|------|------------|
| UI | U5 (latest thinking on home), U11 (inline short note), U12 (full note page), U13 (long note entry) |
| Non-UI | N11 (build_thinking), N15 (word count logic), N9 (updated — includes thinking) |

**Content created:**
- `content/thinking/building-with-claude-code.md` — short note (< 100 words), fully drafted
- `content/thinking/obsidian-plugin-architecture.md` — longer note (> 100 words), fully drafted
- `templates/thinking_index.html` — conditional: inline vs. linked based on word count
- `templates/thinking_detail.html` — clean article layout
- Update `templates/home.html` — add "Latest Thinking" section
- Update `build.py` — `build_thinking()`, update `build_home()` with thinking context
- Update `style.css` — thinking index styles, type badge styles (product-note, design-observation, opinion)

**Done when:** Thinking index shows one note inline and one linked. Clicking the linked note opens a clean detail page. Home page shows latest thinking entries.

---

### V5: Reading + Static Pages

**What you demo:** Navigate to `/reading/` — see three sections with star ratings. Go to `/now/` — see current focus. Go to `/about/` — see bio + colophon. Home page now shows "Currently Reading" and "Now" excerpt. **All site navigation works.**

**Parts touched:** A8 (full), A9 (full), A5 (complete), A10 (remaining seed content)

| Type | Affordances |
|------|------------|
| UI | U6 (currently reading on home), U7 (now excerpt on home), U14 (status groups), U15 (book/article entries), U16 (now page), U17 (about + colophon), U20 (star ratings) |
| Non-UI | N12 (build_reading), N13 (build_static_pages), N9 (complete — all sections) |

**Content created:**
- `content/reading/inspired-marty-cagan.md` — read, highly-recommended
- `content/reading/shape-up-ryan-singer.md` — read, recommended
- `content/reading/currently-reading-placeholder.md` — reading (placeholder PM book)
- `content/reading/want-to-read-placeholder.md` — want-to-read
- `content/now.md` — 3-5 sentences about current focus
- `content/about.md` — 2-3 paragraphs + colophon
- `templates/reading.html` — three grouped sections, star display, type labels
- `templates/now.html` — article layout + "Last updated" + Sivers credit
- `templates/about.html` — article layout + colophon section
- Update `templates/home.html` — add "Currently Reading" + "Now" excerpt sections
- Update `build.py` — `build_reading()`, `build_static_pages()`, complete `build_home()`
- Update `style.css` — star rating styles, reading page layout, now/about page styles

**Done when:** Every page works. Every nav link works. Home page shows content from all sections. Reading has 3 groups with stars. Now shows date. About has colophon. Site is content-complete.

---

### V6: Responsive Polish + Deploy

**What you demo:** Open the live GitHub Pages URL on your phone. Everything looks great. Share the link.

**Parts touched:** A4 (responsive pass), A11 (deployment), A10 (any content tweaks)

| Type | Affordances |
|------|------------|
| UI | All — responsive refinement across every page |
| Non-UI | N16 (GitHub Action deploy.yml) |

**Work done:**
- Responsive media queries: card grid → single column, nav collapses, typography scales
- Hover states on cards, links, nav items
- Favicon (simple generated or emoji-based)
- Spacing/whitespace consistency pass
- `requirements.txt` — pin dependencies
- `.gitignore` — exclude `output/`
- `README.md` — setup and usage instructions
- `.github/workflows/deploy.yml` — build + deploy to GitHub Pages
- Final content review — edit/polish all seed entries

**Done when:** Site is live at a GitHub Pages URL. Looks great on mobile and desktop. All content is polished. README explains how to add new content.

---

## Slice Dependencies

```
V1: First Project Renders
    ↓
V2: Project Cards + Index
    ↓
V3: Home Page
    ↓
V4: Thinking Section ──────┐
                           ↓
V5: Reading + Static Pages ─→ (site content-complete)
                           ↓
                    V6: Responsive Polish + Deploy
```

V4 and V5 are independent of each other (they could be built in either order), but V5 is where the home page becomes complete, so it makes sense to do thinking first.

---

## Slices Grid

|  |  |  |
|:--|:--|:--|
| **V1: FIRST PROJECT RENDERS**<br>⏳ PENDING<br><br>• Minimal build.py (read → parse → render → write)<br>• base.html + project_detail.html<br>• style.css: fonts, colors, variables, 720px layout<br>• One seed project with full content<br><br>*Demo: Styled project page in browser* | **V2: PROJECT CARDS + INDEX**<br>⏳ PENDING<br><br>• projects_index.html with card grid<br>• Status badges (shipped/wip/idea)<br>• Tag pills, card hover states<br>• 3 more seed projects + learning callout<br><br>*Demo: 4 project cards, click through to detail* | **V3: HOME PAGE**<br>⏳ PENDING<br><br>• home.html with hero statement<br>• Latest Projects section (3 cards)<br>• build_home() aggregation logic<br>• Home ↔ Projects navigation<br><br>*Demo: Landing page with hero + project cards* |
| **V4: THINKING SECTION**<br>⏳ PENDING<br><br>• thinking_index.html (inline short / linked long)<br>• thinking_detail.html<br>• Word count < 100 inline logic<br>• 2 seed thinking notes + type badges<br><br>*Demo: Short note inline, long note linked, home updated* | **V5: READING + STATIC PAGES**<br>⏳ PENDING<br><br>• reading.html: 3 status groups + ★ ratings<br>• now.html + about.html + colophon<br>• 4+ reading entries, now.md, about.md<br>• Home page complete (all sections)<br><br>*Demo: Full site, every nav link works* | **V6: RESPONSIVE POLISH + DEPLOY**<br>⏳ PENDING<br><br>• Media queries + mobile layout<br>• Favicon + hover states<br>• GitHub Action + deploy to Pages<br>• README + requirements.txt<br><br>*Demo: Live URL, looks great on phone* |

---

## Weekend Mapping

| Session | Slice | What gets done |
|---------|-------|---------------|
| **Saturday AM** | V1 | Build pipeline + first styled project page |
| **Saturday PM** | V2 | All project cards + index page |
| **Saturday EVE** | V3 | Home page with hero + latest projects |
| **Sunday AM** | V4 | Thinking section (inline + detail) |
| **Sunday PM** | V5 | Reading + Now + About — site content-complete |
| **Monday** | V6 | Responsive polish, favicon, deploy to GitHub Pages |
