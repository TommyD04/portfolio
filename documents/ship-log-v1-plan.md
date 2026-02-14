# V1 Implementation Plan: First Project Renders

**Slice goal:** Run `python build.py`, open the browser, see a fully styled project detail page for "Twitter Bookmark Scraper" with typography, colors, nav bar, metadata, status badge, tag pills, and rendered markdown content.

---

## Prerequisites

- Python 3.10+ installed
- `pip install python-frontmatter markdown jinja2` (via requirements.txt)

---

## Implementation Steps

### Step 1: Create folder structure and dependencies

Create the directory skeleton and pin dependencies.

**Files created:**
```
portfolio/
├── build.py                  (empty placeholder)
├── requirements.txt
├── content/
│   └── projects/             (empty dir)
├── templates/                (empty dir)
├── static/
│   ├── css/                  (empty dir)
│   └── images/               (empty dir)
└── .gitignore
```

**`requirements.txt`:**
```
python-frontmatter==1.1.0
markdown==3.7
jinja2==3.1.5
```

**`.gitignore`:**
```
output/
__pycache__/
*.pyc
.venv/
```

**Verification:** `pip install -r requirements.txt` succeeds. All directories exist.

---

### Step 2: Write seed content — `content/projects/twitter-bookmark-scraper.md`

Create the first project entry with complete frontmatter and three body sections (What it does, What I learned, What's next). Use the schema defined in the PRD:

```yaml
---
title: "Twitter Bookmark Scraper"
slug: twitter-bookmark-scraper
date: 2025-02-10
status: shipped
tags: [python, cli, api, obsidian]
tools: [claude-code, python, tweepy]
hero_image: ""
demo_url: ""
repo_url: ""
summary: "A CLI tool that pulls my Twitter bookmarks and saves them as tagged markdown files for use in Obsidian."
learning: "Pipeline architecture — extract, transform, load as distinct steps."
---
```

Body includes `## What it does`, `## What I learned`, `## What's next` sections with real drafted content.

**Verification:** File exists, frontmatter is valid YAML, body is non-empty markdown.

---

### Step 3: Write `static/css/style.css` — the design system foundation

This is the largest single file in V1. It establishes the entire visual language that every subsequent slice inherits.

**3a. CSS custom properties (`:root`)**
- Color palette: warm neutral base (`--bg: #faf8f5`, `--text: #2c2c2c`, `--text-muted: #6b6b6b`), teal/sage accent (`--accent: #5b8a7a`, `--accent-hover: #4a7568`), surface colors for cards/callouts (`--surface: #f0ede8`, `--border: #e0dcd5`)
- Typography variables: `--font-heading`, `--font-body`, `--font-mono`
- Spacing scale: `--space-xs` through `--space-2xl`
- Border radius, shadow values

**3b. Google Fonts import**
- Select a heading + body pair that fits "ink on good paper" (specific fonts chosen at build time — e.g., a distinctive serif heading with clean sans body)
- Import via `@import url('https://fonts.googleapis.com/css2?family=...')`

**3c. Base reset and typography**
- Box-sizing border-box reset
- Body: `var(--font-body)`, `var(--text)` on `var(--bg)`, line-height 1.6
- Headings (h1–h4): `var(--font-heading)`, scaled sizes, tight line-height
- Links: `var(--accent)` with underline, `var(--accent-hover)` on hover
- `code` and `pre`: `var(--font-mono)`, subtle background

**3d. Layout**
- `.container`: max-width 720px, centered with auto margins, horizontal padding
- `.site-nav`: flex layout, logo/site title left, nav links right
- `.site-footer`: top border, muted text, centered

**3e. Component styles (used in V1)**
- `.status-badge`: base style + three variants:
  - `.status-badge--shipped`: solid background (accent color, white text)
  - `.status-badge--wip`: dashed border, no fill
  - `.status-badge--idea`: dotted border, light fill
- `.tag-pill`: small rounded chip, subtle background, small text
- `.tag-list`: flex wrap container for pills
- `.project-meta`: flex layout for date + badge + tools on detail page
- `.project-tools`: list of tools used, comma-separated or pills

**3f. Markdown content styles**
- `.content` class for rendered markdown: paragraph spacing, list styles, heading anchors, blockquote styling, image max-width 100%

**3g. Responsive foundation**
- Mobile-first base styles
- Media query breakpoint at ~768px for desktop enhancements (nav layout, spacing increases)

**Verification:** Open the CSS file, confirm no syntax errors. Variables are defined. All class names follow BEM-lite convention.

---

### Step 4: Write `templates/base.html` — shared layout

The Jinja2 base template that every page extends.

**Structure:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}TJ's Ship Log{% endblock %}</title>
    <link rel="stylesheet" href="{{ static_url }}css/style.css">
    <!-- Google Fonts preconnect + link -->
