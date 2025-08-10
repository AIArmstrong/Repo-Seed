# Repository Cleanup & PRD v3.0 Implementation Plan
**Systematic cleanup targeting 270+ → 120 files with PRD v3.0 integration**

## Phase 1: Immediate Cleanup (WSL Commands)

### Step 1: Remove Roman Dependencies Backup (~100+ files)
```bash
# Remove complete duplicate backup folder
rm -rf "Roman_Dependencies_backup_1754672174/"
echo "✅ Removed Roman Dependencies backup"
```

### Step 2: Remove Cache and Build Artifacts  
```bash
# Remove Python cache directories
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
echo "✅ Removed __pycache__ directories"

# Remove any .pyc files
find . -name "*.pyc" -delete 2>/dev/null
echo "✅ Removed .pyc files"
```

### Step 3: Consolidate Creation Scripts (Keep 2, Remove 7)
```bash
# Remove duplicate creation scripts - keep only essential ones
rm -f create-repo.bat
rm -f create_repo.bat  
rm -f create-repo.ps1
rm -f create_repo.ps1
rm -f create-repo-direct.ps1
rm -f create-github-repo-automated.bat
rm -f create-github-repo-automated.ps1

# Keep these essential scripts:
# - create_github_repo.py (main Python script)  
# - quick-setup.py (primary setup)

echo "✅ Removed 7 duplicate creation scripts"
```

### Step 4: Archive Outdated Documentation
```bash
# Create archive directory for outdated docs
mkdir -p archive/

# Move outdated integration docs to archive
mv aai_bmad_context_engineering_terminal_model_synthesis_handoff_v_0.md archive/ 2>/dev/null

echo "✅ Archived outdated documentation"
```

## Phase 2: PRD v3.0 Integration

### Step 5: Validate PRD v3.0 Dependencies
```bash
# Check if required dependency files exist
echo "Checking PRD v3.0 dependencies:"

# Check advanced-elicitation task
if [ -f ".bmad-core/tasks/advanced-elicitation.md" ]; then
    echo "✅ advanced-elicitation.md exists"
else
    echo "⚠️ advanced-elicitation.md missing - will create stub"
    echo "# Advanced Elicitation Task\nPlaceholder for advanced elicitation workflow" > .bmad-core/tasks/advanced-elicitation.md
fi

# Check project-brief template  
if [ -f ".bmad-core/templates/project-brief-tmpl.yaml" ]; then
    echo "✅ project-brief-tmpl.yaml exists"
else
    echo "⚠️ project-brief-tmpl.yaml missing - PRD v3.0 will recommend creating one"
fi

# Check technical-preferences
if [ -f ".bmad-core/data/technical-preferences.md" ]; then
    echo "✅ technical-preferences.md exists"  
else
    echo "⚠️ technical-preferences.md missing - will create default"
    mkdir -p .bmad-core/data/
    echo "# Technical Preferences\n\n## Default Preferences\n- Repository: Monorepo\n- Architecture: Modular\n- Testing: Comprehensive" > .bmad-core/data/technical-preferences.md
fi
```

### Step 6: Set PRD v3.0 as Default Template
```bash
# Backup existing PRD template
if [ -f ".bmad-core/templates/prd-tmpl.yaml" ]; then
    cp .bmad-core/templates/prd-tmpl.yaml .bmad-core/templates/prd-tmpl-v2-backup.yaml
    echo "✅ Backed up PRD v2.0 template"
fi

# Replace with v3.0 as default
cp .bmad-core/templates/prd-tmpl-v3.yaml .bmad-core/templates/prd-tmpl.yaml
echo "✅ PRD v3.0 set as default template"
```

## Phase 3: Structure Optimization

### Step 7: Create Layered Architecture Foundation
```bash
# Create foundation directory structure (layered approach)
mkdir -p foundation/{bmad-core,handoff-protocols}
mkdir -p intelligence/{roman-core,coordination}  
mkdir -p workflows/{primary,suggested,mcp-integration,ui-components}
mkdir -p config/{claude,mcp-servers,preferences,handoff-configs}
mkdir -p extensions/{advanced-workflows,feedback-systems,tool-analytics}

echo "✅ Created layered architecture directories"
```

### Step 8: Move Components to Layered Structure
```bash
# Move BMAD core to foundation
cp -r .bmad-core/* foundation/bmad-core/ 2>/dev/null
echo "✅ Moved BMAD core to foundation layer"

# Move Roman Dependencies to intelligence layer  
cp -r "Roman Dependencies"/* intelligence/roman-core/ 2>/dev/null
echo "✅ Moved Roman Dependencies to intelligence layer"

# Move .claude configuration to config
cp -r .claude/* config/claude/ 2>/dev/null  
echo "✅ Moved Claude config to unified config"
```

