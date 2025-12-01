"""
AI-Powered Project Development Assistant - Main Orchestrator
Coordinates all 5 specialized agents to support the complete SDLC
"""
import os
import json
from typing import Dict, Any, Optional
from datetime import datetime

from agents import SpecAgent, PlannerAgent, CoderAgent, ReviewerAgent, DocAgent
from utils.rag_system import SimpleRAG, initialize_sample_knowledge_base
from config import config


class ProjectDevelopmentAssistant:
    """
    Main orchestrator for AI-Powered Project Development Assistant
    Coordinates 5 specialized agents through the development lifecycle
    """
    
    def __init__(self, use_rag: bool = True):
        """
        Initialize the assistant with all agents
        
        Args:
            use_rag: Whether to use RAG for context engineering
        """
        print("Initializing AI-Powered Project Development Assistant...")
        
        # Initialize all agents
        self.spec_agent = SpecAgent()
        self.planner_agent = PlannerAgent()
        self.coder_agent = CoderAgent()
        self.reviewer_agent = ReviewerAgent()
        self.doc_agent = DocAgent()
        
        # Initialize RAG system if enabled
        self.use_rag = use_rag
        if use_rag:
            if not os.path.exists("./data/knowledge_base.json"):
                print("Initializing knowledge base...")
                self.rag = initialize_sample_knowledge_base()
            else:
                self.rag = SimpleRAG()
        else:
            self.rag = None
        
        # Create output directory
        os.makedirs(config.output_dir, exist_ok=True)
        
        print("✓ All agents initialized successfully!")
    
    def _get_rag_context(self, query: str) -> Optional[str]:
        """Get relevant context from RAG system"""
        if self.use_rag and self.rag:
            return self.rag.retrieve_and_format(query, top_k=2)
        return None
    
    def _save_result(self, result: Dict[str, Any], filename: str):
        """Save result to output directory"""
        filepath = os.path.join(config.output_dir, filename)
        with open(filepath, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"✓ Saved result to {filepath}")
    
    def analyze_requirements(
        self, 
        project_description: str, 
        requirements: str,
        save_output: bool = True
    ) -> Dict[str, Any]:
        """
        Phase 1: Analyze requirements and generate user stories
        
        Args:
            project_description: Overall project description
            requirements: Requirements text or list
            save_output: Whether to save output to file
            
        Returns:
            Dictionary containing user stories
        """
        print("\n" + "="*60)
        print("PHASE 1: Requirements Analysis & User Story Generation")
        print("="*60)
        
        # Get relevant context from RAG
        context = self._get_rag_context(f"{project_description} {requirements}")
        
        # Process with SpecAgent
        input_data = {
            "project_description": project_description,
            "requirements": requirements,
            "context": context or ""
        }
        
        result = self.spec_agent.process(input_data)
        
        if save_output:
            self._save_result(result, f"user_stories_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        print("\n✓ User stories generated successfully!")
        return result
    
    def create_sprint_plan(
        self,
        user_stories: str,
        team_size: int = 5,
        sprint_duration: int = 2,
        velocity: int = 20,
        save_output: bool = True
    ) -> Dict[str, Any]:
        """
        Phase 2: Create sprint plan from user stories
        
        Args:
            user_stories: User stories from Phase 1
            team_size: Number of team members
            sprint_duration: Sprint length in weeks
            velocity: Team velocity in story points
            save_output: Whether to save output to file
            
        Returns:
            Dictionary containing sprint plan
        """
        print("\n" + "="*60)
        print("PHASE 2: Sprint Planning & Task Breakdown")
        print("="*60)
        
        # Get relevant context
        context = self._get_rag_context("sprint planning agile methodology")
        
        # Process with PlannerAgent
        input_data = {
            "user_stories": user_stories,
            "team_size": team_size,
            "sprint_duration": sprint_duration,
            "velocity": velocity,
            "available_hours": team_size * sprint_duration * 40,
            "constraints": context or "None"
        }
        
        result = self.planner_agent.process(input_data)
        
        if save_output:
            self._save_result(result, f"sprint_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        print("\n✓ Sprint plan created successfully!")
        return result
    
    def generate_code(
        self,
        task_description: str,
        language: str = "Python",
        framework: str = "FastAPI",
        acceptance_criteria: str = "",
        save_output: bool = True
    ) -> Dict[str, Any]:
        """
        Phase 3: Generate production-quality code
        
        Args:
            task_description: Description of what to implement
            language: Programming language
            framework: Framework to use
            acceptance_criteria: Acceptance criteria for the task
            save_output: Whether to save output to file
            
        Returns:
            Dictionary containing generated code
        """
        print("\n" + "="*60)
        print("PHASE 3: Code Generation")
        print("="*60)
        
        # Get relevant context
        context = self._get_rag_context(f"{language} {framework} coding standards")
        
        # Process with CoderAgent
        input_data = {
            "task_description": task_description,
            "language": language,
            "framework": framework,
            "patterns": "Repository, Service, Dependency Injection",
            "acceptance_criteria": acceptance_criteria,
            "context": context or ""
        }
        
        result = self.coder_agent.process(input_data)
        
        if save_output:
            self._save_result(result, f"generated_code_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        print("\n✓ Code generated successfully!")
        return result
    
    def review_code(
        self,
        code: str,
        language: str = "Python",
        requirements: str = "",
        save_output: bool = True
    ) -> Dict[str, Any]:
        """
        Phase 4: Review code quality
        
        Args:
            code: Code to review
            language: Programming language
            requirements: Requirements/acceptance criteria
            save_output: Whether to save output to file
            
        Returns:
            Dictionary containing review results
        """
        print("\n" + "="*60)
        print("PHASE 4: Code Review & Quality Assurance")
        print("="*60)
        
        # Get relevant context
        context = self._get_rag_context(f"{language} code review testing best practices")
        
        # Process with ReviewerAgent
        input_data = {
            "code": code,
            "language": language,
            "context": context or "",
            "requirements": requirements
        }
        
        result = self.reviewer_agent.process(input_data)
        
        if save_output:
            self._save_result(result, f"code_review_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        print("\n✓ Code review completed successfully!")
        return result
    
    def generate_documentation(
        self,
        doc_type: str,
        project_info: str,
        content: str,
        audience: str = "Technical",
        save_output: bool = True
    ) -> Dict[str, Any]:
        """
        Phase 5: Generate documentation
        
        Args:
            doc_type: Type of documentation (README, SRS, API, etc.)
            project_info: Project information
            content: Content to document
            audience: Target audience
            save_output: Whether to save output to file
            
        Returns:
            Dictionary containing generated documentation
        """
        print("\n" + "="*60)
        print("PHASE 5: Documentation Generation")
        print("="*60)
        
        # Get relevant context
        context = self._get_rag_context(f"{doc_type} documentation standards")
        
        # Process with DocAgent
        input_data = {
            "doc_type": doc_type,
            "project_info": project_info,
            "content": content,
            "audience": audience,
            "requirements": context or ""
        }
        
        result = self.doc_agent.process(input_data)
        
        if save_output:
            self._save_result(result, f"{doc_type.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        print("\n✓ Documentation generated successfully!")
        return result
    
    def run_full_pipeline(
        self,
        project_description: str,
        requirements: str,
        team_size: int = 5,
        language: str = "Python"
    ) -> Dict[str, Any]:
        """
        Run the complete development pipeline
        
        Args:
            project_description: Overall project description
            requirements: Initial requirements
            team_size: Team size for planning
            language: Programming language
            
        Returns:
            Dictionary containing all phase results
        """
        print("\n" + "="*80)
        print(" AI-POWERED PROJECT DEVELOPMENT ASSISTANT - FULL PIPELINE ".center(80))
        print("="*80)
        
        results = {}
        
        # Phase 1: Requirements Analysis
        spec_result = self.analyze_requirements(project_description, requirements)
        results['user_stories'] = spec_result
        
        # Phase 2: Sprint Planning
        plan_result = self.create_sprint_plan(
            user_stories=spec_result['user_stories'],
            team_size=team_size
        )
        results['sprint_plan'] = plan_result
        
        # Phase 3: Code Generation (for first task as example)
        code_result = self.generate_code(
            task_description=f"Implement core functionality for: {project_description}",
            language=language,
            acceptance_criteria=requirements
        )
        results['generated_code'] = code_result
        
        # Phase 4: Code Review
        review_result = self.review_code(
            code=code_result['generated_code'],
            language=language,
            requirements=requirements
        )
        results['code_review'] = review_result
        
        # Phase 5: Documentation
        doc_result = self.generate_documentation(
            doc_type="README",
            project_info=project_description,
            content=f"User Stories: {spec_result['user_stories']}\n\nCode: {code_result['generated_code']}"
        )
        results['documentation'] = doc_result
        
        print("\n" + "="*80)
        print(" PIPELINE COMPLETED SUCCESSFULLY! ".center(80))
        print("="*80)
        print(f"\nAll outputs saved to: {config.output_dir}")
        
        return results


def main():
    """Main entry point for demonstration"""
    # Initialize assistant
    assistant = ProjectDevelopmentAssistant(use_rag=True)
    
    # Example project
    project_description = """
    E-Commerce Shopping Cart System
    A web-based shopping cart application that allows users to browse products, 
    add items to cart, and complete purchases with payment integration.
    """
    
    requirements = """
    1. User authentication and authorization
    2. Product catalog with search and filtering
    3. Shopping cart functionality (add, remove, update quantities)
    4. Checkout process with payment integration
    5. Order history and tracking
    6. Admin panel for product management
    7. RESTful API for mobile app integration
    """
    
    # Run full pipeline
    results = assistant.run_full_pipeline(
        project_description=project_description,
        requirements=requirements,
        team_size=5,
        language="Python"
    )
    
    print("\n✓ Full development pipeline completed!")
    print(f"Check {config.output_dir} for all generated artifacts.")


if __name__ == "__main__":
    main()
