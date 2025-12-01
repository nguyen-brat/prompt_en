"""
CoderAgent: Code Generation and Implementation
Generates production-quality code, unit tests, and technical documentation
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from prompts.templates import PromptTemplates
from config import config

class CoderAgent(BaseAgent):
    """Agent responsible for generating production-quality code"""
    
    def __init__(self):
        super().__init__("CoderAgent", config.coder_agent_config)
        self.templates = PromptTemplates()
    
    def get_system_prompt(self) -> str:
        """Return the system prompt for CoderAgent"""
        return self.templates.CODER_AGENT_SYSTEM
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process task description and generate code
        
        Args:
            input_data: Dictionary with keys:
                - task_description: Description of what to implement
                - language: Programming language
                - framework: Framework to use (optional)
                - patterns: Design patterns to apply (optional)
                - acceptance_criteria: Acceptance criteria
                - context: Additional context
                
        Returns:
            Dictionary containing generated code
        """
        task_description = input_data.get("task_description", "")
        language = input_data.get("language", "Python")
        framework = input_data.get("framework", "None")
        patterns = input_data.get("patterns", "None")
        acceptance_criteria = input_data.get("acceptance_criteria", "")
        context = input_data.get("context", "")
        
        # Format the user prompt
        user_prompt = self.templates.format_prompt(
            self.templates.CODER_AGENT_PROMPT,
            task_description=task_description,
            language=language,
            framework=framework,
            patterns=patterns,
            acceptance_criteria=acceptance_criteria,
            context=context
        )
        
        # Generate code
        response = self.generate_response(user_prompt)
        
        return {
            "agent": self.name,
            "generated_code": response,
            "input": input_data
        }
    
    def generate_unit_tests(self, code: str, language: str = "Python") -> str:
        """
        Generate unit tests for given code
        
        Args:
            code: Code to test
            language: Programming language
            
        Returns:
            Generated unit tests
        """
        prompt = f"""Generate comprehensive unit tests for the following {language} code:

```{language.lower()}
{code}
```

Include:
1. Positive test cases
2. Negative test cases
3. Edge cases
4. Boundary conditions
5. Mock objects where needed
6. Test coverage for all methods

Use appropriate testing framework for {language}."""
        
        return self.generate_response(prompt)
    
    def refactor_code(self, code: str, language: str = "Python") -> str:
        """
        Refactor code for better quality
        
        Args:
            code: Code to refactor
            language: Programming language
            
        Returns:
            Refactored code
        """
        prompt = f"""Refactor the following {language} code to improve:
1. Readability
2. Maintainability
3. Performance
4. Following SOLID principles
5. Applying appropriate design patterns

Original Code:
```{language.lower()}
{code}
```

Provide:
1. Refactored code
2. Explanation of changes
3. Benefits of refactoring"""
        
        return self.generate_response(prompt)
    
    def generate_api_endpoint(
        self, 
        endpoint_spec: str, 
        framework: str = "FastAPI"
    ) -> str:
        """
        Generate API endpoint code
        
        Args:
            endpoint_spec: Specification for the endpoint
            framework: Web framework to use
            
        Returns:
            Generated API endpoint code
        """
        prompt = f"""Generate a complete REST API endpoint using {framework}:

Specification:
{endpoint_spec}

Include:
1. Endpoint definition with proper HTTP method
2. Request/response models (Pydantic if applicable)
3. Input validation
4. Error handling
5. Documentation/docstrings
6. Example usage"""
        
        return self.generate_response(prompt)
    
    def optimize_code(self, code: str, language: str = "Python") -> str:
        """
        Optimize code for performance
        
        Args:
            code: Code to optimize
            language: Programming language
            
        Returns:
            Optimized code with explanation
        """
        prompt = f"""Analyze and optimize the following {language} code for performance:

```{language.lower()}
{code}
```

Provide:
1. Performance analysis
2. Bottlenecks identified
3. Optimized version
4. Expected performance improvements
5. Trade-offs (if any)"""
        
        return self.generate_response(prompt)
