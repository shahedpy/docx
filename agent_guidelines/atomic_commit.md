## Atomic Commit Guidelines

When creating Git commits, always prefer **atomic commits**.

An atomic commit must represent **one logical change** that can be understood, reviewed, reverted, and cherry-picked independently.

### Rules

- Keep each commit focused on a **single purpose**.
- Do not combine unrelated features, fixes, refactors, documentation, formatting, or cleanup into one commit.
- Review all changed files and hunks before committing.
- Group changes by their logical relationship, not simply by filename.
- If one file contains changes for multiple purposes, stage only the relevant hunks for each commit.
- Use `git diff` and `git diff --staged` to verify exactly what will be committed.
- Do not use `git add .` or `git add -A` blindly when the working tree contains unrelated changes.
- Separate refactoring from behavioral changes whenever practical.
- Separate formatting-only changes from functional changes.
- Separate dependency/configuration changes when they are independently meaningful.
- Tests that directly verify a feature or fix should normally be committed together with that change.
- Documentation directly required by a feature may be included with the feature; unrelated documentation updates should be separate.
- Never include temporary files, debug code, generated artifacts, secrets, credentials, or unrelated local changes.
- Preserve existing user changes that are outside the scope of the current task.

### Before Every Commit

1. Inspect the working tree with `git status`.
2. Inspect the relevant diff.
3. Identify the logical changes present.
4. Split unrelated changes into separate commits.
5. Stage only the files or hunks belonging to the current logical change.
6. Review the staged diff with `git diff --staged`.
7. Commit only when the staged changes form one complete, coherent unit.

### Commit Message

The commit message should describe the single logical change clearly and concisely.

Prefer:

`fix: correct database connector alignment`

`feat: add dark mode support for SVG diagrams`

`docs: add MikroTik CLI command reference`

Avoid:

`update files`

`various fixes`

`fix UI and docs and refactor`

### Principle

> One commit = one logical change.

If several independent changes are present, create several atomic commits rather than one large commit.
