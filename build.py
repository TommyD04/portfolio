"""
Ship Log — Static Site Build Script

Reads markdown content with YAML frontmatter from content/,
renders Jinja2 templates, and outputs a static site to output/.

Usage: python build.py
"""

from pathlib import Path
import shutil
import frontmatter
import markdown
from jinja2 import Environment, FileSystemLoader

# Directories
BASE_DIR = Path(__file__).parent
CONTENT_DIR = BASE_DIR / "content"
TEMPLATE_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = BASE_DIR / "output"


def clean_output():
    """Delete and recreate the output directory."""
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)


def load_content(subdir):
    """Read all .md files from a content subdirectory.

    Returns a list of dicts, each containing frontmatter fields
    plus a 'body' key with the markdown rendered to HTML.
    """
    entries = []
    content_path = CONTENT_DIR / subdir

    if not content_path.exists():
        return entries

    for md_file in sorted(content_path.glob("*.md")):
        post = frontmatter.load(str(md_file))
        entry = dict(post.metadata)
        entry["body"] = markdown.markdown(
            post.content,
            extensions=["fenced_code", "tables"]
        )
        entry["word_count"] = len(post.content.split())
        entries.append(entry)

    return entries


def load_single(filepath):
    """Read a single .md file (e.g., now.md, about.md).

    Returns a dict with frontmatter fields plus 'body' as rendered HTML.
    """
    md_path = CONTENT_DIR / filepath

    if not md_path.exists():
        return None

    post = frontmatter.load(str(md_path))
    entry = dict(post.metadata)
    entry["body"] = markdown.markdown(
        post.content,
        extensions=["fenced_code", "tables"]
    )
    return entry


def sort_by_date(entries, date_field="date", reverse=True):
    """Sort entries by a date field, most recent first."""
    return sorted(
        entries,
        key=lambda e: str(e.get(date_field, "")),
        reverse=reverse,
    )


def render_template(env, template_name, context, output_path):
    """Render a Jinja2 template and write it to the output directory."""
    template = env.get_template(template_name)
    html = template.render(**context)

    out_file = OUTPUT_DIR / output_path
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html, encoding="utf-8")


def build_project_pages(env, projects):
    """Render each project's detail page."""
    for project in projects:
        render_template(
            env,
            "project_detail.html",
            {"project": project},
            f"projects/{project['slug']}/index.html",
        )


def copy_static():
    """Copy static assets to the output directory."""
    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, OUTPUT_DIR / "static")


def main():
    """Build the static site."""
    clean_output()

    env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))

    # Load content
    projects = sort_by_date(load_content("projects"))

    # Build pages
    build_project_pages(env, projects)

    # Copy static assets
    copy_static()

    print(f"Built {len(projects)} project page(s) -> output/")


if __name__ == "__main__":
    main()
