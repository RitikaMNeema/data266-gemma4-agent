# Contributing

`main` is protected. Nobody pushes to it directly — all changes go through a pull request.

## Workflow

1. Update your local `main`:
   ```bash
   git checkout main
   git pull
   ```
2. Create your own branch (use your name + what you're working on):
   ```bash
   git checkout -b <yourname>/<short-description>
   # e.g. git checkout -b ritika/data-loader
   ```
3. Commit your work and push the branch:
   ```bash
   git add <files>
   git commit -m "Describe the change"
   git push -u origin <yourname>/<short-description>
   ```
4. Open a pull request into `main` on GitHub.
5. **2 teammates must approve** before it can be merged. You cannot approve your own PR.
6. Resolve all review comments, then merge. Pushing new commits resets approvals.

## Rules

- Never push or force-push to `main`.
- Keep PRs small and focused on one change.
- Pull `main` into your branch regularly to avoid conflicts.
