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

## What it does

A command-line tool that connects to the Twitter/X API, pulls down all of my bookmarked tweets, and converts each one into a structured markdown file. Each file includes the tweet text, author, date, any URLs, and auto-generated tags based on content.

The output is designed to drop straight into an Obsidian vault. Every bookmark becomes a note you can link to, search, and build on — instead of disappearing into Twitter's infinite scroll.

The tool runs as a simple Python script: authenticate, fetch, transform, write. No GUI, no web app, just a pipeline that does one thing well.

## What I learned

**Pipeline thinking changes how you architect.** Breaking the work into extract → transform → load made every piece independently testable and replaceable. When Twitter changed their API response format, I only had to touch the extract step. When I wanted to change the markdown output, only the load step changed. The transform step — normalizing dates, cleaning text, generating tags — never moved.

**API rate limits are a design constraint, not a bug.** Twitter's API has aggressive rate limits on bookmark endpoints. Instead of fighting this, I built the tool to be resumable — it tracks the last bookmark ID fetched and picks up where it left off. This turned a frustrating limitation into a feature: you can run it daily as a quick sync rather than a massive one-time pull.

**Obsidian's filesystem-as-database model is underrated.** By outputting plain markdown files with YAML frontmatter, the bookmarks immediately become first-class citizens in Obsidian. You can use Dataview to query them, link them to project notes, or surface them in daily notes. The tool doesn't need to know anything about Obsidian — it just writes files that happen to be compatible.

## What's next

- Add support for filtering bookmarks by keyword or date range before export
- Experiment with using an LLM to auto-generate better tags and one-line summaries
- Build a companion tool that does the same thing for Bluesky bookmarks
