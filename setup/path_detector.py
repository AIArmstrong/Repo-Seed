#!/usr/bin/env python3
"""
Universal Project Foundation - Dynamic Path Detector
Automatically detects repository location and structure for clone adaptability

This module provides intelligent path detection that works regardless of
where the repository is cloned or what it's named.

Author: Universal Project Foundation
Version: 1.0
"""

import os
import sys
import platform
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class PathDetector:
    """
    Dynamic path detector for Universal Project Foundation
    
    Automatically detects current repository structure and generates
    appropriate path configurations for any cloned location.
    """
    
    def __init__(self, repo_root: Optional[Path] = None):
        """
        Initialize path detector
        
        Args:
            repo_root: Optional explicit repository root, otherwise auto-detect
        """
        self.repo_root = repo_root or self._detect_repo_root()
        self.platform = platform.system().lower()
        self.path_cache = {}
        
    def _detect_repo_root(self) -> Path:
        """
        Detect repository root by looking for signature files
        
        Returns:
            Path: Repository root directory
        """
        # Start from current file location and work up
        current = Path(__file__).parent
        
        # Look for signature files that indicate repository root
        signature_files = [
            "CLAUDE.md",
            ".claude",
            "Roman Dependencies",
            "STRUCTURE.md"
        ]
        
        # Search up directory tree
        for parent in [current.parent] + list(current.parents):
            if all((parent / sig).exists() for sig in signature_files[:2]):  # CLAUDE.md and .claude
                return parent.resolve()
                
        # Fallback: assume parent of setup directory
        return current.parent.resolve()
        
    def detect_all_paths(self) -> Dict[str, str]:
        """
        Detect all paths needed for Universal Project Foundation
        
        Returns:
            Dict containing all detected paths
        """
        if "all_paths" in self.path_cache:
            return self.path_cache["all_paths"]
            
        repo_root = str(self.repo_root)
        repo_name = self.repo_root.name
        
        paths = {
            # Basic repository info
            "repo_root": repo_root,
            "repo_name": repo_name,
            "platform": self.platform,
            
            # Core structure paths
            "claude_dir": str(self.repo_root / ".claude"),
            "commands_dir": str(self.repo_root / ".claude" / "commands"),
            "instructions_dir": str(self.repo_root / ".claude" / "instructions"),
            "agents_dir": str(self.repo_root / ".claude" / "agents"),
            
            # Layered Architecture paths (v2.0)
            "foundation_layer": str(self.repo_root / "foundation"),
            "intelligence_layer": str(self.repo_root / "intelligence"),
            "workflows_layer": str(self.repo_root / "workflows"),
            "config_layer": str(self.repo_root / "config"),
            "extensions_layer": str(self.repo_root / "extensions"),
            
            # BMAD Core paths (in foundation layer)
            "bmad_core": str(self.repo_root / "foundation" / "bmad-core"),
            "bmad_templates": str(self.repo_root / "foundation" / "bmad-core" / "templates"),
            "bmad_agents": str(self.repo_root / "foundation" / "bmad-core" / "agents"),
            "bmad_tasks": str(self.repo_root / "foundation" / "bmad-core" / "tasks"),
            
            # Roman Dependencies paths (in intelligence layer)
            "roman_dependencies": str(self.repo_root / "intelligence" / "roman-core"),
            "roman_foundation": str(self.repo_root / "intelligence" / "roman-core" / "foundation_layer"),
            "roman_executive": str(self.repo_root / "intelligence" / "roman-core" / "executive_layer"),
            "roman_integration": str(self.repo_root / "intelligence" / "roman-core" / "integration_layer"),
            "roman_framework": str(self.repo_root / "intelligence" / "roman-core" / "framework"),
            "roman_workflows": str(self.repo_root / "intelligence" / "roman-core" / "workflows"),
            
            # Legacy Roman Dependencies paths (backward compatibility)
            "roman_dependencies_legacy": str(self.repo_root / "Roman Dependencies"),
            
            # Workflow and Config paths
            "tool_catalog": str(self.repo_root / "workflows" / "tool-catalog.yaml"),
            "mcp_config": str(self.repo_root / "config" / "mcp-servers"),
            "claude_config": str(self.repo_root / "config" / "claude"),
            "feedback_systems": str(self.repo_root / "extensions" / "feedback-systems"),
            
            # Infrastructure paths
            "logs_dir": str(self.repo_root / "logs"),
            "cache_dir": str(self.repo_root / "cache"),
            "standards_dir": str(self.repo_root / "standards"),
            "dashboards_dir": str(self.repo_root / "dashboards"),
            "research_dir": str(self.repo_root / "research"),
            
            # Configuration files
            "claude_md": str(self.repo_root / "CLAUDE.md"),
            "env_file": str(self.repo_root / ".env"),
            "structure_md": str(self.repo_root / "STRUCTURE.md"),
            "readme": str(self.repo_root / "README.md"),
            
            # Setup paths
            "setup_dir": str(self.repo_root / "setup"),
            "setup_log": str(self.repo_root / "logs" / "setup.log"),
            
            # Source and template directories
            "src_dir": str(self.repo_root / "src"),
            "tests_dir": str(self.repo_root / "tests"),
            "templates_dir": str(self.repo_root / "templates"),
            "config_dir": str(self.repo_root / "config"),
            
            # Framework specific paths
            "frameworks_dir": str(self.repo_root / "frameworks"),
            "bmad_framework": str(self.repo_root / "frameworks" / "bmad")
        }
        
        # Add OS-specific path variations
        paths.update(self._get_platform_specific_paths())
        
        self.path_cache["all_paths"] = paths
        return paths
        
    def _get_platform_specific_paths(self) -> Dict[str, str]:
        """Get platform-specific path configurations"""
        base_paths = {}
        
        if self.platform == "windows":
            # Windows-specific paths
            base_paths.update({
                "user_home": str(Path.home()),
                "appdata": os.environ.get("APPDATA", ""),
                "localappdata": os.environ.get("LOCALAPPDATA", ""),
                "temp_dir": os.environ.get("TEMP", "C:\\temp")
            })
        elif self.platform == "linux":
            # Linux-specific paths (including WSL)
            base_paths.update({
                "user_home": str(Path.home()),
                "config_home": os.environ.get("XDG_CONFIG_HOME", str(Path.home() / ".config")),
                "data_home": os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local" / "share")),
                "temp_dir": "/tmp"
            })
            
            # Check for WSL
            if self._is_wsl():
                base_paths["is_wsl"] = "true"
                base_paths["windows_user"] = self._get_wsl_windows_user()
        elif self.platform == "darwin":
            # macOS-specific paths
            base_paths.update({
                "user_home": str(Path.home()),
                "config_dir": str(Path.home() / "Library" / "Application Support"),
                "temp_dir": "/tmp"
            })
            
        return base_paths
        
    def _is_wsl(self) -> bool:
        """Check if running in Windows Subsystem for Linux"""
        try:
            with open("/proc/version", "r") as f:
                return "microsoft" in f.read().lower()
        except:
            return False
            
    def _get_wsl_windows_user(self) -> str:
        """Get Windows username when running in WSL"""
        try:
            # Try to get Windows username from environment
            windows_user = os.environ.get("USER", "")
            if windows_user:
                return windows_user
                
            # Fallback: extract from current path if in /mnt/c/Users/
            current_path = str(Path.cwd())
            if "/mnt/c/Users/" in current_path:
                parts = current_path.split("/")
                users_index = parts.index("Users")
                if users_index + 1 < len(parts):
                    return parts[users_index + 1]
                    
        except:
            pass
            
        return "unknown"
        
    def get_environment_paths(self) -> Dict[str, str]:
        """
        Get paths formatted for environment variables
        
        Returns:
            Dict: Environment variable compatible paths
        """
        if "env_paths" in self.path_cache:
            return self.path_cache["env_paths"]
            
        all_paths = self.detect_all_paths()
        
        env_paths = {
            # Base AAI paths for Roman system compatibility
            "AAI_BASE_PATH": all_paths["repo_root"],
            "AAI_BRAIN_PATH": all_paths["claude_dir"],
            "AAI_MODULES_PATH": all_paths["roman_foundation"],
            "AAI_INSTRUCTIONS_PATH": all_paths["instructions_dir"],
            "AAI_STANDARDS_PATH": all_paths["standards_dir"],
            
            # Infrastructure paths
            "AAI_LOGS_PATH": all_paths["logs_dir"],
            "AAI_CACHE_PATH": all_paths["cache_dir"],
            "AAI_DASHBOARDS_PATH": all_paths["dashboards_dir"],
            "AAI_AGENTS_PATH": all_paths["agents_dir"],
            "AAI_RESEARCH_PATH": all_paths["research_dir"],
            
            # Additional paths for extensibility
            "UPF_REPO_ROOT": all_paths["repo_root"],
            "UPF_REPO_NAME": all_paths["repo_name"],
            "UPF_SETUP_DIR": all_paths["setup_dir"],
            "UPF_ROMAN_DEPENDENCIES": all_paths["roman_dependencies"]
        }
        
        self.path_cache["env_paths"] = env_paths
        return env_paths
        
    def validate_repository_structure(self) -> Tuple[bool, List[str]]:
        """
        Validate that repository has expected structure
        
        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_issues)
        """
        issues = []
        
        # Required files
        required_files = [
            ("CLAUDE.md", "Main documentation file"),
            ("README.md", "Repository readme"),
            ("STRUCTURE.md", "Structure documentation")
        ]
        
        for file_path, description in required_files:
            if not (self.repo_root / file_path).exists():
                issues.append(f"Missing {description}: {file_path}")
                
        # Required directories (v2.0 layered architecture)
        required_dirs = [
            (".claude", "Claude command system"),
            (".claude/commands", "Command definitions"),
            (".claude/instructions", "Instruction files"),
            ("foundation", "Foundation layer"),
            ("intelligence", "Intelligence layer"),
            ("workflows", "Workflows layer"),
            ("config", "Config layer"),
            ("extensions", "Extensions layer"),
            ("setup", "Setup system"),
            # Legacy compatibility
            ("Roman Dependencies", "Legacy Roman Dependencies (compatibility)"),
        ]
        
        for dir_path, description in required_dirs:
            if not (self.repo_root / dir_path).exists():
                issues.append(f"Missing {description} directory: {dir_path}")
                
        # Check for critical Roman Dependencies components (in intelligence layer)
        roman_components = [
            ("foundation_layer", "Foundation layer"),
            ("executive_layer", "Executive layer"),
            ("integration_layer", "Integration layer"),
            ("framework", "Framework documentation")
        ]
        
        # Check intelligence layer Roman Dependencies first
        roman_root = self.repo_root / "intelligence" / "roman-core"
        if roman_root.exists():
            for component, description in roman_components:
                if not (roman_root / component).exists():
                    issues.append(f"Missing Roman {description}: intelligence/roman-core/{component}")
        
        # Check legacy Roman Dependencies for backward compatibility  
        legacy_roman_root = self.repo_root / "Roman Dependencies"
        if legacy_roman_root.exists() and not roman_root.exists():
            for component, description in roman_components:
                if not (legacy_roman_root / component).exists():
                    issues.append(f"Missing Roman {description}: Roman Dependencies/{component}")
                    
        # Check layered architecture components
        layered_components = [
            ("foundation/bmad-core", "BMAD core configuration"),
            ("intelligence/roman-core", "Roman Dependencies"),
            ("workflows/tool-catalog.yaml", "Tool catalog"),
            ("config/claude", "Claude configuration"),
            ("config/mcp-servers", "MCP server configuration")
        ]
        
        for component, description in layered_components:
            if not (self.repo_root / component).exists():
                issues.append(f"Missing layered architecture {description}: {component}")
                    
        return len(issues) == 0, issues
        
    def generate_path_report(self) -> str:
        """
        Generate comprehensive path detection report
        
        Returns:
            str: Formatted report
        """
        all_paths = self.detect_all_paths()
        is_valid, issues = self.validate_repository_structure()
        
        report = []
        report.append("=" * 60)
        report.append("UNIVERSAL PROJECT FOUNDATION - PATH DETECTION REPORT")
        report.append("=" * 60)
        
        # Basic info
        report.append(f"Repository: {all_paths['repo_name']}")
        report.append(f"Location: {all_paths['repo_root']}")
        report.append(f"Platform: {all_paths['platform']}")
        report.append("")
        
        # Structure validation
        report.append("Structure Validation:")
        if is_valid:
            report.append("✅ Repository structure is valid")
        else:
            report.append("❌ Repository structure issues found:")
            for issue in issues:
                report.append(f"  - {issue}")
        report.append("")
        
        # Key paths
        report.append("Key Paths:")
        key_paths = [
            ("Claude System", all_paths['claude_dir']),
            ("Commands", all_paths['commands_dir']),
            ("Instructions", all_paths['instructions_dir']),
            ("Roman Dependencies", all_paths['roman_dependencies']),
            ("Logs", all_paths['logs_dir']),
            ("Setup", all_paths['setup_dir'])
        ]
        
        for name, path in key_paths:
            exists = "✅" if Path(path).exists() else "❌"
            report.append(f"  {exists} {name}: {path}")
            
        report.append("")
        report.append("=" * 60)
        
        return "\n".join(report)


