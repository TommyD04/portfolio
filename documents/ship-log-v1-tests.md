# V1 Test Plan: First Project Renders

**Scope:** Verify that `python build.py` produces a correctly structured, styled project detail page from a single markdown content file.

---

## Test Categories

### T1: Build Script Mechanics

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T1.1 | Build runs without errors | Run `python build.py` | Exit code 0, prints "Built 1 project page(s) → output/" |
| T1.2 | Output directory created | After build, check `output/` | Directory exists and is non-empty |
| T1.3 | Clean build is idempotent | Run `python build.py` twice | Second run produces identical output, no errors |
| T1.4 | Old output is cleared | Create a dummy file in `output/junk.html`, run build | `junk.html` is gone, only expected files remain |
| T1.5 | Static assets copied | Check `output/static/css/style.css` | File exists and matches `static/css/style.css` byte-for-byte |
| T1.6 | Project HTML generated at correct path | Check `output/projects/twitter-bookmark-scraper/index.html` | File exists and contains valid HTML |
| T1.7 | Missing content dir handled | Rename `content/projects/` temporarily, run build | Exit code 0, prints "Built 0 project page(s)", no crash |
| T1.8 | Empty content dir handled | Remove all `.md` files from `content/projects/`, run build | Exit code 0, prints "Built 0 project page(s)", no crash |

---

### T2: Frontmatter Parsing

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T2.1 | Title extracted | Open generated HTML | `<h1>` contains "Twitter Bookmark Scraper" |
| T2.2 | Date extracted | Open generated HTML | Page contains "2025-02-10" (or formatted equivalent) |
| T2.3 | Status extracted | Open generated HTML | Page contains a status badge with text "shipped" |
| T2.4 | Tags extracted | Open generated HTML | Page contains tag pills: "python", "cli", "api", "obsidian" |
| T2.5 | Tools extracted | Open generated HTML | Page contains "Built with:" followed by tool names |
| T2.6 | Summary in metadata | Open generated HTML | Summary text present somewhere in the metadata area |
| T2.7 | Empty optional fields handled | Set `demo_url: ""` and `repo_url: ""` in frontmatter | No broken links, no empty buttons rendered |
| T2.8 | Slug used for URL path | Check output file path | File is at `output/projects/twitter-bookmark-scraper/index.html` (slug-based) |

---

### T3: Markdown Rendering

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T3.1 | Headings rendered | Check for `## What it does` in source | HTML contains `<h2>` with "What it does" |
| T3.2 | Paragraphs rendered | Check body content | Text wrapped in `<p>` tags, not raw text |
| T3.3 | Lists rendered | Include a bullet list in content | HTML contains `<ul>` and `<li>` elements |
| T3.4 | Code blocks rendered | Include a `code snippet` in content | HTML contains `<code>` elements |
| T3.5 | Body is inside content div | Inspect HTML | Rendered markdown wrapped in element with class `content` |
| T3.6 | No raw markdown visible | View page in browser | No `##`, `**`, `- ` or other markdown syntax visible as text |

---

### T4: Template Structure

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T4.1 | HTML5 doctype | View page source | Starts with `<!DOCTYPE html>` |
| T4.2 | Page title set | Check `<title>` tag | Contains "Twitter Bookmark Scraper" and "Ship Log" |
| T4.3 | CSS linked | Check `<head>` | Contains `<link rel="stylesheet" href="...style.css">` |
| T4.4 | Google Fonts loaded | Check `<head>` | Contains font preconnect and/or link to Google Fonts |
| T4.5 | Nav bar present | View page | Nav contains "Ship Log" title and links: Projects, Thinking, Reading, Now, About |
| T4.6 | Footer present | View page | Footer visible at bottom with site credit text |
| T4.7 | Main content area | View page source | Content inside `<main>` element |
| T4.8 | Back link present | View page | "← All Projects" link pointing to `/projects/` |
| T4.9 | Extends base correctly | Compare with base.html | Project page has same nav/footer as base, content area differs |

---

