# Airdrop Task Checklist Generator

A dependency-free Python CLI that generates practical crypto airdrop participation checklists.

It is built for researchers who want to quickly turn a project type into a structured plan with:

- low-cost task suggestions
- evidence to save
- risk controls
- weekly follow-up cadence
- Markdown or JSON output

## Install

```bash
git clone https://github.com/jiamicuisi-a11y/airdrop-task-checklist-generator.git
cd airdrop-task-checklist-generator
python -m pip install -e .
```

## Quick start

```bash
airdrop-checklist generate --project "ExampleChain" --type testnet --ecosystem mantle
```

Output example:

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
...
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

## Development

```bash
python -m pip install -e '.[dev]'
pytest
ruff check .
```

## Disclaimer

This is a research and task-planning utility. It is not financial advice and does not automate wallet actions.
