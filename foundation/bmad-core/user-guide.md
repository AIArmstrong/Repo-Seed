# BMad-Method User Guide - Claude Code Integration

**Repository Identity**: This is a **Claude Code Repository** utilizing CLAUDE.md and .claude functions, with **BMAD planning integration** for systematic development excellence.

**Core Concept**: BMAD handles planning and requirements → Claude Code executes implementation using the Roman XML framework. They function independently but foster strong coordinated handoffs.

This guide will help you understand how to use BMAD for planning, then seamlessly transition to Claude Code execution.

## The BMad Plan and Execute Workflow

First, here is the full standard Greenfield Planning + Execution Workflow. Brownfield is very similar, but it's suggested to understand this greenfield first, even if on a simple project before tackling a brownfield project. The BMad Method needs to be installed to the root of your new project folder. For the planning phase, you can optionally perform it with powerful web agents, potentially resulting in higher quality results at a fraction of the cost it would take to complete if providing your own API key or credits in some Agentic tools. For planning, powerful thinking models and larger context - along with working as a partner with the agents will net the best results.

If you are going to use the BMad Method with a Brownfield project (an existing project), review **[Working in the Brownfield](./working-in-the-brownfield.md)**.

If you do not see the diagrams that following rendering, you can install Markdown All in One along with the Markdown Preview Mermaid Support plugins to VSCode (or one of the forked clones). With these plugin's, if you right click on the tab when open, there should be a Open Preview option, or check the IDE documentation.

### The Planning Workflow (Web UI or Powerful IDE Agents)

Before development begins, BMad follows a structured planning workflow that's ideally done in web UI for cost efficiency:

```mermaid
graph TD
    A["Start: Project Idea"] --> B{"Optional: Analyst Research"}
    B -->|Yes| C["Analyst: Brainstorming (Optional)"]
    B -->|No| G{"Project Brief Available?"}
    C --> C2["Analyst: Market Research (Optional)"]
    C2 --> C3["Analyst: Competitor Analysis (Optional)"]
    C3 --> D["Analyst: Create Project Brief"]
    D --> G
    G -->|Yes| E["PM: Create PRD from Brief (Fast Track)"]
    G -->|No| E2["PM: Interactive PRD Creation (More Questions)"]
    E --> F["PRD Created with FRs, NFRs, Epics & Stories"]
    E2 --> F
    F --> F2{"UX Required?"}
    F2 -->|Yes| F3["UX Expert: Create Front End Spec"]
    F2 -->|No| H["Architect: Create Architecture from PRD"]
    F3 --> F4["UX Expert: Generate UI Prompt for Lovable/V0 (Optional)"]
    F4 --> H2["Architect: Create Architecture from PRD + UX Spec"]
    H --> I["PO: Run Master Checklist"]
    H2 --> I
    I --> J{"Documents Aligned?"}
    J -->|Yes| K["Planning Complete"]
    J -->|No| L["PO: Update Epics & Stories"]
    L --> M["Update PRD/Architecture as needed"]
    M --> I
    K --> N["📁 Switch to IDE (If in a Web Agent Platform)"]
    N --> O["PO: Shard Documents"]
    O --> P["Ready for SM/Dev Cycle"]

    style A fill:#f5f5f5,color:#000
    style B fill:#e3f2fd,color:#000
    style C fill:#e8f5e9,color:#000
    style C2 fill:#e8f5e9,color:#000
    style C3 fill:#e8f5e9,color:#000
    style D fill:#e8f5e9,color:#000
    style E fill:#fff3e0,color:#000
    style E2 fill:#fff3e0,color:#000
    style F fill:#fff3e0,color:#000
    style F2 fill:#e3f2fd,color:#000
    style F3 fill:#e1f5fe,color:#000
    style F4 fill:#e1f5fe,color:#000
    style G fill:#e3f2fd,color:#000
    style H fill:#f3e5f5,color:#000
    style H2 fill:#f3e5f5,color:#000
    style I fill:#f9ab00,color:#fff
    style J fill:#e3f2fd,color:#000
    style K fill:#34a853,color:#fff
    style L fill:#f9ab00,color:#fff
    style M fill:#fff3e0,color:#000
    style N fill:#1a73e8,color:#fff
    style O fill:#f9ab00,color:#fff
    style P fill:#34a853,color:#fff
```