</head>
<body>
    <nav class="site-nav">
        <div class="container">
            <a href="/" class="site-title">Ship Log</a>
            <div class="nav-links">
                <a href="/projects/">Projects</a>
                <a href="/thinking/">Thinking</a>
                <a href="/reading/">Reading</a>
                <a href="/now/">Now</a>
                <a href="/about/">About</a>
            </div>
        </div>
    </nav>

    <main class="container">
        {% block content %}{% endblock %}
    </main>

    <footer class="site-footer">
        <div class="container">
            <p>TJ's Ship Log — A builder's portfolio</p>
        </div>
    </footer>
</body>
</html>
```

**Key decisions:**
- `static_url` is a template variable passed by build.py (relative path to static dir — handles nesting depth, e.g., `/static/` for top-level pages, `../../static/` for `/projects/{slug}/`)
- Nav links are hardcoded (no dynamic generation needed — there are only 5 sections)
- Google Fonts loaded via `<link>` in head (not CSS @import) for performance

**Verification:** Valid HTML5 structure. Jinja2 blocks defined: `title`, `content`. CSS linked correctly.

---

### Step 5: Write `templates/project_detail.html` — project page template

Extends `base.html`. Renders one project's complete content.

**Structure:**
```
{% extends "base.html" %}
{% block title %}{{ project.title }} — Ship Log{% endblock %}
{% block content %}
  <article class="project-detail">
    <header class="project-header">
      <h1>{{ project.title }}</h1>
      <div class="project-meta">
        <time>{{ project.date }}</time>
        <span class="status-badge status-badge--{{ project.status }}">
          {{ project.status }}
        </span>
      </div>
      <div class="tag-list">
        {% for tag in project.tags %}
          <span class="tag-pill">{{ tag }}</span>
        {% endfor %}
      </div>
      {% if project.tools %}
        <div class="project-tools">
          Built with: {{ project.tools | join(', ') }}
        </div>
      {% endif %}
      {% if project.demo_url or project.repo_url %}
        <div class="project-links">
          {% if project.demo_url %}<a href="..." class="btn">Live Demo</a>{% endif %}
          {% if project.repo_url %}<a href="..." class="btn btn--outline">GitHub</a>{% endif %}
        </div>
      {% endif %}
    </header>

    <div class="content">
      {{ project.body }}
    </div>

    <nav class="back-link">
      <a href="/projects/">← All Projects</a>
    </nav>
  </article>
{% endblock %}
```

**Key decisions:**
- `project` is a dict passed in context with keys: title, slug, date, status, tags, tools, hero_image, demo_url, repo_url, summary, learning, body (rendered HTML)
- Status badge class is dynamic via `status-badge--{{ project.status }}`
- Body is pre-rendered HTML (markdown→HTML happens in build.py, not template)
- Back navigation to projects index included (even though index doesn't exist yet in V1 — the link is ready)

**Verification:** Template extends base.html. All frontmatter fields referenced. Body rendered via `{{ project.body }}`.

---

### Step 6: Write `build.py` — minimal build script

The V1 build script only needs to handle projects. It will be extended in later slices.

**Functions to implement:**

```python
from pathlib import Path
import shutil
import frontmatter
import markdown
from jinja2 import Environment, FileSystemLoader

