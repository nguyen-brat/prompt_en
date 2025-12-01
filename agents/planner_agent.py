"""
PlannerAgent: Sprint Planning and Task Breakdown
Creates sprint plans with task breakdowns, effort estimates, and resource allocations
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from prompts.templates import PromptTemplates
from config import config

class PlannerAgent(BaseAgent):
    """Agent responsible for sprint planning and task breakdown"""
    
    def __init__(self):
        super().__init__("PlannerAgent", config.planner_agent_config)
        self.templates = PromptTemplates()
    
    def get_system_prompt(self) -> str:
        """Return the system prompt for PlannerAgent"""
        return self.templates.PLANNER_AGENT_SYSTEM
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process user stories and create sprint plan
        
        Args:
            input_data: Dictionary with keys:
                - user_stories: User stories to plan
                - team_size: Number of team members
                - sprint_duration: Sprint length in weeks
                - velocity: Team velocity in story points
                - available_hours: Available hours per sprint
                - constraints: Any additional constraints
                
        Returns:
            Dictionary containing sprint plan
        """
        user_stories = input_data.get("user_stories", "")
        team_size = input_data.get("team_size", 5)
        sprint_duration = input_data.get("sprint_duration", 2)
        velocity = input_data.get("velocity", 20)
        available_hours = input_data.get("available_hours", 80)
        constraints = input_data.get("constraints", "None")
        
        # Format the user prompt
        user_prompt = self.templates.format_prompt(
            self.templates.PLANNER_AGENT_PROMPT,
            user_stories=user_stories,
            team_size=team_size,
            sprint_duration=sprint_duration,
            velocity=velocity,
            available_hours=available_hours,
            constraints=constraints
        )
        
        # Generate sprint plan
        response = self.generate_response(user_prompt)
        
        return {
            "agent": self.name,
            "sprint_plan": response,
            "input": input_data
        }
    
    def estimate_effort(self, tasks: str) -> str:
        """
        Estimate effort for given tasks
        
        Args:
            tasks: Tasks to estimate
            
        Returns:
            Effort estimates
        """
        prompt = f"""Estimate the effort required for the following tasks:

Tasks:
{tasks}

Provide estimates in:
1. Story points (Fibonacci scale)
2. Hours (optimistic, likely, pessimistic)
3. Confidence level (High/Medium/Low)

Consider complexity, dependencies, and risks."""
        
        return self.generate_response(prompt)
    
    def identify_dependencies(self, user_stories: str) -> str:
        """
        Identify dependencies between user stories
        
        Args:
            user_stories: User stories to analyze
            
        Returns:
            Dependency analysis
        """
        prompt = f"""Analyze dependencies between these user stories:

{user_stories}

Identify:
1. Technical dependencies
2. Business dependencies
3. Suggested implementation order
4. Critical path
5. Potential bottlenecks"""
        
        return self.generate_response(prompt)
    
    def create_risk_assessment(self, sprint_plan: str) -> str:
        """
        Create risk assessment for sprint plan
        
        Args:
            sprint_plan: Sprint plan to assess
            
        Returns:
            Risk assessment
        """
        prompt = f"""Create a risk assessment for this sprint plan:

{sprint_plan}

For each risk identify:
1. Risk description
2. Likelihood (High/Medium/Low)
3. Impact (High/Medium/Low)
4. Mitigation strategy
5. Contingency plan"""
        
        return self.generate_response(prompt)
