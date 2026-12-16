---
type: architecture
title: Plugin System Architecture
description: Architecture of Open WebUI plugins covering Tools, Valves, Actions, Filters, and Pipes.
tags: [owui, plugins, architecture, open-webui, valves]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-16T11:59:51.378Z
sources:
  - id: openwiki-source-740e12cea1cc060c65326577
    resource: repo://docs/plugin_development.md
generated: { by: "opencode", at: "2026-12-16T11:59:51.378Z" }
---

# Plugin System Architecture

## Overview
Open WebUI plugins extend functionality via four distinct entry points:
- **Tools**: Model-callable functions decorated with documentation and Pydantic models.
- **Actions**: UI buttons and user-invoked interactions within chat interfaces.
- **Filters**: Pre- and post-processing interceptors for user messages and model completions.
- **Pipes**: Full pipeline routers and manifold adapters.

## Valves & Configuration
Plugins use a nested `Valves` class (subclassing Pydantic's `BaseModel`) to expose user-configurable and admin-configurable parameters through the Open WebUI settings UI.