### T5: Visual Design (Manual Browser Check)

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T5.1 | Typography loads | Open page, inspect fonts | Heading uses the display font (not system default). Body uses the body font. Fallback serif/sans visible briefly then replaced. |
| T5.2 | Color palette applied | Open page | Background is warm off-white (not pure #fff). Text is near-black (not pure #000). Links are teal/sage. |
| T5.3 | Max width ~720px | Resize browser to full width | Content doesn't stretch beyond ~720px; centered on wide screens |
| T5.4 | Whitespace generous | Visual scan | Clear spacing between sections. Content feels "airy", not cramped. |
| T5.5 | Status badge — shipped | Look at status badge | Solid background (teal/sage tone), white or light text, "shipped" label |
| T5.6 | Tag pills display | Look at tags area | Each tag in a small rounded pill/chip. Subtle background. Inline/wrap layout. |
| T5.7 | Nav styling | Look at nav bar | Clean horizontal layout. Site title left, links right. Accent color on hover. |
| T5.8 | Link hover states | Hover over links | Color change or underline transition visible |
| T5.9 | Overall "ink on paper" feel | Subjective assessment | Page feels editorial, warm, intentional. Not generic/cold/SaaS-like. |
| T5.10 | No horizontal scroll | Shrink browser to 375px width | No horizontal overflow, content wraps naturally |

---

### T6: Edge Cases

| ID | Test | Steps | Expected Result |
|----|------|-------|-----------------|
| T6.1 | Long title | Edit frontmatter: set title to 80+ characters | Title wraps cleanly, no overflow |
| T6.2 | Many tags | Add 10 tags to frontmatter | Tags wrap to multiple lines, no overflow |
| T6.3 | No tags | Remove `tags` field from frontmatter | Page renders without errors, no empty tag container visible |
| T6.4 | No tools | Remove `tools` field from frontmatter | "Built with" section not displayed |
| T6.5 | Minimal body | Set body to a single sentence | Page renders, no layout collapse |
| T6.6 | Special chars in title | Set title to `"Testing <script> & 'quotes'"` | Characters escaped properly, no XSS, displays as text |
| T6.7 | Unicode in content | Include emoji and non-ASCII characters in body | Renders correctly (UTF-8 encoding) |

---

## Automated Test Script

Create `tests/test_v1_build.py` to automate the mechanical checks (T1, T2, T3, T4). Visual checks (T5) remain manual.

```python
"""
V1 build verification tests.
Run: python -m pytest tests/test_v1_build.py -v
"""
import subprocess
import shutil
from pathlib import Path
from html.parser import HTMLParser

OUTPUT_DIR = Path("output")
PROJECT_PAGE = OUTPUT_DIR / "projects" / "twitter-bookmark-scraper" / "index.html"


class TagFinder(HTMLParser):
    """Simple HTML parser to find elements and their content."""
    def __init__(self):
        super().__init__()
        self.tags = []  # list of (tag, attrs, content)
        self._current_tag = None
        self._current_data = ""

    def handle_starttag(self, tag, attrs):
        self._current_tag = (tag, dict(attrs))
        self._current_data = ""

    def handle_data(self, data):
        self._current_data += data

    def handle_endtag(self, tag):
        if self._current_tag and self._current_tag[0] == tag:
            self.tags.append((tag, self._current_tag[1], self._current_data.strip()))
            self._current_tag = None


def setup_module():
    """Run build before all tests."""
    result = subprocess.run(
        ["python", "build.py"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, f"Build failed: {result.stderr}"


# --- T1: Build Script Mechanics ---

def test_t1_1_build_succeeds():
    result = subprocess.run(["python", "build.py"], capture_output=True, text=True)
    assert result.returncode == 0

def test_t1_2_output_dir_exists():
    assert OUTPUT_DIR.exists()
    assert any(OUTPUT_DIR.iterdir())

def test_t1_3_idempotent():
    subprocess.run(["python", "build.py"], capture_output=True)
    first = PROJECT_PAGE.read_text(encoding="utf-8")
    subprocess.run(["python", "build.py"], capture_output=True)
    second = PROJECT_PAGE.read_text(encoding="utf-8")
    assert first == second

def test_t1_4_cleans_old_output():
    junk = OUTPUT_DIR / "junk.html"
    junk.write_text("junk")
    subprocess.run(["python", "build.py"], capture_output=True)
    assert not junk.exists()

def test_t1_5_static_copied():
    assert (OUTPUT_DIR / "static" / "css" / "style.css").exists()

def test_t1_6_project_page_exists():
    assert PROJECT_PAGE.exists()
    html = PROJECT_PAGE.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in html or "<!doctype html>" in html.lower()


# --- T2: Frontmatter Parsing ---

def _read_project_html():
    return PROJECT_PAGE.read_text(encoding="utf-8")

def test_t2_1_title():
    assert "Twitter Bookmark Scraper" in _read_project_html()

def test_t2_2_date():
    html = _read_project_html()
    assert "2025-02-10" in html or "Feb" in html  # accept formatted date too

def test_t2_3_status_badge():
    html = _read_project_html()
    assert "shipped" in html.lower()
    assert "status-badge" in html

def test_t2_4_tags():
    html = _read_project_html()
    for tag in ["python", "cli", "api", "obsidian"]:
        assert tag in html

def test_t2_5_tools():
    html = _read_project_html()
    assert "claude-code" in html or "Claude Code" in html

def test_t2_7_empty_optional_no_broken_links():
    html = _read_project_html()
    # If demo_url and repo_url are empty, their link buttons should not appear
    assert 'href=""' not in html


# --- T3: Markdown Rendering ---

def test_t3_1_headings():
    html = _read_project_html()
    assert "<h2>" in html or "<h2 " in html

def test_t3_2_paragraphs():
    html = _read_project_html()
    assert "<p>" in html

def test_t3_5_content_wrapper():
    html = _read_project_html()
    assert 'class="content"' in html or "class='content'" in html

def test_t3_6_no_raw_markdown():
    html = _read_project_html()
    # Crude check: look for markdown syntax outside of code blocks
    # This won't catch everything but catches obvious failures
    assert "\n## " not in html  # raw heading markers


# --- T4: Template Structure ---

def test_t4_1_doctype():
    html = _read_project_html()
    assert html.strip().lower().startswith("<!doctype html>")

def test_t4_2_title_tag():
    html = _read_project_html()
    assert "<title>" in html
    assert "Twitter Bookmark Scraper" in html

def test_t4_3_css_linked():
    html = _read_project_html()
    assert "style.css" in html
    assert "<link" in html

def test_t4_5_nav_links():
    html = _read_project_html()
    for section in ["Projects", "Thinking", "Reading", "Now", "About"]:
        assert section in html

def test_t4_8_back_link():
    html = _read_project_html()
    assert "/projects/" in html
```

---

## Test Execution Sequence

| Phase | What | How |
|-------|------|-----|
| **1. Build** | Run `python build.py` | Terminal — verify exit code 0 and output message |
| **2. Automated** | Run `python -m pytest tests/test_v1_build.py -v` | All T1–T4 checks pass (green) |
| **3. Serve** | Run `python -m http.server 8000 -d output` | No errors starting server |
| **4. Visual** | Open `http://localhost:8000/projects/twitter-bookmark-scraper/` | Walk through T5.1–T5.10 manually in browser |
| **5. Edge cases** | Modify frontmatter per T6 cases, rebuild, check | No crashes, graceful rendering |

---

## V1 Done Criteria (All Must Pass)

- [ ] `python build.py` exits 0
- [ ] `output/projects/twitter-bookmark-scraper/index.html` exists
- [ ] `output/static/css/style.css` exists
- [ ] All automated tests pass (T1–T4)
- [ ] Page displays in browser with correct typography and color palette (T5.1, T5.2)
- [ ] Status badge shows "shipped" with solid styling (T5.5)
- [ ] Tag pills display correctly (T5.6)
- [ ] Nav bar and footer present (T5.7)
- [ ] Content max-width ~720px (T5.3)
- [ ] No horizontal scroll at 375px mobile width (T5.10)
- [ ] No raw markdown visible — all rendered to HTML (T3.6)
