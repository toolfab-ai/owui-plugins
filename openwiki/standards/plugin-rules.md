---
type: standard
title: Plugin Standards & Compliance
description: Mandatory standards for Open WebUI plugin documentation, metadata, testing, and release workflows.
tags: [owui, plugins, standards, compliance, testing]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-16T11:59:51.378Z
sources:
  - id: openwiki-source-ff2a22ffb8f4cf9ee20e498c
    resource: repo://docs/plugin_readme_template.md
generated: { by: "opencode", at: "2026-12-16T11:59:51.378Z" }
---

# Plugin Standards & Compliance

## Overview
Every plugin created in `owui-plugins` must conform to strict repository templates and compliance guidelines.

## Required Documentation & Metadata
- **README.md**: Must follow `docs/plugin_readme_template.md` documenting UI-based installation (Install from URL / Community).
- **Metadata Frontmatter**: Every entry file must include a module-level docstring matching `docs/plugin_meta_template.md`.
- **Testing**: Plugins require unit and integration tests under `tests/`.
