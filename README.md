# daily-dev-notes

Small daily dev notes, posted automatically by GitHub Actions.

| Workflow | What it adds | Runs (UTC) | Runs (Sri Lanka) |
|---|---|---|---|
| **Learning Log** | One short "today I learned" note in `learning-log/YYYY-MM.md` | 01:17, 07:43 | 06:47, 13:13 |
| **Snippet of the Day** | A useful code snippet in `snippets/YYYY/` | 03:29, 10:11 | 08:59, 15:41 |
| **Heartbeat** | Updates `heartbeat/status.json` and `HISTORY.md` | 05:07, 13:37, 18:53 | 10:37, 19:07, 00:23 |

That's 7 runs a day across 3 independent workflows, so one missed run doesn't leave the day empty.

## Setup

1. Create a new **public** repo (not a fork), for example `daily-dev-notes`.
2. Upload everything in this folder, including the hidden `.github` folder, to the `main` branch.
3. Go to **Settings → Actions → General → Workflow permissions**, choose **Read and write permissions**, and click Save.
4. Go to the **Actions** tab and enable workflows if GitHub asks.
5. Run each workflow once by hand (**Actions → pick a workflow → Run workflow**) to check that it works.

### Make sure the commits count toward your graph

By default, commits use your GitHub no-reply email (`ID+username@users.noreply.github.com`), which already counts toward your graph.
If you'd rather use a specific email, add these under **Settings → Secrets and variables → Actions → Variables**:

- `GIT_EMAIL`: an email that's verified on your GitHub account
- `GIT_NAME`: your name (optional)

## Changing the schedule

Edit the `cron:` lines in `.github/workflows/*.yml`. Times are **UTC**.
Use odd minutes like `17` or `43`. GitHub often delays or drops runs scheduled at `:00`.
