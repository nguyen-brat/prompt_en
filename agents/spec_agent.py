"""
SpecAgent: Requirements Analysis and User Story Generation
Analyzes requirements and generates detailed user stories with acceptance criteria
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from prompts.templates import PromptTemplates
from config import config

class SpecAgent(BaseAgent):
    """Agent responsible for analyzing requirements and generating user stories"""
    
    def __init__(self):
        super().__init__("SpecAgent", config.spec_agent_config)
        self.templates = PromptTemplates()
    
    def get_system_prompt(self) -> str:
        """Return the system prompt for SpecAgent"""
        return self.templates.SPEC_AGENT_SYSTEM
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process project requirements and generate user stories
        
        Args:
            input_data: Dictionary with keys:
                - project_description: Overall project description
                - requirements: List of requirements or requirement text
                - context: Optional additional context
                
        Returns:
            Dictionary containing generated user stories
        """
        project_description = input_data.get("project_description", "")
        requirements = input_data.get("requirements", "")
        context = input_data.get("context", "")
        
        # Format the user prompt
        user_prompt = self.templates.format_prompt(
            self.templates.SPEC_AGENT_PROMPT,
            project_description=project_description,
            requirements=requirements,
            context=context
        )
        
        # Generate user stories
        response = self.generate_response(user_prompt)
        
        return {
            "agent": self.name,
            "user_stories": response,
            "input": input_data
        }
    
    def generate_user_story(
        self, 
        requirement: str, 
        project_context: str = ""
    ) -> str:
        """
        Generate a single user story from a requirement
        
        Args:
            requirement: The requirement to convert
            project_context: Optional project context
            
        Returns:
            Generated user story
        """
        prompt = f"""Generate a detailed user story for the following requirement:

Requirement: {requirement}

Project Context: {project_context}

Include:
1. User story in standard format
2. Acceptance criteria (Given-When-Then)
3. Priority and story points
4. Edge cases
"""
        return self.generate_response(prompt)
    
    def analyze_requirements(self, requirements_text: str) -> str:
        """
        Analyze requirements for completeness and clarity
        
        Args:
            requirements_text: Requirements to analyze
            
        Returns:
            Analysis results
        """
        prompt = f"""Analyze the following requirements for:
1. Completeness
2. Clarity and ambiguity
3. Testability
4. Potential gaps
5. Conflicting requirements

Requirements:
{requirements_text}

Provide a detailed analysis with recommendations."""
        
        return self.generate_response(prompt)
