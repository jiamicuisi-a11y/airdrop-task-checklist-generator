from airdrop_task_checklist.generator import generate_checklist, render_markdown


def test_ai_agent_checklist_contains_agent_task():
    checklist = generate_checklist("AgentX", "ai-agent", "mantle", "low")

    assert checklist.project_type == "ai-agent"
    assert any("Run the agent" in task for task in checklist.tasks)
    assert any("mantle" in task for task in checklist.tasks)


def test_unknown_type_falls_back_to_general():
    checklist = generate_checklist("Unknown", "weird")

    assert checklist.project_type == "general"


def test_markdown_contains_sections():
    text = render_markdown(generate_checklist("Demo", "testnet"))

    assert "# Demo Airdrop Checklist" in text
    assert "## Risk controls" in text
    assert "## Evidence to save" in text
