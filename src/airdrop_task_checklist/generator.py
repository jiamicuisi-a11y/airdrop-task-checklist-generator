from __future__ import annotations

from dataclasses import dataclass, asdict


SUPPORTED_TYPES = ["testnet", "defi", "ai-agent", "wallet", "nft", "social", "general"]

BASE_TASKS = [
    "Verify official website, docs, X account, and announcement channels",
    "Use a dedicated wallet and record the wallet address in your journal",
    "Save screenshots or transaction hashes for completed tasks",
    "Avoid high-cost actions unless incentives are officially confirmed",
]

TYPE_TASKS = {
    "testnet": [
        "Claim faucet tokens from official sources",
        "Try bridge, swap, staking, and feedback flows if available",
        "Submit bug reports or product feedback when useful",
    ],
    "defi": [
        "Test deposit, withdrawal, swap, and liquidity flows with small size",
        "Check fee, slippage, and lockup conditions before using real funds",
        "Track TVL, audits, and partner ecosystem announcements",
    ],
    "ai-agent": [
        "Run the agent or demo workflow and save output evidence",
        "Check GitHub, docs, model/API requirements, and product roadmap",
        "Join community channels and track builder updates weekly",
    ],
    "wallet": [
        "Create or connect a dedicated wallet profile",
        "Test send, receive, import/export, and recovery flows safely",
        "Avoid storing seed phrases in screenshots or notes",
    ],
    "nft": [
        "Verify mint source, supply, cost, and collection contract",
        "Avoid secondary-market speculation unless thesis is explicit",
        "Save mint proof and community participation evidence",
    ],
    "social": [
        "Complete profile, invite, content, and community engagement tasks",
        "Avoid spam; prioritize useful posts or feedback",
        "Track account requirements and campaign deadlines",
    ],
    "general": [
        "Read docs and identify the lowest-cost useful product action",
        "Record official announcements and milestone dates",
    ],
}

RISK_CONTROLS = [
    "Never share seed phrases, private keys, or exchange passwords",
    "Cap experimental spend before starting",
    "Prefer official links over influencer referral links",
    "Re-check eligibility rules before spending capital",
]


@dataclass(slots=True)
class Checklist:
    project: str
    project_type: str
    ecosystem: str
    cost: str
    tasks: list[str]
    evidence: list[str]
    risks: list[str]
    cadence: list[str]


def generate_checklist(project: str, project_type: str = "general", ecosystem: str = "", cost: str = "low") -> Checklist:
    kind = project_type.lower().strip()
    if kind not in SUPPORTED_TYPES:
        kind = "general"
    tasks = BASE_TASKS + TYPE_TASKS[kind]
    if ecosystem:
        tasks.append(f"Track {ecosystem} ecosystem quests, grants, or campaign pages")
    if cost == "low":
        tasks.append("Prefer free/testnet tasks before any paid interaction")
    elif cost == "medium":
        tasks.append("Use small capital only after official incentive signals are clear")
    else:
        tasks.append("Write a capital-at-risk memo before any high-cost interaction")

    evidence = [
        "Wallet address used",
        "Transaction hashes or screenshots",
        "Campaign links and dates",
        "Notes on product feedback submitted",
    ]
    cadence = ["Initial setup", "Weekly announcement check", "Monthly eligibility review"]
    return Checklist(project, kind, ecosystem or "unspecified", cost, tasks, evidence, RISK_CONTROLS, cadence)


def render_markdown(checklist: Checklist) -> str:
    lines = [
        f"# {checklist.project} Airdrop Checklist",
        "",
        "## Profile",
        f"- Type: {checklist.project_type}",
        f"- Ecosystem: {checklist.ecosystem}",
        f"- Cost mode: {checklist.cost}",
        "",
        "## Tasks",
    ]
    lines.extend(f"- [ ] {task}" for task in checklist.tasks)
    lines.extend(["", "## Evidence to save"])
    lines.extend(f"- {item}" for item in checklist.evidence)
    lines.extend(["", "## Risk controls"])
    lines.extend(f"- {item}" for item in checklist.risks)
    lines.extend(["", "## Follow-up cadence"])
    lines.extend(f"- {item}" for item in checklist.cadence)
    return "\n".join(lines) + "\n"


def to_dict(checklist: Checklist) -> dict:
    return asdict(checklist)
