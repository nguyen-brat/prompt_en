"""
ReviewerAgent: Code Quality Evaluation
Evaluates code quality, identifies logic errors, and ensures coding conventions
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from prompts.templates import PromptTemplates
from config import config

class ReviewerAgent(BaseAgent):
    """Agent responsible for code review and quality assurance"""
    
    def __init__(self):
        super().__init__("ReviewerAgent", config.reviewer_agent_config)
        self.templates = PromptTemplates()
    
    def get_system_prompt(self) -> str:
        """Return the system prompt for ReviewerAgent"""
        return self.templates.REVIEWER_AGENT_SYSTEM
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process code and provide comprehensive review
        
        Args:
            input_data: Dictionary with keys:
                - code: Code to review
                - language: Programming language
                - context: Additional context
                - requirements: Requirements/acceptance criteria
                
        Returns:
            Dictionary containing review results
        """
        code = input_data.get("code", "")
        language = input_data.get("language", "Python")
        context = input_data.get("context", "")
        requirements = input_data.get("requirements", "")
        
        # Format the user prompt
        user_prompt = self.templates.format_prompt(
            self.templates.REVIEWER_AGENT_PROMPT,
            code=code,
            language=language,
            context=context,
            requirements=requirements
        )
        
        # Generate review
        response = self.generate_response(user_prompt)
        
        return {
            "agent": self.name,
            "code_review": response,
            "input": input_data
        }
    
    def check_security(self, code: str, language: str = "Python") -> str:
        """
        Perform security analysis on code
        
        Args:
            code: Code to analyze
            language: Programming language
            
        Returns:
            Security analysis report
        """
        prompt = f"""Perform a security analysis on the following {language} code:

```{language.lower()}
{code}
```

Check for:
1. SQL Injection vulnerabilities
2. Cross-Site Scripting (XSS)
3. Input validation issues
4. Authentication/Authorization flaws
5. Sensitive data exposure
6. Insecure dependencies
7. OWASP Top 10 vulnerabilities

Provide:
- Severity rating for each issue
- Specific line numbers
- Remediation recommendations"""
        
        return self.generate_response(prompt)
    
    def check_performance(self, code: str, language: str = "Python") -> str:
        """
        Analyze code for performance issues
        
        Args:
            code: Code to analyze
            language: Programming language
            
        Returns:
            Performance analysis
        """
        prompt = f"""Analyze the following {language} code for performance issues:

```{language.lower()}
{code}
```

Evaluate:
1. Time complexity
2. Space complexity
3. Algorithmic efficiency
4. Resource usage
5. Potential bottlenecks
6. Scalability concerns

Provide specific recommendations for improvement."""
        
        return self.generate_response(prompt)
    
    def check_best_practices(self, code: str, language: str = "Python") -> str:
        """
        Check adherence to best practices
        
        Args:
            code: Code to check
            language: Programming language
            
        Returns:
            Best practices analysis
        """
        prompt = f"""Review the following {language} code for adherence to best practices:

```{language.lower()}
{code}
```

Check:
1. SOLID principles
2. Design patterns usage
3. Code organization
4. Naming conventions
5. Error handling
6. Documentation
7. Code duplication (DRY principle)
8. Separation of concerns

Rate each aspect and provide specific examples."""
        
        return self.generate_response(prompt)
    
    def suggest_refactoring(self, code: str, language: str = "Python") -> str:
        """
        Suggest refactoring opportunities
        
        Args:
            code: Code to analyze
            language: Programming language
            
        Returns:
            Refactoring suggestions
        """
        prompt = f"""Analyze the following {language} code and suggest refactoring opportunities:

```{language.lower()}
{code}
```

Identify:
1. Code smells
2. Refactoring opportunities
3. Design pattern applications
4. Complexity reduction opportunities
5. Testability improvements

For each suggestion, provide:
- Current issue
- Proposed solution
- Expected benefits
- Priority (High/Medium/Low)"""
        
        return self.generate_response(prompt)
    
    def validate_tests(self, code: str, tests: str, language: str = "Python") -> str:
        """
        Validate test quality and coverage
        
        Args:
            code: Original code
            tests: Test code
            language: Programming language
            
        Returns:
            Test validation report
        """
        prompt = f"""Validate the quality and coverage of these {language} tests:

Original Code:
```{language.lower()}
{code}
```

Tests:
```{language.lower()}
{tests}
```

Evaluate:
1. Test coverage (what's tested vs. what's not)
2. Test quality (meaningful assertions, edge cases)
3. Test organization and readability
4. Missing test scenarios
5. Test maintainability

Provide recommendations for improvement."""
        
        return self.generate_response(prompt)
