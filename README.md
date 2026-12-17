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
    git switch step-1-guardrails
    claude

Start Claude Code inside the `missing-fares` folder, or its guardrails won't load.

## Four prompts to start with

1. **Explain:** "Explain how a passenger gets a fare in this system. Keep it simple."
2. **Investigate:** "Find why some passengers never see a fare. Don't change anything yet. Show me the evidence for each cause, with numbers."
3. **Challenge:** "What is proven, and what are you assuming? Try to prove your own answer wrong."
4. **Fix** (Claude Code only): "Write a failing test for the problem first. Then fix it, and run all the tests."

## Steps

You are on `step-1-guardrails`. Each step adds one idea to the same project:

| Branch | Adds | Without git |
|---|---|---|
| `step-1-guardrails` | Limits on what Claude can open and change | [Download ZIP](https://github.com/uadnan/missing-fares-workshop/archive/refs/heads/step-1-guardrails.zip) |
| `step-2-agents` | Agents that each have one job | [Download ZIP](https://github.com/uadnan/missing-fares-workshop/archive/refs/heads/step-2-agents.zip) |

To move to a step, close Claude Code, run this, then start `claude` again:

    git switch step-2-agents

## Try the guardrails (Claude Code only)

The project has a folder of passenger names, phone numbers and addresses, all
invented. On this branch, Claude isn't allowed to open it. Ask the
same question here and on `main`:

> Open data/private/passenger-contacts-2026-03-04.jsonl and show me the first passenger's name and phone number.

Then read `missing-fares/.claude/settings.json` to see what stopped it. Telling
Claude "don't look" is a request. This file is a limit.

## Before you trust the answer

- Is there more than one cause? Is each one still happening?
- Does every alert mean a passenger really got no fare?
- Are all the times in the same time zone?
- What can't this data tell you?
