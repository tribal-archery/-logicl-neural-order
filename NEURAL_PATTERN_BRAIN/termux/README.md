# Termux Connector — Neural Pattern Brain

This connector lets an Android device running Termux clone the repository, run the local deterministic organizer, and optionally sync reviewed reports with GitHub. It uses no OpenAI API, no model credits, and no cloud AI service.

## What it does

- Installs Python and Git in Termux.
- Runs the existing deterministic organizer against the pattern corpus.
- Writes a local JSON report under `reports/`.
- Optionally commits and pushes reports only after an explicit user command.
- Keeps source records unchanged.

## Requirements

- Android with Termux installed from a trusted source (prefer F-Droid or the official Termux GitHub releases).
- GitHub access to this repository.
- Network access for clone/pull/push.

## First-time setup

From Termux:

```bash
pkg update -y
pkg install -y git python
git clone https://github.com/tribal-archery/-logicl-neural-order.git
cd -logicl-neural-order
git checkout feat/neural-pattern-second-brain
bash NEURAL_PATTERN_BRAIN/termux/install.sh
```

If the repository is private, authenticate with SSH or GitHub CLI. Do not paste a personal access token into scripts, chat, or committed files. The simplest secure option is SSH authentication configured in Termux.

## Run organizer

```bash
bash NEURAL_PATTERN_BRAIN/termux/run.sh
```

The script looks for `NEURAL_PATTERN_BRAIN/examples/patterns.json` by default and writes a timestamped report under `NEURAL_PATTERN_BRAIN/reports/`.

To use another JSON corpus:

```bash
bash NEURAL_PATTERN_BRAIN/termux/run.sh /path/to/patterns.json
```

## Sync

Pull latest changes:

```bash
bash NEURAL_PATTERN_BRAIN/termux/sync.sh pull
```

Push a generated report only after reviewing it:

```bash
bash NEURAL_PATTERN_BRAIN/termux/sync.sh push
```

Push creates a local commit containing only the newest generated report and pushes the current branch. Review `git status` before using it.

## Limits

This is a local, deterministic organizer—not a trained neural network and not an autonomous semantic reasoner. It clusters by declared families/tags, identifies missing source anchors, and proposes candidate similarities for human review. It does not call an LLM or generate new source meaning.

## Privacy and security

- No API key is needed.
- No Termux:API permissions are needed.
- No background daemon is installed.
- No source corpus is uploaded except when the user explicitly pushes Git commits.
- Do not put secrets in the repository.
