from aws_agent_core.core import AgentConfig


def test_agent_config():
    config = AgentConfig(name="example", description="Test agent")

    assert config.name == "example"
    assert config.description == "Test agent"
