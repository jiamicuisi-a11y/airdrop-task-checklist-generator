from airdrop_task_checklist.cli import main


def test_cli_types(capsys):
    code = main(["types"])
    out = capsys.readouterr().out

    assert code == 0
    assert "testnet" in out
    assert "ai-agent" in out


def test_cli_generate(capsys):
    code = main(["generate", "--project", "Demo", "--type", "testnet", "--ecosystem", "mantle"])
    out = capsys.readouterr().out

    assert code == 0
    assert "# Demo Airdrop Checklist" in out
    assert "mantle" in out