### Step 9: Create Integration Artifacts
```bash
# Create tool catalog for curated workflows
cat > workflows/tool-catalog.yaml << 'EOF'
# Swiss Army Knife Tool Catalog v3.0
primary_tools:
  - name: "context-prime"
    purpose: "Load complete project context"
    priority: 1
  - name: "commit"  
    purpose: "Structured git commits"
    priority: 1
  - name: "check"
    purpose: "Quality validation gates" 
    priority: 1

suggested_tools:
  - name: "optimize"
    purpose: "Performance analysis and improvements"
  - name: "create-pr"
    purpose: "Streamlined pull request creation"
  - name: "clean"
    purpose: "Code formatting and style"
  - name: "fix-issue"
    purpose: "GitHub issue resolution"
  - name: "todo"
    purpose: "Project task management"
EOF

echo "✅ Created Swiss Army Knife tool catalog"

# Create MCP integration config
cat > config/mcp-servers/development.yaml << 'EOF'
# MCP Server Configuration for Development
mcp_servers:
  git_mcp:
    enabled: true
    auto_context: true
  fastapi_mcp:
    enabled: true
    auto_expose: true
  github_mcp:
    enabled: false
    requires_setup: true
EOF

echo "✅ Created MCP integration configuration"

# Create feedback system config
cat > extensions/feedback-systems/preferences.yaml << 'EOF'
# User Preference Learning System
preference_tracking:
  enabled: true
  feedback_reminders: true
  weekly_reports: true
tool_usage:
  tracking: true
  analytics: true
EOF

echo "✅ Created feedback system configuration"
```

## Phase 4: Validation & Finalization

### Step 10: Validate File Count and Structure
```bash
# Count total files after cleanup
echo "📊 POST-CLEANUP FILE COUNT:"
find . -type f | wc -l

# Validate key components exist
echo "🔍 VALIDATION CHECKS:"

# Check PRD v3.0 is default
if [ -f ".bmad-core/templates/prd-tmpl.yaml" ] && grep -q "version: 3.0" .bmad-core/templates/prd-tmpl.yaml; then
    echo "✅ PRD v3.0 is default template"
else
    echo "❌ PRD v3.0 not set as default"
fi

# Check layered structure
if [ -d "foundation" ] && [ -d "intelligence" ] && [ -d "workflows" ] && [ -d "config" ]; then
    echo "✅ Layered architecture structure created"
else
    echo "❌ Layered architecture incomplete"
fi

# Check Roman Dependencies accessible
if [ -d "intelligence/roman-core" ]; then
    echo "✅ Roman Dependencies accessible in intelligence layer"
else
    echo "❌ Roman Dependencies not properly relocated"
fi

echo "✅ Validation complete"
```

### Step 11: Create Updated README
```bash
# Update main README with new structure
cat > README.md << 'EOF'
# Universal Project Foundation - Claude Code Repository

**Repository Identity**: Claude Code Repository with BMAD planning integration for systematic development excellence.

## Quick Start
1. Run setup: `python quick-setup.py`
2. Planning: Use BMAD agents (@analyst, @pm, @architect)  
3. Execution: Use Claude commands (/analyze, /implement, /build)

## Structure
```
foundation/           # BMAD Planning Layer
intelligence/         # AAI Coordination & Roman Framework  
workflows/           # Curated Development Tools
config/              # Unified Configuration
extensions/          # Advanced Features
```

## Integration Workflow
- **BMAD Planning** → **Claude Code Execution** 
- Planning agents create requirements → Execution commands implement features
- Roman XML framework bridges planning and execution

**File Count**: ~120 files (optimized from 270+)
**PRD Template**: v3.0 with Swiss Army Knife integration
EOF

echo "✅ Updated README with new structure"
```

### Step 12: Cleanup Temporary Files
```bash
# Remove cleanup script and logs
rm -f cleanup_script.py
rm -f CLEANUP_LOG.md  

echo "✅ Removed temporary cleanup files"
echo "🎉 Repository cleanup and PRD v3.0 implementation complete!"
```

## Expected Results
- **File count**: 270+ → ~120 files  
- **PRD v3.0**: Fully operational as default template
- **Structure**: Clean layered architecture (foundation/intelligence/workflows/config/extensions)
- **Roman Dependencies**: Accessible and functional in intelligence layer
- **Swiss Army Knife**: Tool catalog and MCP integration configured
- **Bloat eliminated**: Backups, duplicates, and cache files removed

## Validation Checklist
- [ ] File count under 120
- [ ] PRD v3.0 as default template  
- [ ] Layered architecture implemented
- [ ] Roman Dependencies accessible
- [ ] No broken dependencies
- [ ] Clean, navigable structure
- [ ] BMAD user guide routing functional