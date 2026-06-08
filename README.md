# Airdrop Task Checklist Generator

> A dependency-free CLI for turning crypto airdrop / launch / campaign ideas into practical task plans.

Airdrop participation usually fails in two ways: doing random tasks with no evidence, or over-spending gas/time on campaigns with unclear upside. This tool creates a structured checklist so each project can be approached with a cost mode, evidence plan, risk controls, and follow-up cadence.

## What it generates

| Section | Purpose |
|---|---|
| Project profile | Capture project type, ecosystem, and cost mode |
| Task checklist | Turn campaign type into concrete low-cost actions |
| Evidence to save | Make later verification and review easier |
| Risk controls | Avoid phishing, wallet exposure, and over-spending |
| Follow-up cadence | Keep promising campaigns alive without daily chaos |

## Quick start

```bash
git clone https://github.com/jiamicuisi-a11y/airdrop-task-checklist-generator.git
cd airdrop-task-checklist-generator
python -m pip install -e .
```

Generate a checklist:

```bash
airdrop-checklist generate \
  --project "ExampleChain" \
  --type testnet \
  --ecosystem mantle \
  --cost low
```

Example output:

```markdown
# ExampleChain Airdrop Checklist

## Profile
- Type: testnet
- Ecosystem: mantle
- Cost mode: low

## Tasks
- [ ] Verify official website, docs, and X account
- [ ] Create or connect a dedicated test wallet
- [ ] Complete faucet, bridge, swap, and feedback tasks
- [ ] Save proof: screenshots, wallet address, tx links, task URLs
```

## Commands

Generate Markdown:

```bash
airdrop-checklist generate --project "AgentX" --type ai-agent --cost low
```

Generate JSON:

```bash
airdrop-checklist generate --project "AgentX" --type ai-agent --json
```

List supported project types:

```bash
airdrop-checklist types
```

## Supported types

- `testnet`
- `defi`
- `ai-agent`
- `wallet`
- `nft`
- `social`
- `general`

## Suggested workflow

1. Start with low-cost campaigns only.
2. Verify official links before connecting a wallet.
3. Use a dedicated wallet when possible.
4. Save evidence immediately after each task.
5. Review weekly instead of constantly checking hype.
6. Stop when cost, uncertainty, or wallet risk exceeds the expected upside.

## Development

```bash
python -m pip install -e '.[dev]'
pytest
ruff check .
```

## Disclaimer

This is a research and task-planning utility. It does not automate wallet actions, bypass campaign rules, or provide financial advice.
