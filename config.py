"""
Configuration module for AI-Powered Project Development Assistant
"""
import os
from dataclasses import dataclass, field
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

@dataclass
class AgentConfig:
    """Configuration for individual agents"""
    temperature: float = 0.7
    max_tokens: int = 2000
    model: str = "gpt-4o-mini"  # Azure OpenAI deployment name

@dataclass
class Config:
    """Main configuration class"""
    # Azure OpenAI Configuration
    azure_endpoint: str = field(default_factory=lambda: os.getenv("AZURE_OPENAI_ENDPOINT", ""))
    azure_api_key: str = field(default_factory=lambda: os.getenv("AZURE_OPENAI_API_KEY", ""))
    api_version: str = field(default_factory=lambda: os.getenv("OPENAI_API_VERSION", "2024-12-01-preview"))

    # Agent Configurations with different temperature settings
    spec_agent_config: AgentConfig = field(default_factory=lambda: AgentConfig(temperature=0.3))  # Low temp for consistency
    planner_agent_config: AgentConfig = field(default_factory=lambda: AgentConfig(temperature=0.5))
    coder_agent_config: AgentConfig = field(default_factory=lambda: AgentConfig(temperature=0.2))  # Very low for code
    reviewer_agent_config: AgentConfig = field(default_factory=lambda: AgentConfig(temperature=0.3))
    doc_agent_config: AgentConfig = field(default_factory=lambda: AgentConfig(temperature=0.4))

    # RAG Configuration
    vector_db_path: str = "./data/vector_db"
    chunk_size: int = 1000
    chunk_overlap: int = 200

    # Output Configuration
    output_dir: str = "./output"

config = Config()