CONTENT_DIR = Path("content")
TEMPLATE_DIR = Path("templates")
STATIC_DIR = Path("static")
OUTPUT_DIR = Path("output")

def clean_output():
    """Delete and recreate output directory."""
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)

def load_projects():
    """Read all .md files from content/projects/, parse frontmatter + body.
    Returns list of dicts sorted by date descending."""
    projects = []
    projects_dir = CONTENT_DIR / "projects"
    if not projects_dir.exists():
        return projects
    for md_file in projects_dir.glob("*.md"):
        post = frontmatter.load(str(md_file))
        project = dict(post.metadata)
        project["body"] = markdown.markdown(post.content)
        projects.append(project)
    projects.sort(key=lambda p: p.get("date", ""), reverse=True)
    return projects

def get_static_url(depth=0):
    """Return relative path to static dir based on page nesting depth.
    depth=0 → '/static/'  (will be defined as strategy — see key decision below)
    """

def render_template(env, template_name, context, output_path):
    """Load template, render with context, write to output_path.
    Creates parent directories as needed."""
    template = env.get_template(template_name)
    html = template.render(**context)
    out_file = OUTPUT_DIR / output_path
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html, encoding="utf-8")

def build_project_pages(env, projects):
    """Render each project's detail page at /projects/{slug}/index.html."""
    for project in projects:
        render_template(
            env,
            "project_detail.html",
            {"project": project, "static_url": "/static/"},
            f"projects/{project['slug']}/index.html"
        )

def copy_static():
    """Copy static/ directory tree to output/static/."""
    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, OUTPUT_DIR / "static")

def main():
    clean_output()
    env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))
    projects = load_projects()
    build_project_pages(env, projects)
    copy_static()
    print(f"Built {len(projects)} project page(s) → output/")

if __name__ == "__main__":
    main()
```

**Key decision — static URL strategy:**
Use absolute paths (`/static/css/style.css`) in templates. This means pages must be served from a local server (e.g., `python -m http.server -d output`) rather than opened as `file://` URIs — but this matches the GitHub Pages deployment target. If `file://` support is desired, switch to relative paths with depth calculation. **Recommendation: use `/static/` absolute paths** — simpler, matches production.

**Verification:** `python build.py` runs without errors. `output/projects/twitter-bookmark-scraper/index.html` file exists. HTML contains rendered markdown content.

---

### Step 7: Run the build and verify in browser

```bash
cd portfolio
pip install -r requirements.txt
python build.py
python -m http.server 8000 -d output
# Open http://localhost:8000/projects/twitter-bookmark-scraper/
```

**This is the demo moment.** The page should show:
- Nav bar with site title + section links
- Project title ("Twitter Bookmark Scraper") in the heading font
- Date + "shipped" status badge (solid, teal/sage)
- Tag pills: python, cli, api, obsidian
- "Built with" tools list
- Full rendered markdown content with proper typography
- Footer
- Warm neutral background, teal accent links
- 720px max-width, generous whitespace

---

## File Creation Order

This is the recommended order to create files (each step produces something verifiable before moving on):

| Order | File | Rationale |
|-------|------|-----------|
| 1 | `requirements.txt` + `.gitignore` | Setup, install deps first |
| 2 | Folder structure (content/projects/, templates/, static/css/, static/images/) | Skeleton in place |
| 3 | `content/projects/twitter-bookmark-scraper.md` | Content exists before build logic |
| 4 | `static/css/style.css` | Design system ready before templates reference it |
| 5 | `templates/base.html` | Shared layout before child templates |
| 6 | `templates/project_detail.html` | Child template extending base |
| 7 | `build.py` | Ties everything together |
| 8 | Run build + verify in browser | Demo moment |

---

## What V1 Explicitly Does NOT Include

- No `projects_index.html` (that's V2)
- No `home.html` (that's V3)
- No thinking, reading, now, or about pages (V4–V5)
- No "What I Learned" callout box styling (that's V2 — V1 renders it as normal markdown)
- No card component styles (that's V2)
- No responsive media queries beyond basic mobile-first (that's V6)
- No favicon (V6)
- No GitHub Action (V6)
