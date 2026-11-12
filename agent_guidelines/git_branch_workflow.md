## Branch and Pull Request Workflow

**Never commit directly to `main`.** All AI-generated changes must go through a
branch and pull request, without exception.

---

### Step 1 — Create a new branch

Always branch from an up-to-date `main`:

```bash
git checkout main
git pull origin main
git checkout -b <descriptive-branch-name>
```

**Branch naming rules:**

- Lowercase, hyphen-separated words only.
- Describe the change concisely (e.g., `add-nginx-health-check`,
  `fix-postgresql-backup-commands`, `update-git-workflow-docs`).
- Do not use generic names such as `fix`, `update`, `changes`, or `patch`.

---

### Step 2 — Stage and commit

Follow `agent_guidelines/atomic_commit.md` for staging and commit message
conventions:

```bash
git add <relevant files>
git commit -m "<type>(<scope>): <summary>"
```

---

### Step 3 — Push the branch

```bash
git push origin <descriptive-branch-name>
```

---

### Step 4 — Open a pull request

Open a pull request targeting `main` with:

- A clear, descriptive PR title.
- A short description of what was changed and why.

---

### Step 5 — Do not merge without instruction

Do not merge the pull request. Leave it open for user review unless the user
explicitly instructs you to merge it.

---

### Step 6 — Clean up the branch after merging

If you created a new branch and the user instructs you to merge its pull
request in the same session, delete both the local and remote branch once the
merge succeeds and leave the working tree on an up-to-date `main`:

```bash
gh pr merge <pr-number> --merge --delete-branch
```

If merging without `--delete-branch` (or via another method), clean up manually
after the merge:

```bash
git checkout main
git pull origin main
git branch -d <descriptive-branch-name>
git push origin --delete <descriptive-branch-name>
```

Only delete the branch created for the merged pull request; do not delete
unrelated existing branches unless explicitly instructed.

---

### Prohibitions

- Do not commit directly to `main` for any reason, including small or trivial
  changes.
- Do not force-push to `main` or any shared branch.
- Do not bypass this workflow without explicit user instruction.
