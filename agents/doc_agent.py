"""
DocAgent: Documentation Generation
Produces comprehensive documentation including SRS, README, and release notes
"""
from typing import Dict, Any
from agents.base_agent import BaseAgent
from prompts.templates import PromptTemplates
from config import config

class DocAgent(BaseAgent):
    """Agent responsible for generating technical documentation"""
    
    def __init__(self):
        super().__init__("DocAgent", config.doc_agent_config)
        self.templates = PromptTemplates()
    
    def get_system_prompt(self) -> str:
        """Return the system prompt for DocAgent"""
        return self.templates.DOC_AGENT_SYSTEM
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process information and generate documentation
        
        Args:
            input_data: Dictionary with keys:
                - doc_type: Type of documentation (SRS, README, etc.)
                - project_info: Project information
                - content: Content to document
                - audience: Target audience
                - requirements: Specific requirements
                
        Returns:
            Dictionary containing generated documentation
        """
        doc_type = input_data.get("doc_type", "README")
        project_info = input_data.get("project_info", "")
        content = input_data.get("content", "")
        audience = input_data.get("audience", "Technical")
        requirements = input_data.get("requirements", "")
        
        # Format the user prompt
        user_prompt = self.templates.format_prompt(
            self.templates.DOC_AGENT_PROMPT,
            doc_type=doc_type,
            project_info=project_info,
            content=content,
            audience=audience,
            requirements=requirements
        )
        
        # Generate documentation
        response = self.generate_response(user_prompt)
        
        return {
            "agent": self.name,
            "documentation": response,
            "doc_type": doc_type,
            "input": input_data
        }
    
    def generate_readme(self, project_info: Dict[str, Any]) -> str:
        """
        Generate comprehensive README file
        
        Args:
            project_info: Dictionary with project details
            
        Returns:
            Generated README content
        """
        prompt = f"""Generate a comprehensive README.md file for the following project:

Project Name: {project_info.get('name', 'N/A')}
Description: {project_info.get('description', 'N/A')}
Technology Stack: {project_info.get('tech_stack', 'N/A')}
Features: {project_info.get('features', 'N/A')}

Include:
1. Project title and description
2. Features and functionality
3. Prerequisites and requirements
4. Installation instructions
5. Usage examples with code
6. Configuration details
7. API documentation (if applicable)
8. Contributing guidelines
9. License information
10. Contact/support information

Use proper markdown formatting with badges, code blocks, and structure."""
        
        return self.generate_response(prompt)
    
    def generate_api_docs(self, api_spec: str) -> str:
        """
        Generate API documentation
        
        Args:
            api_spec: API specification or code
            
        Returns:
            API documentation
        """
        prompt = f"""Generate comprehensive API documentation for:

{api_spec}

Include:
1. Overview and base URL
2. Authentication methods
3. Endpoints with:
   - HTTP method
   - URL path
   - Parameters (query, path, body)
   - Request examples
   - Response examples
   - Status codes
   - Error responses
4. Data models/schemas
5. Rate limiting information
6. Usage examples in multiple languages

Format in markdown with clear sections."""
        
        return self.generate_response(prompt)
    
    def generate_srs(self, requirements_info: Dict[str, Any]) -> str:
        """
        Generate Software Requirements Specification
        
        Args:
            requirements_info: Dictionary with requirements details
            
        Returns:
            SRS document
        """
        prompt = f"""Generate a comprehensive Software Requirements Specification (SRS) document:

Project: {requirements_info.get('project_name', 'N/A')}
Stakeholders: {requirements_info.get('stakeholders', 'N/A')}
Requirements: {requirements_info.get('requirements', 'N/A')}
Constraints: {requirements_info.get('constraints', 'N/A')}

Include:
1. Introduction
   - Purpose
   - Scope
   - Definitions and acronyms
   - References
2. Overall Description
   - Product perspective
   - Product functions
   - User characteristics
   - Constraints
3. Specific Requirements
   - Functional requirements
   - Non-functional requirements
   - External interface requirements
4. System Features
5. Data Requirements
6. Quality Attributes
7. Appendices

Follow IEEE 830 standard format."""
        
        return self.generate_response(prompt)
    
    def generate_release_notes(self, release_info: Dict[str, Any]) -> str:
        """
        Generate release notes
        
        Args:
            release_info: Dictionary with release information
            
        Returns:
            Release notes
        """
        prompt = f"""Generate release notes for:

Version: {release_info.get('version', 'N/A')}
Release Date: {release_info.get('date', 'N/A')}
Changes: {release_info.get('changes', 'N/A')}
Bug Fixes: {release_info.get('bug_fixes', 'N/A')}
Known Issues: {release_info.get('known_issues', 'N/A')}

Include:
1. Version number and release date
2. Overview of release
3. New features (with descriptions)
4. Improvements and enhancements
5. Bug fixes
6. Breaking changes (if any)
7. Deprecated features
8. Known issues
9. Upgrade instructions
10. Contributors/acknowledgments

Use clear, user-friendly language."""
        
        return self.generate_response(prompt)
    
    def generate_user_guide(self, product_info: str) -> str:
        """
        Generate user guide
        
        Args:
            product_info: Information about the product
            
        Returns:
            User guide
        """
        prompt = f"""Generate a comprehensive user guide for:

{product_info}

Include:
1. Introduction and overview
2. Getting started
3. Step-by-step tutorials
4. Feature explanations with screenshots/diagrams
5. Common tasks and workflows
6. Tips and best practices
7. Troubleshooting guide
8. FAQs
9. Glossary
10. Contact support

Target non-technical users with clear, simple language."""
        
        return self.generate_response(prompt)
    
    def generate_technical_design(self, design_info: str) -> str:
        """
        Generate technical design document
        
        Args:
            design_info: Design information
            
        Returns:
            Technical design document
        """
        prompt = f"""Generate a technical design document for:

{design_info}

Include:
1. System Overview
2. Architecture Design
   - High-level architecture diagram (describe in mermaid)
   - Component breakdown
   - Data flow
3. Technology Stack
4. Database Design
   - Schema diagram
   - Entity relationships
5. API Design
6. Security Architecture
7. Scalability Considerations
8. Deployment Architecture
9. Monitoring and Logging
10. Technical Decisions and Rationale

Use technical but clear language with diagrams."""
        
        return self.generate_response(prompt)
