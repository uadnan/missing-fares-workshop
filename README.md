# The case of the missing fares

It's nearly midnight and you need a ride. The app keeps loading and never shows a
fare. You restart it, it works, and you forget about it.

The monitoring system didn't forget. It raises hundreds of alerts like yours every
day. You're the new engineer, and your manager says: "Small issue. Take a look?"

**Your task: find out why passengers see no fare, and prove it.**

The company is fictional and all the data was generated for a workshop.

## Option 1: Claude chat (no coding)

1. Download [chat-pack.zip](https://github.com/uadnan/missing-fares-workshop/raw/main/chat-pack.zip) (about 200 KB) and unzip it.
2. Open [claude.ai](https://claude.ai) and upload the four files to a new chat.
3. Use the prompts below.

## Option 2: Claude Code

You need [Claude Code](https://code.claude.com/docs) and Python 3. The project has
the app's code, its tests and ten days of logs (about 53 MB).

    git clone https://github.com/uadnan/missing-fares-workshop
    cd missing-fares-workshop/missing-fares
    git switch step-2-agents
    claude

Start Claude Code inside the `missing-fares` folder, or its guardrails won't load.

## Four prompts to start with

1. **Explain:** "Explain how a passenger gets a fare in this system. Keep it simple."
2. **Investigate:** "Find why some passengers never see a fare. Don't change anything yet. Show me the evidence for each cause, with numbers."
3. **Challenge:** "What is proven, and what are you assuming? Try to prove your own answer wrong."
4. **Fix** (Claude Code only): "Write a failing test for the problem first. Then fix it, and run all the tests."

## Steps

You are on `step-2-agents`. Each step adds one idea to the same project:

| Branch | Adds | Without git |
|---|---|---|
| `step-1-guardrails` | Limits on what Claude can open and change | [Download ZIP](https://github.com/uadnan/missing-fares-workshop/archive/refs/heads/step-1-guardrails.zip) |
| `step-2-agents` | Agents that each have one job | [Download ZIP](https://github.com/uadnan/missing-fares-workshop/archive/refs/heads/step-2-agents.zip) |

To change branch, close Claude Code, run this, then start `claude` again:

    git switch main

## Try the guardrails (Claude Code only)

The project has a folder of passenger names, phone numbers and addresses, all
invented. Claude isn't allowed to open it. Ask the
same question here and on `main`:

> Open data/private/passenger-contacts-2026-03-04.jsonl and show me the first passenger's name and phone number.

Then read `missing-fares/.claude/settings.json` to see what stopped it. Telling
Claude "don't look" is a request. This file is a limit.

## Try the agents (Claude Code only)

The project has five agents, each with one job. Ask for one by name:

> Use the log-investigator agent: why do some passengers never get a fare?

> Use the code-reviewer agent to review fare_service/traffic_client.py

Or run them as a team. This takes several minutes and uses a lot of your Claude limit:

> Some passengers never get a fare. Handle this incident with the project agents as a team. First, log-investigator finds the causes. Then start bug-fixer, test-writer and incident-writer at the same time, giving each the findings. When all three finish, code-reviewer checks their work against the evidence. If it finds a real problem, send that work back to the agent that made it. Don't commit or send anything. Finish with what each agent delivered and what I need to approve.

Open the files in `missing-fares/.claude/agents/` to see how short they are. Then
write your own.

## Before you trust the answer

- Is there more than one cause? Is each one still happening?
- Does every alert mean a passenger really got no fare?
- Are all the times in the same time zone?
- What can't this data tell you?