#### BMAD → Claude Code Transition

**Critical Handoff Point**: Once BMAD planning is complete, transition to Claude Code execution:

1. **BMAD Planning Complete**: Project Brief + PRD + Architecture ready
2. **Claude Code Context Loading**: Use **`.claude/commands/analyze.md`** to load BMAD outputs
3. **Document Processing**: Use **`.claude/commands/build.md`** for systematic implementation
4. **Quality Validation**: Use **`.claude/commands/test.md`** against BMAD standards

## 🚀 BMAD → Claude Code Command Routing

**After BMAD planning is complete, execute using these Claude Code commands:**

### **Planning Complete? → Use These .claude Commands:**

| BMAD Output | Claude Code Command | Purpose |
|-------------|-------------------|---------|
| Project Brief | **`/analyze`** | Load requirements and context |
| PRD + Stories | **`/implement`** | Execute stories using Roman XML framework |
| Architecture | **`/build`** | Systematic implementation with standards |
| Quality Gates | **`/test`** | Validate against BMAD requirements |
| Any Issues | **`/research`** | Deep investigation and problem solving |

### **Direct Routing Paths:**
```bash
# BMAD Planning Complete? Route to Claude Code:
BMAD Project Brief → .claude/commands/analyze.md
BMAD PRD + Stories → .claude/commands/implement.md  
BMAD Architecture → .claude/commands/build.md
BMAD Quality Gates → .claude/commands/test.md
BMAD Iterations → .claude/commands/innovate.md
```

### **Advanced Integration Commands:**
```bash
# For complex project coordination:
/task              # Roman XML framework task management
/generate-prp      # Convert BMAD stories to PRP format
/log               # Track progress and decisions
/think             # Deep analysis integration
/cleanup           # Code organization and standards
```

### **Roman XML Framework Integration:**
All `.claude/commands/` use the **Roman XML framework** for systematic execution:
- **Structured XML instructions** for consistent AI agent behavior
- **Quality gates** and validation checkpoints
- **Context awareness** and systematic processing
- **Coordinated handoffs** between different execution phases

### The Core Development Cycle (IDE)

Once planning is complete and documents are sharded, BMad follows a structured development workflow:

```mermaid
graph TD
    A["Development Phase Start"] --> B["SM: Reviews Previous Story Dev/QA Notes"]
    B --> B2["SM: Drafts Next Story from Sharded Epic + Architecture"]
    B2 --> B3{"PO: Validate Story Draft (Optional)"}
    B3 -->|Validation Requested| B4["PO: Validate Story Against Artifacts"]
    B3 -->|Skip Validation| C{"User Approval"}
    B4 --> C
    C -->|Approved| D["Dev: Sequential Task Execution"]
    C -->|Needs Changes| B2
    D --> E["Dev: Implement Tasks + Tests"]
    E --> F["Dev: Run All Validations"]
    F --> G["Dev: Mark Ready for Review + Add Notes"]
    G --> H{"User Verification"}
    H -->|Request QA Review| I["QA: Senior Dev Review + Active Refactoring"]
    H -->|Approve Without QA| M["IMPORTANT: Verify All Regression Tests and Linting are Passing"]
    I --> J["QA: Review, Refactor Code, Add Tests, Document Notes"]
    J --> L{"QA Decision"}
    L -->|Needs Dev Work| D
    L -->|Approved| M
    H -->|Needs Fixes| D
    M --> N["IMPORTANT: COMMIT YOUR CHANGES BEFORE PROCEEDING!"]
    N --> K["Mark Story as Done"]
    K --> B

    style A fill:#f5f5f5,color:#000
    style B fill:#e8f5e9,color:#000
    style B2 fill:#e8f5e9,color:#000
    style B3 fill:#e3f2fd,color:#000
    style B4 fill:#fce4ec,color:#000
    style C fill:#e3f2fd,color:#000
    style D fill:#e3f2fd,color:#000
    style E fill:#e3f2fd,color:#000
    style F fill:#e3f2fd,color:#000
    style G fill:#e3f2fd,color:#000
    style H fill:#e3f2fd,color:#000
    style I fill:#f9ab00,color:#fff
    style J fill:#ffd54f,color:#000
    style K fill:#34a853,color:#fff
    style L fill:#e3f2fd,color:#000
    style M fill:#ff5722,color:#fff
    style N fill:#d32f2f,color:#fff
```

