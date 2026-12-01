# Contributing guide

This document describes the development workflow for this project: how work is tracked,
how branches and commits are named, and how changes get into `main`.

The workflow is based on [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)
and [Conventional Commits](https://www.conventionalcommits.org/).

## Overview

Every change follows the same path:

```
Issue  →  Branch  →  Commits  →  Pull request  →  Merge commit into main  →  Delete branch
```

- `main` is always in a working state. Nobody commits directly to `main`.
- Each piece of work has an issue, a branch and a pull request.

## 1. Work types

The same set of types is used for labels, branch prefixes and commit types.

| Type       | Use                                                | Label | Branch prefix | Commit type |
|------------|----------------------------------------------------|:-----:|:-------------:|:-----------:|
| `feat`     | New feature                                        | ✅    | `feat/`       | `feat`      |
| `fix`      | Bug fix                                            | ✅    | `fix/`        | `fix`       |
| `hotfix`   | Urgent fix for a deployed version (see section 7)  | ✅    | `hotfix/`     | `fix`       |
| `refactor` | Code improvement without behavior change           | ✅    | `refactor/`   | `refactor`  |
| `test`     | Add or update tests                                | ✅    | `test/`       | `test`      |
| `docs`     | Documentation                                      | ✅    | `docs/`       | `docs`      |
| `ci`       | CI/CD pipelines (GitHub Actions)                   | ✅    | `ci/`         | `ci`        |
| `build`    | Dockerfile, dependencies, requirements             | ✅    | `build/`      | `build`     |
| `chore`    | Maintenance that fits none of the above            | ✅    | `chore/`      | `chore`     |

> `hotfix` exists only as a label and branch prefix. Conventional Commits has no `hotfix` type,
> so hotfix commits use `fix`.

Status labels kept from GitHub's defaults: `duplicate`, `invalid`, `question`, `wontfix`.

## 2. Issues and project board

1. Create an issue for each piece of work, with:
   - A short title describing the goal.
   - A **Description** section: what and why.
   - An **Acceptance criteria** section: a checklist that defines when the work is done.
2. Add the matching **type label**, assign it and add it to the **Gym Tracker** project board.
3. The board has three columns:
   - **Todo**: planned, not started.
   - **In Progress**: being worked on. Move the issue here when you create its branch.
   - **Done**: finished. Issues move here automatically when they are closed.

Findings that are out of scope for the current pull request (for example, during a review)
become new issues instead of being added to the current branch.

## 3. Branches

Always start from an up-to-date `main`:

```bash
git switch main
git pull
git switch -c <type>/<issue-number>-<short-description>
```

Rules for the name:
- Lowercase, words separated by hyphens.
- Include the issue number, so the branch can be traced back to its issue.
- Keep the description short (2–4 words).

Examples:

```
feat/1-users-endpoints
fix/3-duplicate-email-409
chore/4-database-url-env
docs/5-contributing-guide
hotfix/12-users-500
```

## 4. Commits

### Format

```
<type>(<scope>): <summary>

<optional body: why the change was made>
```

- **type**: one of the commit types from section 1.
- **scope**: the part of the project affected. Common scopes:
  `users`, `workouts`, `sessions`, `db`, `deps`, `docker`, `ci`, `k8s`, `infra`, `readme`, `git`, `github`.
- **summary**: in English, in the imperative mood ("add", not "added"), lowercase, no final period.

Examples:

```
feat(users): add users endpoints with email and phone validation
fix(users): return 409 on duplicate email
build(deps): add pydantic email support
docs(readme): update project description
chore(git): ignore CLAUDE.md
```

### One commit per concern

A branch can contain several commits, but each commit does one thing.
Use `git add <files>` to commit only the files that belong together, and check with `git status`:

```bash
git add models.py schemas.py main.py
git status
git commit -m "feat(users): add users endpoints"

git add README.md
git commit -m "docs(readme): update project description"
```

To remove a file from the staging area without losing changes: `git restore --staged <file>`.

## 5. Pull requests

1. Push the branch:
   ```bash
   git push -u origin <branch-name>
   ```
2. Open a pull request to `main` on GitHub.
3. **Title**: same format as a commit (`<type>(<scope>): <summary>`).
4. **Description**: filled in from the [pull request template](.github/pull_request_template.md):
   - `Closes #<issue-number>`, so the issue closes automatically on merge.
   - What the PR does and how it was tested.
   - The checklist.
5. Add the type label, assign it and add it to the project board.
6. Review the PR before merging: changes, checklist, and that GitHub reports no conflicts.

## 6. Merging

Pull requests are merged with **"Create a merge commit"**.

This keeps every commit of the branch in `main` and adds a merge commit for each pull request.
It gives two views of the history:

```bash
git log --oneline --graph        # full history, including the commits inside each branch
git log --oneline --first-parent # compact view: one merge commit per pull request
```

After merging:

1. Delete the branch on GitHub (or enable *Settings → General → Automatically delete head branches*).
2. Update the local repository and delete the local branch:
   ```bash
   git switch main
   git pull
   git branch -d <branch-name>
   git fetch --prune
   ```

A merged pull request can always be inspected on GitHub, and its branch can be restored from
the pull request page if needed.

## 7. Hotfixes

| | `fix` | `hotfix` |
|---|---|---|
| Where is the bug? | In development, or minor | In a deployed version |
| Urgency | Goes out with the next release | Must be fixed and deployed now |
| Release | Next regular version | Immediate patch version (e.g. `v0.2.0` → `v0.2.1`) |

Procedure:

1. Commit any work in progress on the current branch.
2. Create the hotfix branch **from `main`**, not from the current feature branch,
   so unfinished work is not deployed:
   ```bash
   git switch main
   git pull
   git switch -c hotfix/<issue-number>-<short-description>
   ```
3. Fix, open a pull request with the `hotfix` label, merge it and publish a patch version.
4. Go back to the feature branch and bring in the fix from `main`.

## 8. Versioning

Once the project is deployable, releases are tagged with [Semantic Versioning](https://semver.org/):
`vMAJOR.MINOR.PATCH`.

| Change | Version bump | Example |
|---|---|---|
| `fix` | PATCH | `v0.2.0` → `v0.2.1` |
| `feat` | MINOR | `v0.2.1` → `v0.3.0` |
| Breaking API change | MAJOR | `v0.3.0` → `v1.0.0` |

A `CHANGELOG.md` will be generated from the Conventional Commits history as part of the CI/CD pipeline.

## 9. Good practices

- One branch = one task. Do not mix unrelated changes in the same commit or pull request.
- Keep branches small and short-lived.
- No debug prints or obsolete comments in merged code.
  Comments that explain how something works are welcome: this is also a learning project.
- Mark pending work with `TODO` and known problems with `FIXME`.
