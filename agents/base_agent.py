"""
Base Agent class for AI-Powered Project Development Assistant
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from config import AgentConfig, config

class BaseAgent(ABC):
    """Base class for all agents in the system"""

    def __init__(self, name: str, agent_config: AgentConfig):
        self.name = name
        self.config = agent_config
        self.llm = AzureChatOpenAI(
            azure_endpoint=config.azure_endpoint,
            api_key=config.azure_api_key,
            api_version=config.api_version,
            azure_deployment=self.config.model,
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens
        )
        self.conversation_history = []

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass

    def generate_response(
        self,
        user_prompt: str,
        context: Optional[str] = None,
        use_history: bool = False
    ) -> str:
        """
        Generate a response using Azure OpenAI

        Args:
            user_prompt: The user's prompt/query
            context: Optional additional context (e.g., from RAG)
            use_history: Whether to include conversation history

        Returns:
            Generated response from the agent
        """
        messages = []

        # Add system prompt
        system_prompt = self.get_system_prompt()
        if context:
            system_prompt += f"\n\n{context}"
        messages.append(SystemMessage(content=system_prompt))

        # Add conversation history if requested
        if use_history:
            for msg in self.conversation_history:
                if msg["role"] == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(AIMessage(content=msg["content"]))

        # Add current user prompt
        messages.append(HumanMessage(content=user_prompt))

        # Generate response
        response = self.llm.invoke(messages)
        assistant_message = response.content

        # Update conversation history
        self.conversation_history.append({"role": "user", "content": user_prompt})
        self.conversation_history.append({"role": "assistant", "content": assistant_message})

        return assistant_message

    def reset_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    @abstractmethod
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process input data and return results

        Args:
            input_data: Dictionary containing input parameters

        Returns:
            Dictionary containing processing results
        """
        pass