## Installation

### Optional

If you want to do the planning in the Web with Claude (Sonnet 4 or Opus), Gemini Gem (2.5 Pro), or Custom GPT's:

1. Navigate to `dist/teams/`
2. Copy `team-fullstack.txt`
3. Create new Gemini Gem or CustomGPT
4. Upload file with instructions: "Your critical operating instructions are attached, do not break character as directed"
5. Type `/help` to see available commands

### IDE Project Setup

```bash
# Interactive installation (recommended)
npx bmad-method install
```

## Special Agents

There are two bmad agents - in the future they will be consolidated into the single bmad-master.

### BMad-Master

This agent can do any task or command that all other agents can do, aside from actual story implementation. Additionally, this agent can help explain the BMad Method when in the web by accessing the knowledge base and explaining anything to you about the process.

If you don't want to bother switching between different agents aside from the dev, this is the agent for you. Just remember that as the context grows, the performance of the agent degrades, therefore it is important to instruct the agent to compact the conversation and start a new conversation with the compacted conversation as the initial message. Do this often, preferably after each story is implemented.

### BMad-Orchestrator

This agent should NOT be used within the IDE, it is a heavy weight special purpose agent that utilizes a lot of context and can morph into any other agent. This exists solely to facilitate the team's within the web bundles. If you use a web bundle you will be greeted by the BMad Orchestrator.

### How Agents Work

#### Dependencies System

Each agent has a YAML section that defines its dependencies:

```yaml
dependencies:
  templates:
    - prd-template.md
    - user-story-template.md
  tasks:
    - create-doc.md
    - shard-doc.md
  data:
    - bmad-kb.md
```

**Key Points:**

- Agents only load resources they need (lean context)
- Dependencies are automatically resolved during bundling
- Resources are shared across agents to maintain consistency

#### Agent Interaction

**BMAD Planning (Web UI or IDE):**

```bash
# BMAD agents for planning phase:
@analyst    # Brainstorming, research, project briefs
@pm         # PRD creation, story management  
@architect  # System architecture, tech stack decisions
@po         # Product owner validation, story oversight
@ux-expert  # UI/UX specifications and design
```

**Claude Code Execution (IDE):**

```bash
# Claude Code commands for implementation:
/analyze     # Load BMAD outputs and analyze requirements
/implement   # Execute BMAD stories with Roman XML framework
/build       # Systematic development with architecture standards
/test        # Validate against BMAD quality gates
/commit      # Structured version control
/research    # Deep investigation when blocked
/cleanup     # Code organization and standards enforcement
```

**Coordinated Workflow Example:**
```bash
# 1. BMAD Planning Phase:
@analyst "Create project brief for todo app"
@pm "Generate PRD from the project brief" 
@architect "Design system architecture"

# 2. Handoff to Claude Code:
/analyze "Load the BMAD planning outputs"
/implement "Execute the first epic stories"  
/test "Validate against acceptance criteria"
/commit "Save progress with structured commits"
```

#### Interactive Modes

- **Incremental Mode**: Step-by-step with user input
- **YOLO Mode**: Rapid generation with minimal interaction

## IDE Integration

### IDE Best Practices

