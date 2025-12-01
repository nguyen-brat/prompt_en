# Quick Start Guide

## ✓ System Status
Your AI-Powered Project Development Assistant is **fully configured and tested** with Azure OpenAI.

## Run the Application

### Option 1: Demo Mode (Recommended First)
```bash
python demo.py
```
See sample outputs from all 5 agents without making API calls.

### Option 2: Full Pipeline
```bash
python main.py
```
Run the complete development pipeline with the e-commerce example.

### Option 3: Custom Usage
```python
from main import ProjectDevelopmentAssistant

# Initialize
assistant = ProjectDevelopmentAssistant(use_rag=True)

# Use specific agents
result = assistant.analyze_requirements(
    project_description="Your project",
    requirements="Your requirements"
)
```

## Configuration

### Current Settings
- **Endpoint**: Azure OpenAI (azure-openai-277875)
- **Deployment**: gpt-4o-mini
- **API Version**: 2024-12-01-preview

### Temperature by Agent
- **SpecAgent**: 0.3 (precise requirements)
- **PlannerAgent**: 0.5 (balanced planning)
- **CoderAgent**: 0.2 (accurate code)
- **ReviewerAgent**: 0.3 (consistent reviews)
- **DocAgent**: 0.4 (clear documentation)

## Five Specialized Agents

1. **SpecAgent** - Requirements → User Stories
2. **PlannerAgent** - User Stories → Sprint Plans
3. **CoderAgent** - Tasks → Production Code
4. **ReviewerAgent** - Code → Quality Reviews
5. **DocAgent** - Content → Documentation

## Requirements Coverage

✓ DAY 1: Prompt Engineering (5 types, temperature control)
✓ DAY 2: Context Engineering & RAG (vector search, grounding)
✓ DAY 3: PM/BA/SA Use Cases (30 essential prompts)
✓ DAY 4: DEV/QC/QA Use Cases (40 essential prompts)
✓ DAY 5: Capstone Project (5 specialized agents)

## Test Connection
```bash
python test_azure_connection.py
```

## Need Help?
See `AZURE_SETUP_GUIDE.md` for detailed documentation.

---
**Status**: ✓ All systems operational
