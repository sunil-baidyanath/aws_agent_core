"""Core abstractions for AEP agents."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentConfig:
    """Configuration shared by agents."""

    name: str
    description: str = ""