# Testing and utility functions
def test_path_detector():
    """Test path detector functionality"""
    print("Testing Universal Project Foundation Path Detector...")
    print("=" * 60)
    
    detector = PathDetector()
    
    # Test basic detection
    print("1. Basic Path Detection:")
    paths = detector.detect_all_paths()
    print(f"   Repository: {paths['repo_name']}")
    print(f"   Root: {paths['repo_root']}")
    print(f"   Platform: {paths['platform']}")
    
    # Test structure validation
    print("\n2. Structure Validation:")
    is_valid, issues = detector.validate_repository_structure()
    print(f"   Valid: {'✅' if is_valid else '❌'}")
    if issues:
        for issue in issues[:3]:  # Show first 3 issues
            print(f"   - {issue}")
    
    # Test environment paths
    print("\n3. Environment Paths:")
    env_paths = detector.get_environment_paths()
    key_env_vars = ["AAI_BASE_PATH", "AAI_BRAIN_PATH", "AAI_MODULES_PATH"]
    for var in key_env_vars:
        print(f"   {var}: {env_paths.get(var, 'Not found')}")
    
    # Generate full report
    print("\n4. Full Report:")
    report = detector.generate_path_report()
    print(report)
    
    return detector


if __name__ == "__main__":
    test_detector = test_path_detector()