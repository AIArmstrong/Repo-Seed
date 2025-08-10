# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Universal Project Foundation Repository

This repository implements a Swiss Army Knife AI-integrated development framework with layered architecture and BMAD methodology integration.

## Quick Setup Commands

**Initial Setup** (run after cloning):
```bash
python quick-setup.py
```

**Force Rebuild** (if setup issues occur):
```bash
python setup/initialize.py --force-rebuild
```

**Check Setup Status**:
```bash
ls .upf_initialized && echo "✅ Initialized" || echo "❌ Not initialized"
```

## Repository Architecture

### Layered Structure
- **`foundation/`** - BMAD Planning Layer (.bmad-core configurations, templates, tasks)
- **`intelligence/`** - Roman Framework & AI coordination (roman-core modules, coordination logic)
- **`workflows/`** - Curated development tools (tool-catalog.yaml, MCP integration workflows)
- **`config/`** - Unified configuration (claude/, mcp-servers/, preferences/)
- **`extensions/`** - Advanced features (feedback-systems/, tool-analytics/)

### Key Components
- **PRD v3.0**: Swiss Army Knife integrated templates at `foundation/bmad-core/templates/prd-tmpl.yaml`
- **Roman Dependencies**: AI coordination modules in `intelligence/roman-core/`
- **BMAD Agents**: Agent definitions in `config/claude/commands/BMad/agents/`
- **MCP Integration**: Server configs in `config/mcp-servers/development.yaml`

## Development Commands

### BMAD Methodology Commands
Available via `/` prefix in Claude Code:
- `/analyze` - Comprehensive codebase analysis
- `/implement` - Feature implementation with BMAD workflow
- `/build` - Build and validation pipeline
- `/test` - Testing frameworks and validation
- `/generate-prp` - Project Requirements Planning

### AI Agent Coordination
BMAD agent hierarchy accessible via `@agent` syntax:
- `@analyst` - Research, brainstorming, market analysis
- `@pm` - Requirements, PRD creation, story management  
- `@architect` - Tech stack, architecture, security design
- `@ux-expert` - Interface design, user flows
- `@dev` - Feature implementation, code generation
- `@qa` - Testing, validation, quality assurance

### Setup and Validation Commands
```bash
# System validation
python setup/validator.py

# Dependency checking
python setup/dependency_checker.py

# Roman Dependencies path updates
python setup/roman_configurator.py
```

## Context Engineering Standards

### Swiss Army Knife Integration
This repository implements multi-phase AI orchestration:
1. **Phase 1: Ideation & Planning** - Analyst/PM agent coordination
2. **Phase 2: Architecture & Blueprinting** - Architect agent design
3. **Phase 3: Building & Execution** - Dev/SM agent implementation  
4. **Phase 4: Refinement & Evolution** - QA agent validation and learning

### MCP Integration Points
- **Git MCP**: Repository context awareness for AI agents
- **FastAPI MCP**: Backend automation endpoints for AI orchestration
- **Component Library**: Rapid UI development through AI-selected components

### Roman Framework Integration
The intelligence layer provides XML-based coordination between planning agents and execution commands. Key files:
- `intelligence/roman-core/foundation_layer/roman_config.py` - Core configuration
- `intelligence/roman-core/integration_layer/claude_roman_integration.py` - Claude integration bridge
- `intelligence/roman-core/orchestration_layer/chronos_coordinator.py` - Multi-agent coordination

## Working with This Repository

### Before Implementation
1. Always run `/analyze` to understand current context
2. Check `foundation/bmad-core/templates/prd-tmpl.yaml` for Swiss Army Knife requirements
3. Review `config/claude/settings.local.json` for project-specific configurations

### Implementation Pattern
1. Use BMAD agents for planning (`@analyst`, `@pm`, `@architect`)
2. Execute with `/implement` command following B-MAD methodology
3. Validate with `/test` and quality gates defined in the B-MAD framework
4. Deploy following the systematic deployment standards

### AI Agent Coordination
- AI agents coordinate through Roman XML framework in intelligence layer
- MCP servers enable autonomous AI operations on backend systems
- Context engineering ensures AI agents have complete project awareness
- Swiss Army Knife components provide rapid development capabilities

### Validation Requirements
- All implementations must pass B-MAD quality gates (Build-Measure-Analyze-Deploy)
- Evidence-based decision making with 70-95% confidence scoring required
- Roman Dependencies must maintain path consistency across environments
- MCP integration must be validated through development.yaml configuration