from pathlib import Path

from shenova.agent import ShenovaAgent


def test_agent_initializes_and_uses_registered_tools() -> None:
    agent = ShenovaAgent()

    assert isinstance(agent, ShenovaAgent)
    assert "web_search" in agent.tools
    assert "read_pdf" in agent.tools
    assert "read_text_file" in agent.tools
    assert "run_python" in agent.tools


def test_agent_solves_and_validates_output(tmp_path: Path) -> None:
    agent = ShenovaAgent()
    test_file = tmp_path / "notes.txt"
    test_file.write_text("Shenova agent test", encoding="utf-8")

    answer = agent.solve("Summarize the file content.", attached_files=[str(test_file)])

    assert isinstance(answer, str)
    assert answer
    assert str(test_file) in agent.memory._store
