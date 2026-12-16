---
name: daily-todo
description: Build the user's to-do list for the day from a markdown file describing what is expected of them today, by comparing it with the real state of the project (docs, README, recent git history, actual code). Use when the user asks to prepare, write or plan their daily to-do, or gives a "day" / expectations .md file. Writes only .tmp/daily/<MM-DD>.md, never touches code.
argument-hint: <path to the file describing today's expectations>
---

# daily-todo

Turn "what is expected of me today" into a concrete, ordered, verifiable to-do list that already reflects what exists in the code.

**Input:** the path of a `.md` file describing today's expectations (the skill argument). If no path is given, ask for it. If the file is missing or empty, say so and stop.

**Hard rule:** read-only on the project. The only file you create or overwrite is `.tmp/daily/<MM-DD>.md` (today's date, month then day, for example `11-05.md`). Never modify code, docs or tests. If that file already exists, read it first and keep the user's own ticks and notes instead of overwriting them blindly.

## Steps

1. **Understand the project.** Read `README*` and everything useful in `docs/` (goal, architecture, conventions, rules). Run `git log --oneline -15` and `git status` to see recent work and the current branch.
2. **Survey the code.** Explore the source tree and tests. Do not trust the docs alone: they may lag behind the code. For each thing you will mention, note whether it is implemented, partial or missing.
3. **Read today's expectations** from the input file. Note deliverables, durations, constraints (scope, branch, naming, deadlines, who depends on whom).
4. **Compare.** For each expectation decide: already done in the code, to do, or blocked by something else. A task counts as done only if you saw it in the code or the git history.
5. **Write the to-do** in `.tmp/daily/<MM-DD>.md`, following `template.md` in this folder (same structure, titles, checkbox style). Rules:
   - one task = one concrete, verifiable action ("create `X` with methods `a()` and `b()`"), never "work on X";
   - order by real dependencies (what unblocks the rest comes first);
   - name the file(s) concerned by each task;
   - tick `[x]` what is already done in the code, `[/]` what is partial;
   - follow the project's working method if the expectations or docs state one (for example tests before code), as separate tasks;
   - include the final delivery steps the expectations ask for (build, commit, push, notify).
6. **Finish with a short summary in the chat:** what is already in place, ambiguous points in the expectations, possible blockers. If an expectation is ambiguous, flag it there: never invent an interpretation.

## Language

Write the to-do in the language of the expectations file.
