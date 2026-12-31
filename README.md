# Patchwork

> **Fictional story and code.** Patchwork is the practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/). The company is real, the
> hackathon, the team and this code are invented. Some problems in this repository are deliberate:
> the course teaches how to set MegaLinter up to find them.

Patchwork gathers the open pull requests of all your repositories in one place and suggests who
should review each of them. It won the internal 48-hour hackathon.

## What is inside

- `api/`: the Python service that reads the pull requests and scores the reviewers
- `web/`: the TypeScript page that lists them
- `scripts/`: deployment and backup helpers
- `db/`: the database schema
- `config/`: the settings and the list of reviewers

## Environment variables

Secrets are not stored in the repository. Set these in your shell, or in the
secret store of the server:

| Variable                   | Used for                                                                                                           |
|----------------------------|--------------------------------------------------------------------------------------------------------------------|
| `PATCHWORK_API_KEY`        | Key sent to the code host to read the open pull requests. Required to read them                                    |
| `PATCHWORK_DIGEST_WEBHOOK` | URL of the daily digest, password included, referenced by `config/notifications.yml`. Nothing sends the digest yet |

```bash
export PATCHWORK_API_KEY="<your key>"
export PATCHWORK_DIGEST_WEBHOOK="<webhook URL>"
```

## Run it

```bash
cd api && python -m patchwork.app octo/demo
# or choose how many reviewers to suggest (default: 3)
python -m patchwork.app octo/demo 5
```

The API will receive the repository name and return the suggested reviewers.

The design notes are in the [hackathon wiki](https://github.com/oxsecurity/patchwork-hackathon-notes/wiki).

## Git hooks

MegaLinter can check your code on each commit (staged files) and on each push
(whole repository), without Docker. It runs the linters listed in
`NATIVE_LINTERS` in `.mega-linter.yml`. CI runs more linters, so a pull request
can still fail after the hooks pass.

You need Node.js, [uv](https://docs.astral.sh/uv/) and, on Windows, Git Bash.
Each of us installs the hooks once per clone, from the repository folder:

```bash
# Install the linters, then the git hooks
npx mega-linter-runner@beta --install-linters
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
```

Some linters, such as ESLint, can run code from this repository. The hooks skip
them until you approve the repository on your machine. Review the configuration,
then run this in a terminal:

```bash
npx mega-linter-runner@beta --approve-repo
```

The approval is asked again when the linter configuration changes.

The hooks can fix files, and they stop the commit or the push when errors remain.
Review the fixes and stage them before you try again. To remove the hooks, run
`npx mega-linter-runner@beta --uninstall-hooks`.
