#!/usr/bin/env python3
"""
Universal Project Foundation - Roman Dependencies Configurator
Automatically updates Roman Dependencies paths for clone adaptability

This module updates all Roman Dependencies Python files and configuration
files with correct paths for any cloned repository location.

Author: Universal Project Foundation
Version: 1.0
"""

import os
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any


class RomanConfigurator:
    """
    Roman Dependencies path configurator for Universal Project Foundation
    
    Automatically updates all Roman Dependencies components with correct
    paths after repository cloning or relocation.
    """
    
    def __init__(self, repo_root: Path):
        """
        Initialize Roman configurator (v2.0 layered architecture aware)
        
        Args:
            repo_root: Repository root directory
        """
        self.repo_root = Path(repo_root).resolve()
        # Check for layered architecture first, fallback to legacy
        self.roman_root = self.repo_root / "intelligence" / "roman-core"
        self.legacy_roman_root = self.repo_root / "Roman Dependencies"
        
        # Use intelligence layer if it exists, otherwise legacy
        if not self.roman_root.exists() and self.legacy_roman_root.exists():
            self.roman_root = self.legacy_roman_root
            
        self.update_results = {"files_updated": 0, "changes": []}
        
    def update_all_paths(self, new_base_path: str) -> Dict[str, Any]:
        """
        Update all Roman Dependencies paths to new base path
        
        Args:
            new_base_path: New repository base path
            
        Returns:
            Dict: Update results summary
        """
        results = {
            "files_updated": 0,
            "changes": [],
            "errors": []
        }
        
        try:
            # Update Python files
            python_results = self._update_python_files(new_base_path)
            results["files_updated"] += python_results["files_updated"]
            results["changes"].extend(python_results["changes"])
            
            # Update framework documentation
            framework_results = self._update_framework_files(new_base_path)
            results["files_updated"] += framework_results["files_updated"]  
            results["changes"].extend(framework_results["changes"])
            
            # Update configuration files
            config_results = self._update_config_files(new_base_path)
            results["files_updated"] += config_results["files_updated"]
            results["changes"].extend(config_results["changes"])
            
        except Exception as e:
            results["errors"].append(f"Configuration update failed: {e}")
            
        return results
        
    def _update_python_files(self, new_base_path: str) -> Dict[str, Any]:
        """Update Python files in Roman Dependencies"""
        results = {"files_updated": 0, "changes": []}
        
        # Find all Python files in Roman Dependencies
        python_files = []
        if self.roman_root.exists():
            python_files = list(self.roman_root.rglob("*.py"))
            
        for py_file in python_files:
            try:
                changes = self._update_single_python_file(py_file, new_base_path)
                if changes:
                    results["files_updated"] += 1
                    results["changes"].extend(changes)
            except Exception as e:
                results["changes"].append({
                    "file": str(py_file),
                    "error": f"Failed to update: {e}"
                })
                
        return results
        
    def _update_single_python_file(self, file_path: Path, new_base_path: str) -> List[Dict[str, str]]:
        """Update a single Python file with new paths"""
        changes = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            
            # Path replacement patterns
            replacements = self._get_path_replacements(new_base_path)
            
            # Apply replacements
            for old_pattern, new_path in replacements.items():
                if old_pattern in content:
                    content = content.replace(old_pattern, new_path)
                    changes.append({
                        "file": str(file_path.relative_to(self.repo_root)),
                        "change": f"Updated path: {old_pattern} → {new_path}"
                    })
                    
            # Regex-based replacements for more complex patterns
            regex_replacements = self._get_regex_replacements(new_base_path)
            
            for pattern, replacement in regex_replacements.items():
                matches = re.findall(pattern, content)
                if matches:
                    content = re.sub(pattern, replacement, content)
                    changes.append({
                        "file": str(file_path.relative_to(self.repo_root)),
                        "change": f"Updated regex pattern: {pattern} → {replacement}"
                    })
                    
            # Write updated content if changes were made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                    
        except Exception as e:
            changes.append({
                "file": str(file_path.relative_to(self.repo_root)),
                "error": f"Update failed: {e}"
            })
            
        return changes
        
    def _get_path_replacements(self, new_base_path: str) -> Dict[str, str]:
        """Get path replacement mappings (v2.0 layered architecture)"""
        return {
            # AAI path replacements
            "/mnt/c/Users/Brandon/AAI": new_base_path,
            "C:/Users/Brandon/AAI": new_base_path,
            "/mnt/c/Users/Brandon/SeedTest/Repo-Seed": new_base_path,
            
            # Specific subdirectory replacements (v2.0 layered architecture)
            "/mnt/c/Users/Brandon/AAI/brain": f"{new_base_path}/.claude",
            "/mnt/c/Users/Brandon/AAI/brain/logs": f"{new_base_path}/logs", 
            "/mnt/c/Users/Brandon/AAI/brain/modules": f"{new_base_path}/intelligence/roman-core/foundation_layer",
            "/mnt/c/Users/Brandon/AAI/brain/instructions": f"{new_base_path}/.claude/instructions",
            "/mnt/c/Users/Brandon/AAI/.claude/commands": f"{new_base_path}/.claude/commands",
            "/mnt/c/Users/Brandon/AAI/dashboards": f"{new_base_path}/dashboards",
            "/mnt/c/Users/Brandon/AAI/ottomator-agents": f"{new_base_path}/.claude/agents",
            
            # AI-Intelligence path replacements (v2.0 layered architecture)
            "AI-Intelligence/brain/instructions": ".claude/instructions",
            "AI-Intelligence/brain/modules": "intelligence/roman-core/foundation_layer",
            "AI-Intelligence/brain/standards": "standards",
            "AI-Intelligence/brain/workflows": ".claude/instructions",
            
            # Legacy path replacements (backward compatibility)
            "/AI-Intelligence/brain/logs": f"{new_base_path}/logs",
            "/AI-Intelligence/brain/cache": f"{new_base_path}/cache",
            "Roman Dependencies/foundation_layer": f"{new_base_path}/intelligence/roman-core/foundation_layer",
            "Roman Dependencies/executive_layer": f"{new_base_path}/intelligence/roman-core/executive_layer",
            "Roman Dependencies/integration_layer": f"{new_base_path}/intelligence/roman-core/integration_layer",
            
            # Layered architecture specific replacements
            "/foundation/bmad-core": f"{new_base_path}/foundation/bmad-core",
            "/intelligence/roman-core": f"{new_base_path}/intelligence/roman-core",
            "/workflows/tool-catalog.yaml": f"{new_base_path}/workflows/tool-catalog.yaml",
            "/config/claude": f"{new_base_path}/config/claude",
            "/config/mcp-servers": f"{new_base_path}/config/mcp-servers"
        }
        
    def _get_regex_replacements(self, new_base_path: str) -> Dict[str, str]:
        """Get regex-based replacement patterns (v2.0 layered architecture)"""
        return {
            # sys.path.append patterns (v2.0 intelligence layer)
            r"sys\.path\.append\(['\"]\/mnt\/c\/Users\/Brandon\/AAI[^'\"]*['\"]\)": 
                f"sys.path.append('{new_base_path}/intelligence/roman-core/foundation_layer')",
                
            # Legacy sys.path.append patterns
            r"sys\.path\.append\([^)]*Roman Dependencies\/foundation_layer[^)]*\)": 
                f"sys.path.append('{new_base_path}/intelligence/roman-core/foundation_layer')",
                
            # Log file path patterns  
            r"Path\(['\"]\/mnt\/c\/Users\/Brandon\/AAI\/brain\/logs\/[^'\"]*['\"]\)":
                f"Path('{new_base_path}/logs/' + filename)",
                
            # Windows path patterns
            r"['\"]C:\/Users\/Brandon\/AAI[^'\"]*['\"]":
                f"'{new_base_path}'",
                
            # Environment variable defaults
            r"os\.getenv\(['\"]AAI_BASE_PATH['\"]\s*,\s*['\"]\/mnt\/c\/Users\/Brandon\/AAI['\"]\)":
                f"os.getenv('AAI_BASE_PATH', '{new_base_path}')",
                
            # Roman Dependencies module path patterns
            r"['\"]Roman Dependencies\/foundation_layer['\"]":
                f"'{new_base_path}/intelligence/roman-core/foundation_layer'",
                
            # BMAD core path patterns
            r"['\"]\.bmad-core['\"]":
                f"'{new_base_path}/foundation/bmad-core'"
        }
        
    def _update_framework_files(self, new_base_path: str) -> Dict[str, Any]:
        """Update framework documentation files"""
        results = {"files_updated": 0, "changes": []}
        
        # Find framework files
        framework_files = []
        framework_dir = self.roman_root / "framework"
        if framework_dir.exists():
            framework_files = list(framework_dir.glob("*.md"))
            
        for md_file in framework_files:
            try:
                changes = self._update_markdown_file(md_file, new_base_path)
                if changes:
                    results["files_updated"] += 1
                    results["changes"].extend(changes)
            except Exception as e:
                results["changes"].append({
                    "file": str(md_file),
                    "error": f"Failed to update: {e}"
                })
                
        return results
        
    def _update_markdown_file(self, file_path: Path, new_base_path: str) -> List[Dict[str, str]]:
        """Update markdown file with new paths"""
        changes = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            
            # Markdown-specific replacements
            md_replacements = {
                # Instruction references
                'instruction: "AI-Intelligence/brain/instructions/': 'instruction: ".claude/instructions/',
                'instruction: "/.claude/instructions/': 'instruction: ".claude/instructions/',
                
                # Path references in documentation
                '/mnt/c/Users/Brandon/AAI/': f'{new_base_path}/',
                'AI-Intelligence/brain/instructions': '.claude/instructions',
                'AI-Intelligence/brain/standards': 'standards',
                'AI-Intelligence/brain/workflows': '.claude/instructions',
                
                # Framework location references  
                '`AI-Intelligence/brain/instructions/': '`.claude/instructions/',
                'Location: `/AI-Intelligence/brain/instructions/': 'Location: `.claude/instructions/',
                'location="/AI-Intelligence/brain/': f'location="{new_base_path}/.claude/',
                'location="/mnt/c/Users/Brandon/AAI/': f'location="{new_base_path}/'
            }
            
            for old_path, new_path in md_replacements.items():
                if old_path in content:
                    content = content.replace(old_path, new_path)
                    changes.append({
                        "file": str(file_path.relative_to(self.repo_root)),
                        "change": f"Updated documentation path: {old_path} → {new_path}"
                    })
                    
            # Write updated content
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                    
        except Exception as e:
            changes.append({
                "file": str(file_path.relative_to(self.repo_root)),
                "error": f"Update failed: {e}"
            })
            
        return changes
        
    def _update_config_files(self, new_base_path: str) -> Dict[str, Any]:
        """Update configuration files (YAML, JSON, etc.)"""
        results = {"files_updated": 0, "changes": []}
        
        # Find configuration files
        config_patterns = ["*.yaml", "*.yml", "*.json"]
        config_files = []
        
        if self.roman_root.exists():
            for pattern in config_patterns:
                config_files.extend(self.roman_root.rglob(pattern))
                
        for config_file in config_files:
            try:
                changes = self._update_config_file(config_file, new_base_path)
                if changes:
                    results["files_updated"] += 1
                    results["changes"].extend(changes)
            except Exception as e:
                results["changes"].append({
                    "file": str(config_file),
                    "error": f"Failed to update: {e}"
                })
                
        return results
        
    def _update_config_file(self, file_path: Path, new_base_path: str) -> List[Dict[str, str]]:
        """Update configuration file with new paths"""
        changes = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            
            # Configuration-specific replacements
            config_replacements = self._get_path_replacements(new_base_path)
            
            for old_path, new_path in config_replacements.items():
                if old_path in content:
                    content = content.replace(old_path, new_path)
                    changes.append({
                        "file": str(file_path.relative_to(self.repo_root)),
                        "change": f"Updated config path: {old_path} → {new_path}"
                    })
                    
            # Write updated content
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                    
        except Exception as e:
            changes.append({
                "file": str(file_path.relative_to(self.repo_root)),
                "error": f"Update failed: {e}"
            })
            
        return changes
        
    def validate_roman_setup(self, base_path: str) -> Tuple[bool, List[str]]:
        """
        Validate Roman Dependencies setup after configuration
        
        Args:
            base_path: Repository base path
            
        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_issues)
        """
        issues = []
        
        # Check Roman Dependencies structure
        if not self.roman_root.exists():
            issues.append("Roman Dependencies directory not found")
            return False, issues
            
        # Required Roman directories
        required_dirs = [
            "foundation_layer",
            "executive_layer", 
            "integration_layer",
            "framework"
        ]
        
        for dir_name in required_dirs:
            dir_path = self.roman_root / dir_name
            if not dir_path.exists():
                issues.append(f"Missing Roman Dependencies directory: {dir_name}")
                
        # Check key Python files exist and are accessible
        key_files = [
            "foundation_layer/roman_config.py",
            "foundation_layer/legacy_roman_modules/roman_command_dispatcher.py",
            "integration_layer/claude_roman_integration.py",
            "executive_layer/roman_command_executor.py"
        ]
        
        for file_path in key_files:
            full_path = self.roman_root / file_path
            if not full_path.exists():
                issues.append(f"Missing key Roman file: {file_path}")
                
        # Validate no old paths remain in key files
        if not issues:  # Only check if files exist
            old_path_issues = self._check_for_old_paths()
            issues.extend(old_path_issues)
            
        return len(issues) == 0, issues
        
    def _check_for_old_paths(self) -> List[str]:
        """Check for remaining old paths in Roman files"""
        issues = []
        
        # Patterns to check for
        old_patterns = [
            "/mnt/c/Users/Brandon/AAI",
            "C:/Users/Brandon/AAI", 
            "AI-Intelligence/brain/instructions",
            "/AI-Intelligence/brain/"
        ]
        
        # Check key Python files
        key_files = [
            self.roman_root / "foundation_layer" / "roman_config.py",
            self.roman_root / "foundation_layer" / "legacy_roman_modules" / "roman_command_dispatcher.py",
            self.roman_root / "integration_layer" / "claude_roman_integration.py"
        ]
        
        for file_path in key_files:
            if file_path.exists():
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    for pattern in old_patterns:
                        if pattern in content:
                            issues.append(f"Old path found in {file_path.name}: {pattern}")
                            
                except Exception as e:
                    issues.append(f"Could not check {file_path.name}: {e}")
                    
        return issues
        
    def create_update_report(self, update_results: Dict[str, Any]) -> str:
        """
        Create Roman Dependencies update report
        
        Args:
            update_results: Results from update_all_paths
            
        Returns:
            str: Formatted update report
        """
        lines = []
        lines.append("=" * 60)
        lines.append("ROMAN DEPENDENCIES - CONFIGURATION UPDATE REPORT")
        lines.append("=" * 60)
        
        # Summary
        lines.append(f"Files Updated: {update_results['files_updated']}")
        lines.append(f"Total Changes: {len(update_results['changes'])}")
        lines.append(f"Errors: {len(update_results.get('errors', []))}")
        lines.append("")
        
        # Show changes
        if update_results['changes']:
            lines.append("Changes Made:")
            for change in update_results['changes'][:10]:  # Show first 10
                if 'error' in change:
                    lines.append(f"  ❌ {change['file']}: {change['error']}")
                else:
                    lines.append(f"  ✅ {change['file']}: {change['change']}")
                    
            if len(update_results['changes']) > 10:
                lines.append(f"  ... and {len(update_results['changes']) - 10} more changes")
        else:
            lines.append("No changes were needed.")
            
        lines.append("")
        
        # Show errors if any
        if update_results.get('errors'):
            lines.append("Errors Encountered:")
            for error in update_results['errors']:
                lines.append(f"  ❌ {error}")
            lines.append("")
            
        # Validation
        is_valid, issues = self.validate_roman_setup(str(self.repo_root))
        lines.append(f"Validation Status: {'✅ PASSED' if is_valid else '❌ ISSUES FOUND'}")
        
        if issues:
            lines.append("Validation Issues:")
            for issue in issues[:5]:
                lines.append(f"  - {issue}")
                
        lines.append("=" * 60)
        
        return "\n".join(lines)


