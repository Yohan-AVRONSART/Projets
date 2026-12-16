---
name: daily-memos
description: Write short study notes ("mini-courses", one per ticked task) that explain the work done today so the user can understand it and redo it alone. Use when the user asks for memos, mini-courses, study notes or an explanation of what was done in the session, or after finishing a to-do list (.tmp/daily/<MM-DD>.md). Checks the real code and today's git history, writes only under .tmp/memos/, never touches code.
argument-hint: [optional path to the to-do file, default today's .tmp/daily/<MM-DD>.md]
---

# daily-memos

Turn today's finished tasks into mini-courses the user can read later to understand, and redo, what was built.

**Input:** today's to-do (`.tmp/daily/<MM-DD>.md`, or the path given as argument) and the work done in the session.

**Hard rule:** read-only on the project. Only write under `.tmp/memos/`. Never modify code, docs or tests.

## Steps

1. **Find the ticked tasks.** Read the to-do. List the tasks marked `[x]` (and `[/]` if useful), grouped by theme. If there is no to-do, work from the session and today's commits and say so.
2. **Check the real work.** For each ticked task, look at the actual code and the history of the day (`git log --since=midnight --stat`, `git show`, the files themselves), not only the conversation. Quote only code that exists.
3. **Plan the folder.** Look at the existing folders in `.tmp/memos/` and pick the next number: `.tmp/memos/<NN-theme>/` (two digits, then a short kebab-case theme). Inside, number the files in the order of the to-do: `00-index.md`, then `01-<topic>.md`, `02-<topic>.md`, and so on. Group very small tasks into one course; split a big task into several.
4. **Write one course per task** following `template-course.md` in this folder. Each course explains:
   - what was done and **why** (the problem it solves);
   - the new notions, in plain words, with an analogy;
   - key code excerpts taken from the real files, each with its path;
   - the traps, mistakes met and alternatives that could have been chosen.
   Keep the same format, tone and length as the template (about 50 to 70 lines). Reuse the language of the project's docs.
5. **Write the index** `00-index.md` following `template-index.md`: table of courses, suggested reading order, and the link with the "to explain orally" items of the to-do.
6. **Look at the courses you wrote once:** links between them work (previous, index, next), every code excerpt matches the current file.
7. **Finish with a recap in the chat:** the list of courses created and the notions most worth reviewing first.

## Honesty rules

- A ticked task with no clear trace in the code, the git history or the conversation: **say so in the recap and in the course**, never invent what happened.
- Things you could not verify (a CI result, a coverage report, an answer from a teammate) are written as unverified.
- If the user did the work themselves, describe it from the code; do not claim you did it, and do not claim they did what you cannot see.
