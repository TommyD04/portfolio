"""
V1 build verification tests.

Run: python -m pytest tests/test_v1_build.py -v
"""

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
OUTPUT_DIR = BASE_DIR / "output"
PROJECT_PAGE = OUTPUT_DIR / "projects" / "twitter-bookmark-scraper" / "index.html"


def setup_module():
    """Run build before all tests."""
    result = subprocess.run(
        [sys.executable, "build.py"],
        capture_output=True,
        text=True,
        cwd=str(BASE_DIR),
    )
    assert result.returncode == 0, f"Build failed: {result.stderr}"


def _read_project_html():
    return PROJECT_PAGE.read_text(encoding="utf-8")


# --- T1: Build Script Mechanics ---

class TestBuildMechanics:

    def test_build_succeeds(self):
        result = subprocess.run(
            [sys.executable, "build.py"],
            capture_output=True,
            text=True,
            cwd=str(BASE_DIR),
        )
        assert result.returncode == 0
        assert "project page(s)" in result.stdout

    def test_output_dir_exists(self):
        assert OUTPUT_DIR.exists()
        assert any(OUTPUT_DIR.iterdir())

    def test_idempotent(self):
        subprocess.run(
            [sys.executable, "build.py"],
            capture_output=True,
            cwd=str(BASE_DIR),
        )
        first = PROJECT_PAGE.read_text(encoding="utf-8")
        subprocess.run(
            [sys.executable, "build.py"],
            capture_output=True,
            cwd=str(BASE_DIR),
        )
        second = PROJECT_PAGE.read_text(encoding="utf-8")
        assert first == second

    def test_cleans_old_output(self):
        junk = OUTPUT_DIR / "junk.html"
        junk.write_text("junk", encoding="utf-8")
        subprocess.run(
            [sys.executable, "build.py"],
            capture_output=True,
            cwd=str(BASE_DIR),
        )
        assert not junk.exists()

    def test_static_copied(self):
        assert (OUTPUT_DIR / "static" / "css" / "style.css").exists()

    def test_project_page_exists(self):
        assert PROJECT_PAGE.exists()
        html = _read_project_html()
        assert "<!doctype html>" in html.lower()


# --- T2: Frontmatter Parsing ---

class TestFrontmatterParsing:

    def test_title(self):
        assert "Twitter Bookmark Scraper" in _read_project_html()

    def test_date(self):
        html = _read_project_html()
        assert "2025-02-10" in html

    def test_status_badge(self):
        html = _read_project_html()
        assert "shipped" in html.lower()
        assert "status-badge" in html
        assert "status-badge--shipped" in html

    def test_tags(self):
        html = _read_project_html()
        for tag in ["python", "cli", "api", "obsidian"]:
            assert tag in html

    def test_tools(self):
        html = _read_project_html()
        assert "claude-code" in html

    def test_summary(self):
        html = _read_project_html()
        assert "pulls my Twitter bookmarks" in html

    def test_empty_optional_no_broken_links(self):
        html = _read_project_html()
        # Empty demo_url and repo_url should not produce href=""
        assert 'href=""' not in html

    def test_slug_used_for_path(self):
        assert "twitter-bookmark-scraper" in str(PROJECT_PAGE)


# --- T3: Markdown Rendering ---

class TestMarkdownRendering:

    def test_headings_rendered(self):
        html = _read_project_html()
        assert "<h2>" in html

    def test_paragraphs_rendered(self):
        html = _read_project_html()
        assert "<p>" in html

    def test_lists_rendered(self):
        html = _read_project_html()
        assert "<ul>" in html
        assert "<li>" in html

    def test_strong_rendered(self):
        html = _read_project_html()
        assert "<strong>" in html

    def test_content_wrapper(self):
        html = _read_project_html()
        assert 'class="content"' in html

    def test_no_raw_markdown_headings(self):
        html = _read_project_html()
        # Raw markdown ## should not appear outside code blocks
        lines = html.split("\n")
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("## ") and "<" not in stripped:
                assert False, f"Raw markdown heading found: {stripped}"


# --- T4: Template Structure ---

class TestTemplateStructure:

    def test_doctype(self):
        html = _read_project_html()
        assert html.strip().lower().startswith("<!doctype html>")

    def test_title_tag(self):
        html = _read_project_html()
        assert "<title>" in html
        assert "Twitter Bookmark Scraper" in html
        assert "Ship Log" in html

    def test_css_linked(self):
        html = _read_project_html()
        assert "style.css" in html
        assert "<link" in html

    def test_google_fonts_preconnect(self):
        html = _read_project_html()
        assert "fonts.googleapis.com" in html

    def test_nav_present(self):
        html = _read_project_html()
        assert "site-nav" in html
        assert "Ship Log" in html  # site title in nav

    def test_nav_links(self):
        html = _read_project_html()
        for section in ["Projects", "Thinking", "Reading", "Now", "About"]:
            assert section in html

    def test_footer_present(self):
        html = _read_project_html()
        assert "site-footer" in html

    def test_main_element(self):
        html = _read_project_html()
        assert "<main" in html
        assert "</main>" in html

    def test_back_link(self):
        html = _read_project_html()
        assert "/projects/" in html
        assert "All Projects" in html
