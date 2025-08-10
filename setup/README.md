# Universal Project Setup System
*Making this repository clone-adaptable for any directory name*

## Overview
This setup system ensures the Universal Project Foundation works in any cloned directory by automatically detecting and configuring paths, updating configurations, and validating the installation.

## Quick Start
```bash
# After cloning this repo to a new directory:
cd your-new-directory-name
python setup/initialize.py
```

## Setup Architecture

### 1. **Setup Flow**
```
Clone Repo → Run setup/initialize.py → Auto-Configure → Validate → Ready to Use
```

### 2. **Setup Components**

| Script | Purpose | Status |
|--------|---------|--------|
| `initialize.py` | Main orchestrator | ✅ |
| `path_detector.py` | Dynamic path detection | ✅ |
| `environment_generator.py` | Generate .env with correct paths | ✅ |
| `roman_configurator.py` | Update Roman Dependencies paths | ✅ |
| `validator.py` | Test all systems work | ✅ |
| `dependency_checker.py` | Verify required tools | ✅ |

### 3. **Setup Process Stages**

#### **Stage 1: Detection**
- Auto-detect current directory path
- Identify repository structure
- Scan for existing configurations

#### **Stage 2: Configuration**
- Generate new .env file with correct paths
- Update Roman Dependencies path references
- Configure logging and cache directories

#### **Stage 3: Environment**
- Create required directories
- Set up logging infrastructure
- Initialize cache and temp folders

#### **Stage 4: Validation**
- Test command system works
- Validate Roman Dependencies integration
- Check all paths are accessible

#### **Stage 5: Finalization**
- Generate setup report
- Update documentation with new paths
- Mark repository as initialized

## What Gets Updated

### **Environment Variables (.env)**
- All paths automatically updated to current directory
- Base path detection and propagation
- Service configurations preserved

### **Roman Dependencies**
- Python import paths updated
- Log file paths corrected
- Configuration files regenerated

### **Command System**
- Instruction paths updated
- Framework documentation corrected
- Agent path mappings fixed

### **Infrastructure**
- Directory structure created
- Permissions configured
- Validation completed

## Manual Override
```bash
# If you need to reconfigure after moving the directory:
python setup/reconfigure.py --new-path /path/to/new/location

# For advanced configuration:
python setup/initialize.py --config custom_config.json
```

## Validation
After setup, the system automatically validates:
- ✅ All paths are accessible
- ✅ Commands load properly
- ✅ Roman Dependencies integrate correctly
- ✅ Environment variables are valid
- ✅ Logging system works

## Troubleshooting
If setup fails:
1. Check `logs/setup.log` for detailed error information
2. Run `python setup/validator.py` to identify specific issues
3. Use `python setup/initialize.py --force-rebuild` to restart setup
4. Contact support with setup log if issues persist

---
*This setup system makes the Universal Project Foundation truly portable and clone-ready.*