- **Context Management**: Keep relevant files only in context, keep files as lean and focused as necessary
- **Agent Selection**: Use appropriate agent for task
- **Iterative Development**: Work in small, focused tasks
- **File Organization**: Maintain clean project structure
- **Commit Regularly**: Save your work frequently

## Technical Preferences System

BMad includes a personalization system through the `technical-preferences.md` file located in `.bmad-core/data/` - this can help bias the PM and Architect to recommend your preferences for design patterns, technology selection, or anything else you would like to put in here.

### Using with Web Bundles

When creating custom web bundles or uploading to AI platforms, include your `technical-preferences.md` content to ensure agents have your preferences from the start of any conversation.

## Core Configuration

The `bmad-core/core-config.yaml` file is a critical config that enables BMad to work seamlessly with differing project structures, more options will be made available in the future. Currently the most important is the devLoadAlwaysFiles list section in the yaml.

### Developer Context Files

Define which files the dev agent should always load:

```yaml
devLoadAlwaysFiles:
  - docs/architecture/coding-standards.md
  - docs/architecture/tech-stack.md
  - docs/architecture/project-structure.md
```

You will want to verify from sharding your architecture that these documents exist, that they are as lean as possible, and contain exactly the information you want your dev agent to ALWAYS load into it's context. These are the rules the agent will follow.

As your project grows and the code starts to build consistent patterns, coding standards should be reduced to include only the standards that the agent still makes with. The agent will look at surrounding code in files to infer the coding standards that are relevant to the current task.

## Getting Help

- **Discord Community**: [Join Discord](https://discord.gg/gk8jAdXWmj)
- **GitHub Issues**: [Report bugs](https://github.com/bmadcode/bmad-method/issues)
- **Documentation**: [Browse docs](https://github.com/bmadcode/bmad-method/docs)
- **YouTube**: [BMadCode Channel](https://www.youtube.com/@BMadCode)

## 🤝 BMAD + Claude Code Integration Benefits

### **Independent Yet Coordinated Operation**
- **BMAD Territory**: Planning, requirements, architecture, story creation
- **Claude Code Territory**: Implementation, testing, deployment, code management
- **Clean Handoffs**: Clear transition points with defined outputs/inputs
- **Roman XML Bridge**: Systematic execution framework connecting both domains

### **Maximum Leverage Through Integration**
- **Strategic Planning**: BMAD ensures comprehensive requirements and architecture
- **Systematic Execution**: Claude Code with Roman XML ensures consistent, quality implementation
- **Quality Gates**: Validation at every transition point
- **Continuous Learning**: Feedback loops between planning and execution phases

### **File Locations and Navigation**
```bash
# BMAD Planning Resources:
.bmad-core/agents/          # BMAD planning agents
.bmad-core/templates/       # PRD and architecture templates  
.bmad-core/tasks/           # BMAD workflow tasks

# Claude Code Execution Resources:  
.claude/commands/           # Implementation commands (Roman XML)
.claude/instructions/       # Detailed execution instructions
.claude/agents/            # Specialized execution agents

# Integration Points:
Roman Dependencies/        # Roman XML framework (execution bridge)
config/                   # Unified configuration management
```

### **Quick Start Integration Workflow**
1. **Planning**: Use BMAD agents (@analyst, @pm, @architect) for project setup
2. **Handoff**: Documents ready? Transition to Claude Code execution
3. **Execution**: Use `/analyze` → `/implement` → `/build` → `/test` → `/commit`
4. **Iteration**: Use `/innovate` for improvements, cycle back to BMAD for major changes

## Conclusion

**BMAD + Claude Code Integration** creates a comprehensive development system where strategic planning meets systematic execution. BMAD handles the "what" and "why" while Claude Code handles the "how" and "when" - together they provide unmatched development capability.

Remember: This integrated system enhances your development process through systematic excellence. Use BMAD for thorough planning, Claude Code for consistent execution, and the Roman XML framework as the bridge between strategic thinking and tactical implementation.
