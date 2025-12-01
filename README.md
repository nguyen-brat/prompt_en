# AI-Powered Project Development Assistant

A comprehensive multi-agent system implementing the concepts from the **Prompt Engineering & Context Engineering** training program. This system demonstrates how to leverage Large Language Models (LLMs) effectively across the entire Software Development Life Cycle (SDLC).

## 🎯 Overview

This project implements the capstone project from the 5-day training program, featuring **5 specialized AI agents** that work together to support software development from requirements gathering through documentation.

### The 5 Specialized Agents

1. **SpecAgent** - Requirements Analysis & User Story Generation
   - Analyzes project requirements
   - Generates detailed user stories with acceptance criteria
   - Identifies edge cases and priorities

2. **PlannerAgent** - Sprint Planning & Task Breakdown
   - Creates comprehensive sprint plans
   - Breaks down user stories into tasks
   - Estimates effort and identifies dependencies

3. **CoderAgent** - Code Generation & Implementation
   - Generates production-quality code
   - Creates unit tests
   - Follows best practices and design patterns

4. **ReviewerAgent** - Code Review & Quality Assurance
   - Evaluates code quality
   - Identifies security vulnerabilities
   - Suggests improvements and refactoring

5. **DocAgent** - Documentation Generation
   - Creates comprehensive documentation
   - Generates README files, API docs, and SRS
   - Produces release notes and user guides

## 🏗️ Architecture

```
ai-project-assistant/
├── agents/                      # 5 Specialized Agents
│   ├── __init__.py
│   ├── base_agent.py           # Base agent class
│   ├── spec_agent.py           # Requirements & User Stories
│   ├── planner_agent.py        # Sprint Planning
│   ├── coder_agent.py          # Code Generation
│   ├── reviewer_agent.py       # Code Review
│   └── doc_agent.py            # Documentation
├── prompts/                     # Prompt Templates
│   └── templates.py            # Best practice prompts
├── utils/                       # Utilities
│   └── rag_system.py           # RAG Context Engineering
├── data/                        # Knowledge Base
│   └── knowledge_base.json     # Project standards & guidelines
├── tests/                       # Test Suite
├── config.py                    # Configuration
├── main.py                      # Main Orchestrator
├── demo.py                      # Demo Script (no API key needed)
└── requirements.txt             # Dependencies
```

## ✨ Key Features

### Prompt Engineering Best Practices
- ✅ **Zero-Shot Prompts**: Direct instructions for simple tasks
- ✅ **Few-Shot Prompts**: Examples for pattern recognition
- ✅ **Chain-of-Thought**: Step-by-step reasoning for complex tasks
- ✅ **Role-Based Prompts**: Domain expertise simulation
- ✅ **Template-Based**: Consistent structured outputs

### Context Engineering (RAG)
- ✅ **Knowledge Base Integration**: Access to coding standards and best practices
- ✅ **Context Retrieval**: Relevant information for accurate responses
- ✅ **Grounding**: Reduced hallucinations through external knowledge
- ✅ **Three-Layer Architecture**: System, User, and External Context

### Temperature Optimization
- Low Temperature (0.2-0.3) for code generation and technical tasks
- Medium Temperature (0.4-0.5) for planning and documentation
- Configurable per agent for optimal results

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key (for full functionality)

### Installation

```bash
# Clone the repository
cd /home/claude/ai-project-assistant

# Install dependencies
pip install -r requirements.txt --break-system-packages

# Set up environment variables
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

### Running the Demo (No API Key Required)

```bash
# Run the demo to see the system workflow
python demo.py
```

The demo showcases:
- Complete workflow through all 5 agents
- Sample outputs for each phase
- Prompt engineering techniques
- Context engineering with RAG
- Best practices from the training

### Running with Real AI

```bash
# Run the full system with OpenAI API
python main.py
```

## 📖 Usage Examples

### Individual Agent Usage

```python
from agents import SpecAgent, PlannerAgent, CoderAgent

# Use SpecAgent to analyze requirements
spec_agent = SpecAgent()
result = spec_agent.process({
    "project_description": "E-commerce shopping cart",
    "requirements": "User authentication, product catalog, checkout",
    "context": ""
})
print(result['user_stories'])

# Use CoderAgent to generate code
coder_agent = CoderAgent()
code_result = coder_agent.process({
    "task_description": "Create user registration endpoint",
    "language": "Python",
    "framework": "FastAPI",
    "acceptance_criteria": "JWT authentication, email validation"
})
print(code_result['generated_code'])
```

### Full Pipeline

```python
from main import ProjectDevelopmentAssistant

# Initialize the assistant
assistant = ProjectDevelopmentAssistant(use_rag=True)

# Run complete development pipeline
results = assistant.run_full_pipeline(
    project_description="Task Management System",
    requirements="User auth, CRUD operations, notifications",
    team_size=5,
    language="Python"
)

