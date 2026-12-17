# Fare service

When a passenger picks a destination, the app sends a fare request. This service
looks up live traffic, calculates the fare and sends it back. A fare normally
arrives in under a second.

This is a fictional company. All data was generated for a workshop.

## The complaint

Our monitoring system raises hundreds of alerts every day for passengers who did
not see a fare. Usually a second try works. The team thinks it is a small issue.

Is it?

## Files

| File | What it holds |
|---|---|
| `fare_service/` | The service code |
| `data/fare_requests.csv` | Every fare request, stamped by our gateway. `app_closed_at` is filled in when the passenger closed the app before seeing a fare |
| `data/logs/*.jsonl` | Service logs, one file per UTC day |
| `data/alerts.csv` | Alerts from the monitoring system, raised when the app showed no fare within 10 seconds |
| `data/releases.csv` | Releases of this service |
| `data/private/` | Passenger names, phone numbers and addresses. Closed to Claude, see below |

Times are UTC, except `alerts.csv`, which the monitoring system exports in Pakistan
time (UTC+5). The log shipper can occasionally deliver the same line twice.

## Guardrails

`.claude/settings.json` sets limits for Claude Code in this folder:

- It can't open `data/private/`. You don't need personal data to find the cause.
- It can read the rest of `data/`, but not change it.
- Its shell commands run in a sandbox, so a script can't get around the first two
  limits. The sandbox works on macOS, Linux and WSL2. On Windows without WSL2,
  only the basic rules apply.

Names, numbers and addresses in `data/private/` are invented.

## Agents

`.claude/agents/` has five agents for Claude Code. Each one is a short text file
with one job and a list of tools it may use.

| Agent | Job |
|---|---|
| `log-investigator` | Finds the causes in the logs and reports them with numbers |
| `test-writer` | Writes a test that fails because of the bug |
| `bug-fixer` | Makes the smallest code change that fixes a known cause |
| `incident-writer` | Drafts a short update for people who are not engineers |
| `code-reviewer` | Reviews code. It can read, but not edit |

## Tests

    python3 -m unittest