# Testing function
def test_roman_configurator():
    """Test Roman configurator functionality"""
    print("Testing Universal Project Foundation Roman Configurator...")
    print("=" * 60)
    
    # Create configurator
    repo_root = Path(__file__).parent.parent
    configurator = RomanConfigurator(repo_root)
    
    print(f"1. Repository Root: {repo_root}")
    print(f"   Roman Dependencies: {configurator.roman_root}")
    print(f"   Exists: {'✅' if configurator.roman_root.exists() else '❌'}")
    
    # Test validation before update
    print("\n2. Pre-update Validation:")
    is_valid, issues = configurator.validate_roman_setup(str(repo_root))
    print(f"   Valid: {'✅' if is_valid else '❌'}")
    if issues:
        for issue in issues[:3]:
            print(f"   - {issue}")
            
    # Test dry-run update (would be actual update in real use)
    print("\n3. Configuration Update Test:")
    print("   (This would update all Roman Dependencies files)")
    print(f"   Target base path: {repo_root}")
    
    # Test path replacements
    replacements = configurator._get_path_replacements(str(repo_root))
    print(f"\n4. Path Replacements ({len(replacements)} patterns):")
    for old_path, new_path in list(replacements.items())[:3]:
        print(f"   {old_path} → {new_path}")
        
    return configurator


if __name__ == "__main__":
    test_configurator = test_roman_configurator()