# Access results from each phase
user_stories = results['user_stories']
sprint_plan = results['sprint_plan']
generated_code = results['generated_code']
code_review = results['code_review']
documentation = results['documentation']
```

### RAG System Usage

```python
from utils.rag_system import SimpleRAG, initialize_sample_knowledge_base

# Initialize knowledge base
rag = initialize_sample_knowledge_base()

# Add custom standards
rag.add_document(
    title="Company Coding Standards",
    content="Our Python standards require...",
    metadata={"category": "standards"}
)

# Retrieve relevant context
context = rag.retrieve_and_format("How should I structure my API?")
```

## 🎓 Training Concepts Implemented

### Day 1: Prompt Engineering Fundamentals
- ✅ LLM mechanics (tokenization, context windows, temperature)
- ✅ Five prompt types implementation
- ✅ Anti-pattern avoidance

### Day 2: Context Engineering
- ✅ Three-layer context architecture
- ✅ RAG system implementation
- ✅ System prompt design

### Day 3: PM/BA/SA Applications
- ✅ Requirements analysis prompts
- ✅ User story generation
- ✅ Architecture documentation

### Day 4: DEV/QC/QA Applications
- ✅ Code generation prompts
- ✅ Test case creation
- ✅ Code review automation

### Day 5: Integrated Multi-Agent System
- ✅ Agent coordination
- ✅ End-to-end workflow
- ✅ Context sharing between agents

## 📊 Benefits & Metrics

Based on the training program metrics:

| Area | Improvement |
|------|-------------|
| Documentation Speed | 30-50% faster |
| Development Time | 20-40% reduction |
| Test Creation | 40-60% faster |
| Deployment Setup | 25-35% quicker |
| Code Consistency | Significantly improved |
| Requirements Clarity | Reduced ambiguity |

## 🛠️ Configuration

### Agent Configuration

Each agent has configurable temperature and token limits in `config.py`:

```python
@dataclass
class Config:
    spec_agent_config: AgentConfig = AgentConfig(temperature=0.3)
    planner_agent_config: AgentConfig = AgentConfig(temperature=0.5)
    coder_agent_config: AgentConfig = AgentConfig(temperature=0.2)
    reviewer_agent_config: AgentConfig = AgentConfig(temperature=0.3)
    doc_agent_config: AgentConfig = AgentConfig(temperature=0.4)
```

### RAG Configuration

```python
# RAG settings in config.py
vector_db_path: str = "./data/vector_db"
chunk_size: int = 1000
chunk_overlap: int = 200
```

## 🧪 Testing

```bash
# Run tests (when implemented)
pytest tests/

# Run with coverage
pytest --cov=agents tests/

# Run specific agent tests
pytest tests/test_spec_agent.py
```

## 📚 Prompt Templates

The system includes production-tested prompt templates for:

### Project Management
- User story generation
- Product roadmap creation
- Stakeholder communication
- Feature prioritization
- Sprint planning

### Business Analysis
- Requirements elicitation
- Gap analysis
- Use case documentation
- Acceptance criteria
- Traceability matrices

### System Architecture
- Architecture design
- Technology recommendations
- API specifications
- Database schema design
- Security reviews

### Development
- Code generation
- Refactoring
- Unit test creation
- Bug fix analysis
- Algorithm implementation

### Quality Assurance
- Test case generation
- Test automation scripts
- Performance testing
- Security testing
- Code review

### Documentation
- README generation
- API documentation
- Technical specifications
- User guides
- Release notes

## 🔐 Security Considerations

- API keys stored in `.env` file (not committed to git)
- Input validation on all agent inputs
- Rate limiting support for API calls
- Secure handling of sensitive information
- Code review for security vulnerabilities

## 🤝 Contributing

This project demonstrates concepts from the training program. To extend:

1. Add new agents for specialized tasks
2. Implement additional prompt templates
3. Enhance RAG with vector embeddings
4. Add CI/CD integration examples
5. Create additional use case examples

## 📄 License

MIT License - Free to use for learning and commercial purposes

## 🙏 Acknowledgments

Based on the **Prompt Engineering & Context Engineering** training program:
- 5-day comprehensive training
- Practical, production-tested prompts
- Real-world SDLC applications
- Industry best practices

## 📞 Support

For questions about:
- **The Training Program**: Contact the training provider
- **This Implementation**: Check issues or documentation
- **Prompt Engineering**: Refer to training materials

## 🚀 Next Steps

1. **Try the Demo**: Run `python demo.py` to see the workflow
2. **Get API Key**: Sign up at https://platform.openai.com
3. **Run Full System**: Execute `python main.py` with your API key
4. **Customize Agents**: Modify prompts for your specific needs
5. **Integrate RAG**: Add your organization's standards to knowledge base

---

**Built with ❤️ following Prompt Engineering & Context Engineering best practices**
