# Universal Project Foundation - Setup Guide
*Making this repository work anywhere it's cloned*

## 🎯 Overview
This repository is designed as a **universal template** that automatically adapts to any directory name or location after cloning. The setup system eliminates hardcoded paths and ensures everything works seamlessly regardless of where you clone it.

## 🚀 Quick Start (After Cloning)

### Option 1: One-Command Setup
```bash
python quick-setup.py
```
That's it! This automatically detects your location and configures everything.

### Option 2: Full Setup Control
```bash
python setup/initialize.py
```
This provides more detailed output and control over the setup process.

## 📋 What Gets Configured

### ✅ **Automatic Path Detection**
- Detects current repository location
- Updates all configuration files
- No manual path editing needed

### ✅ **Environment Configuration**
- Generates `.env` with correct paths
- Configures logging and cache directories
- Sets up quality and validation settings

### ✅ **Roman Dependencies Update**
- Updates all Python import paths
- Fixes hardcoded directory references
- Ensures seamless integration

### ✅ **Command System Alignment**
- Updates command instruction paths
- Validates command-instruction mapping
- Ensures framework consistency

### ✅ **Infrastructure Setup**
- Creates required directories (`logs/`, `cache/`, etc.)
- Sets up proper permissions
- Validates system accessibility

## 🔧 Setup Architecture

### Setup Components
```
setup/
├── initialize.py          # Main orchestrator
├── path_detector.py       # Auto-detects paths
├── environment_generator.py # Creates .env files  
├── roman_configurator.py  # Updates Roman Dependencies
├── validator.py           # Tests everything works
├── dependency_checker.py  # Validates requirements
└── README.md             # Detailed documentation
```

### Setup Process Flow
```
1. Pre-flight Checks → 2. Path Detection → 3. Environment Config
                                ↓
6. Finalization ← 5. System Validation ← 4. Roman Dependencies
```

## 🎛️ Configuration Options

### Standard Setup
```bash
python quick-setup.py
# or
python setup/initialize.py
```

### Force Rebuild
```bash
python setup/initialize.py --force-rebuild
```

### Custom Configuration
```bash
python setup/initialize.py --config custom_config.json
```

### Advanced Validation
```bash
python setup/validator.py
```

## 📁 Directory Structure After Setup

```
your-cloned-directory/
├── .env                    # ✅ Auto-configured environment
├── CLAUDE.md              # Main documentation  
├── .claude/
│   ├── commands/          # ✅ Updated command files
│   └── instructions/      # ✅ Proper instruction paths
├── Roman Dependencies/    # ✅ Path-corrected system
├── setup/                 # Setup system components
├── logs/                  # ✅ Created automatically
├── cache/                 # ✅ Created automatically
└── quick-setup.py        # Entry point script
```

## 🔍 Validation & Testing

### System Validation
The setup automatically runs comprehensive validation:
- ✅ File structure integrity
- ✅ Permission accessibility  
- ✅ Environment configuration
- ✅ Roman Dependencies integration
- ✅ Command system functionality
- ✅ Python import validation

### Manual Validation
```bash
# Check specific components
python setup/validator.py

# Check dependencies
python setup/dependency_checker.py

# Validate Roman Dependencies
python -c "
import sys; sys.path.append('Roman Dependencies/foundation_layer')
from roman_config import get_roman_config
print('Roman config loaded successfully')
print(f'Base path: {get_roman_config().paths.base_path}')
"
```

## ⚠️ Troubleshooting

### Common Issues

**Setup fails with permission errors:**
```bash
# Check directory permissions
ls -la
# Make sure you have write access to the repository directory
chmod -R u+w .
```

**Python import errors:**
```bash
# Check Python version (requires 3.8+)
python --version

# Check if running from correct directory
pwd
# Should be in the repository root
```

**Roman Dependencies not working:**
```bash
# Force rebuild Roman configuration
python setup/initialize.py --force-rebuild

# Validate Roman setup
python setup/roman_configurator.py
```

**Environment variables not working:**
```bash
# Check .env file was created
cat .env

# Verify paths are correct
grep "AAI_BASE_PATH" .env
```

### Getting Help

1. **Check Setup Logs**
   ```bash
   cat logs/setup.log
   ```

2. **Run Validation**
   ```bash
   python setup/validator.py
   ```

3. **Force Complete Rebuild**
   ```bash
   python setup/initialize.py --force-rebuild
   ```

4. **Check Dependencies**
   ```bash
   python setup/dependency_checker.py
   ```

## 🔄 Re-running Setup

### When to Re-run Setup
- Repository moved to new location
- Configuration corruption
- Major system changes
- After updating the Universal Project Foundation

### How to Re-run
```bash
# Standard re-setup
python setup/initialize.py --force-rebuild

# Or use quick setup
python quick-setup.py
```

## 🏗️ For Developers

### Extending the Setup System

**Adding New Configuration:**
1. Edit `environment_generator.py` to add new variables
2. Update `validator.py` to validate new settings
3. Test with `python setup/initialize.py --force-rebuild`

**Adding New Dependencies:**
1. Edit `dependency_checker.py` to add new requirements
2. Update validation logic
3. Test dependency checking

**Adding New Roman Components:**
1. Edit `roman_configurator.py` to handle new files
2. Add path replacement patterns
3. Update validation in `validator.py`

### Setup System API
```python
from setup.path_detector import PathDetector
from setup.environment_generator import EnvironmentGenerator

# Detect paths programmatically
detector = PathDetector()
paths = detector.detect_all_paths()

# Generate environment config
generator = EnvironmentGenerator(repo_root)
config = generator.generate_environment_config(
    base_path=paths["repo_root"],
    repo_name=paths["repo_name"]
)
```

## 🎯 Benefits of This System

### ✅ **True Portability**
- Works in any directory name
- No manual configuration needed
- Automatic path adaptation

### ✅ **Zero-Effort Cloning**
- Clone → Run setup → Ready to use
- No hardcoded dependencies
- Self-configuring system

### ✅ **Robust Validation**
- Comprehensive system testing
- Clear error reporting
- Automatic issue detection

### ✅ **Future-Proof**
- Extensible architecture
- Easy to add new components
- Maintains backward compatibility

## 📚 Additional Resources

- **Main Documentation**: `CLAUDE.md`
- **Architecture Guide**: `STRUCTURE.md`
- **Setup System Details**: `setup/README.md`
- **Roman Dependencies**: `Roman Dependencies/framework/`
- **Command System**: `.claude/commands/`

---

## 🎊 Success Indicators

After successful setup, you should see:
- ✅ `.env` file with correct paths for your directory
- ✅ `logs/setup.log` showing successful completion
- ✅ All validation tests passing
- ✅ Commands loading without path errors
- ✅ Roman Dependencies importing successfully

**Ready to use your Universal Project Foundation!**

---
*This setup system makes the Universal Project Foundation truly universal - clone it anywhere, run setup, and it just works.*