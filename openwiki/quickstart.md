---
type: overview
title: OWUI Plugins Quickstart
description: Developer entrypoint and documentation for the ToolFab Open WebUI plugins repository.
tags: [owui, plugins, quickstart, overview]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-16T11:59:51.378Z
sources:
  - id: openwiki-source-23775c3de52f3ab95a13cb8b
    resource: repo://README.md
generated: { by: "opencode", at: "2026-12-16T11:59:51.378Z" }
---

# OWUI Plugins Quickstart

## Welcome to owui-plugins
This repository hosts custom Open WebUI plugins, tools, filters, actions, and pipes developed by ToolFab.

## Core Documentation
<!-- openwiki: broken internal link [/openwiki/architecture/plugin-system.md] link "/openwiki/architecture/plugin-system.md" is root-absolute, which no real consumer resolves against the repository root (not a coding agent reading the page, not GitHub's Markdown renderer, not a local viewer); use a path relative to this file instead. Fix the href or restore the target, then delete this comment. -->
- **[Plugin System Architecture](/openwiki/architecture/plugin-system.md)**: Details on Valves, Tools, Actions, Filters, and Pipes.
<!-- openwiki: broken internal link [/openwiki/standards/plugin-rules.md] link "/openwiki/standards/plugin-rules.md" is root-absolute, which no real consumer resolves against the repository root (not a coding agent reading the page, not GitHub's Markdown renderer, not a local viewer); use a path relative to this file instead. Fix the href or restore the target, then delete this comment. -->
- **[Plugin Standards & Compliance](/openwiki/standards/plugin-rules.md)**: Requirements for metadata, documentation templates, and tests.

## Development & Testing
- Uses `uv` for dependency management (`uv sync`).
- Tests run via `uv run pytest`.
