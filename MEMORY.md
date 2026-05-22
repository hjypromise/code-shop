# Project Memory

## Project
- Name: `code-shop`
- Type: Vue single page app
- Stack: `Vue 3 + Vite + CSS`

## Current State
- The Todo List app has been migrated from static HTML/CSS/JS to a standard Vue 3 + Vite project.
- Main files:
  - `index.html`
  - `package.json`
  - `vite.config.js`
  - `src/main.js`
  - `src/App.vue`
  - `src/style.css`
- Current features:
  - add todo
  - mark complete / uncomplete
  - filter by `all`, `active`, `completed`
  - delete single todo
  - clear completed todos
  - local persistence with `localStorage`
  - summary counters and completion rate

## Notes
- Use `npm.cmd` instead of `npm` in PowerShell because `npm.ps1` is blocked by the local execution policy.
- The app should be run through Vite, not opened directly as `file://index.html`.
- Existing todo data is preserved with the same `localStorage` key: `todo-list-items`.

## Good Next Steps
- add edit-in-place for todo items
- add drag-and-drop sorting
- add due date / priority
- add dark mode or theme switch
- add export / import for todo data

## Handoff
- If a new session starts, first read this file, then inspect `src/App.vue`, `src/style.css`, and `package.json`.
