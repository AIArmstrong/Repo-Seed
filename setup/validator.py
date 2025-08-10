#!/usr/bin/env python3
"""
Universal Project Foundation - System Validator
Validates that all systems work correctly after setup

This module provides comprehensive validation of the Universal Project Foundation
to ensure everything is working properly after cloning and setup.

Author: Universal Project Foundation  
Version: 1.0
"""

import os
import sys
import importlib.util
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any
import json


class SystemValidator:
    """
    System validator for Universal Project Foundation
    
    Validates all components work correctly after setup:
    - File structure and permissions
    - Environment configuration
    - Roman Dependencies integration
    - Command system functionality
    """
    
    def __init__(self, repo_root: Path):
        """
        Initialize system validator
        
        Args:
            repo_root: Repository root directory
        """
        self.repo_root = Path(repo_root).resolve()
        self.validation_results = {}
        
    def validate_complete_system(self) -> Dict[str, Any]:
        """
        Run complete system validation
        
        Returns:
            Dict: Comprehensive validation results
        """
        results = {
            "all_passed": True,
            "tests": {},
            "summary": {}
        }
        
        # Define validation tests
        tests = [
            ("file_structure", self._validate_file_structure),
            ("permissions", self._validate_permissions),
            ("environment", self._validate_environment),
            ("roman_dependencies", self._validate_roman_dependencies), 
            ("command_system", self._validate_command_system),
            ("python_imports", self._validate_python_imports),
            ("configuration", self._validate_configuration)
        ]
        
        # Run each test
        for test_name, test_function in tests:
            try:
                test_result = test_function()
                results["tests"][test_name] = test_result
                
                if not test_result["passed"]:
                    results["all_passed"] = False
                    
            except Exception as e:
                results["tests"][test_name] = {
                    "passed": False,
                    "message": f"Test failed with exception: {e}",
                    "details": []
                }
                results["all_passed"] = False
                
        # Generate summary
        results["summary"] = self._generate_validation_summary(results["tests"])
        
        return results
        
    def _validate_file_structure(self) -> Dict[str, Any]:
        """Validate repository file structure"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        # Required files
        required_files = [
            "CLAUDE.md",
            "README.md", 
            "STRUCTURE.md",
            ".env"
        ]
        
        for file_name in required_files:
            file_path = self.repo_root / file_name
            if not file_path.exists():
                issues.append(f"Missing required file: {file_name}")
            else:
                result["details"].append(f"✅ Found required file: {file_name}")
                
        # Required directories
        required_dirs = [
            ".claude",
            ".claude/commands",
            ".claude/instructions", 
            ".claude/agents",
            "Roman Dependencies",
            "Roman Dependencies/foundation_layer",
            "Roman Dependencies/executive_layer",
            "Roman Dependencies/integration_layer",
            "setup",
            "logs"
        ]
        
        for dir_name in required_dirs:
            dir_path = self.repo_root / dir_name
            if not dir_path.exists():
                issues.append(f"Missing required directory: {dir_name}")
            else:
                result["details"].append(f"✅ Found required directory: {dir_name}")
                
        # Check for command files
        commands_dir = self.repo_root / ".claude" / "commands"
        if commands_dir.exists():
            command_files = list(commands_dir.glob("*.md"))
            if len(command_files) == 0:
                issues.append("No command files found in .claude/commands/")
            else:
                result["details"].append(f"✅ Found {len(command_files)} command files")
                
        # Check for instruction files  
        instructions_dir = self.repo_root / ".claude" / "instructions"
        if instructions_dir.exists():
            instruction_files = list(instructions_dir.glob("*.md"))
            if len(instruction_files) == 0:
                issues.append("No instruction files found in .claude/instructions/")
            else:
                result["details"].append(f"✅ Found {len(instruction_files)} instruction files")
                
        if issues:
            result["passed"] = False
            result["message"] = f"File structure validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "File structure validation passed"
            
        return result
        
    def _validate_permissions(self) -> Dict[str, Any]:
        """Validate file and directory permissions"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        # Check write permissions for key directories
        write_dirs = [
            "logs",
            "cache", 
            "temp"
        ]
        
        for dir_name in write_dirs:
            dir_path = self.repo_root / dir_name
            if dir_path.exists():
                if not os.access(dir_path, os.W_OK):
                    issues.append(f"No write permission for directory: {dir_name}")
                else:
                    result["details"].append(f"✅ Write permission OK: {dir_name}")
            else:
                # Try to create the directory
                try:
                    dir_path.mkdir(parents=True, exist_ok=True)
                    result["details"].append(f"✅ Created directory: {dir_name}")
                except PermissionError:
                    issues.append(f"Cannot create directory (permission denied): {dir_name}")
                    
        # Check read permissions for key files
        read_files = [
            "CLAUDE.md",
            ".env"
        ]
        
        for file_name in read_files:
            file_path = self.repo_root / file_name
            if file_path.exists():
                if not os.access(file_path, os.R_OK):
                    issues.append(f"No read permission for file: {file_name}")
                else:
                    result["details"].append(f"✅ Read permission OK: {file_name}")
                    
        if issues:
            result["passed"] = False
            result["message"] = f"Permission validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Permission validation passed"
            
        return result
        
    def _validate_environment(self) -> Dict[str, Any]:
        """Validate environment configuration"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        # Check .env file exists
        env_file = self.repo_root / ".env"
        if not env_file.exists():
            issues.append(".env file not found")
            result["passed"] = False
            result["message"] = "Environment validation failed: .env file missing"
            return result
            
        # Load and validate environment variables
        env_vars = self._load_env_file(env_file)
        
        # Required environment variables
        required_vars = [
            "AAI_BASE_PATH",
            "AAI_BRAIN_PATH",
            "AAI_MODULES_PATH",
            "AAI_INSTRUCTIONS_PATH",
            "AAI_LOGS_PATH"
        ]
        
        for var in required_vars:
            if var not in env_vars:
                issues.append(f"Missing environment variable: {var}")
            else:
                # Validate path exists or can be created
                path_value = env_vars[var]
                if path_value:
                    path_obj = Path(path_value)
                    if path_obj.exists():
                        result["details"].append(f"✅ Environment path exists: {var} = {path_value}")
                    elif path_obj.parent.exists():
                        result["details"].append(f"✅ Environment path parent exists: {var} = {path_value}")
                    else:
                        issues.append(f"Environment path not accessible: {var} = {path_value}")
                        
        # Validate path consistency
        base_path = env_vars.get("AAI_BASE_PATH", "")
        if base_path != str(self.repo_root):
            issues.append(f"AAI_BASE_PATH mismatch: expected {self.repo_root}, got {base_path}")
            
        if issues:
            result["passed"] = False
            result["message"] = f"Environment validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Environment validation passed"
            
        return result
        
    def _validate_roman_dependencies(self) -> Dict[str, Any]:
        """Validate Roman Dependencies integration"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        roman_root = self.repo_root / "Roman Dependencies"
        if not roman_root.exists():
            result["passed"] = False
            result["message"] = "Roman Dependencies directory not found"
            return result
            
        # Check key Roman modules
        key_modules = [
            "foundation_layer/roman_config.py",
            "foundation_layer/legacy_roman_modules/roman_command_dispatcher.py",
            "integration_layer/claude_roman_integration.py",
            "executive_layer/roman_command_executor.py"
        ]
        
        for module_path in key_modules:
            full_path = roman_root / module_path
            if not full_path.exists():
                issues.append(f"Missing Roman module: {module_path}")
            else:
                result["details"].append(f"✅ Found Roman module: {module_path}")
                
        # Test importing key Roman modules
        try:
            # Add Roman modules to path temporarily
            sys.path.insert(0, str(roman_root / "foundation_layer"))
            
            # Test importing roman_config
            spec = importlib.util.spec_from_file_location(
                "roman_config", 
                roman_root / "foundation_layer" / "roman_config.py"
            )
            if spec and spec.loader:
                roman_config = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(roman_config)
                result["details"].append("✅ Successfully imported roman_config")
            else:
                issues.append("Could not load roman_config module")
                
        except Exception as e:
            issues.append(f"Roman module import failed: {e}")
        finally:
            # Clean up sys.path
            if str(roman_root / "foundation_layer") in sys.path:
                sys.path.remove(str(roman_root / "foundation_layer"))
                
        if issues:
            result["passed"] = False
            result["message"] = f"Roman Dependencies validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Roman Dependencies validation passed"
            
        return result
        
    def _validate_command_system(self) -> Dict[str, Any]:
        """Validate command system functionality"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        commands_dir = self.repo_root / ".claude" / "commands"
        instructions_dir = self.repo_root / ".claude" / "instructions"
        
        if not commands_dir.exists():
            issues.append("Commands directory not found")
        else:
            command_files = list(commands_dir.glob("*.md"))
            result["details"].append(f"✅ Found {len(command_files)} command files")
            
            # Check each command has corresponding instruction
            for cmd_file in command_files:
                cmd_name = cmd_file.stem
                instruction_file = instructions_dir / f"{cmd_name}.md"
                
                if instruction_file.exists():
                    result["details"].append(f"✅ Command {cmd_name} has instruction file")
                else:
                    issues.append(f"Command {cmd_name} missing instruction file")
                    
                # Parse command file frontmatter
                try:
                    with open(cmd_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    if content.startswith('---'):
                        # Check for instruction reference
                        if 'instruction:' in content.split('---')[1]:
                            result["details"].append(f"✅ Command {cmd_name} has instruction reference")
                        else:
                            issues.append(f"Command {cmd_name} missing instruction reference")
                            
                except Exception as e:
                    issues.append(f"Could not parse command file {cmd_name}: {e}")
                    
        if not instructions_dir.exists():
            issues.append("Instructions directory not found")
        else:
            instruction_files = list(instructions_dir.glob("*.md"))
            result["details"].append(f"✅ Found {len(instruction_files)} instruction files")
            
        if issues:
            result["passed"] = False
            result["message"] = f"Command system validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Command system validation passed"
            
        return result
        
    def _validate_python_imports(self) -> Dict[str, Any]:
        """Validate Python module imports"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        # Test importing setup modules
        setup_modules = [
            "path_detector",
            "environment_generator", 
            "roman_configurator"
        ]
        
        setup_dir = self.repo_root / "setup"
        for module_name in setup_modules:
            try:
                spec = importlib.util.spec_from_file_location(
                    module_name,
                    setup_dir / f"{module_name}.py"
                )
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    result["details"].append(f"✅ Successfully imported {module_name}")
                else:
                    issues.append(f"Could not load {module_name} module")
                    
            except Exception as e:
                issues.append(f"Import failed for {module_name}: {e}")
                
        if issues:
            result["passed"] = False
            result["message"] = f"Python import validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Python import validation passed"
            
        return result
        
    def _validate_configuration(self) -> Dict[str, Any]:
        """Validate overall system configuration"""
        result = {"passed": True, "message": "", "details": []}
        issues = []
        
        # Check configuration consistency
        env_file = self.repo_root / ".env"
        if env_file.exists():
            env_vars = self._load_env_file(env_file)
            
            # Validate paths are consistent
            expected_base = str(self.repo_root)
            actual_base = env_vars.get("AAI_BASE_PATH", "")
            
            if actual_base != expected_base:
                issues.append(f"Base path mismatch: expected {expected_base}, got {actual_base}")
            else:
                result["details"].append("✅ Base path configuration is consistent")
                
            # Check derived paths
            expected_paths = {
                "AAI_BRAIN_PATH": f"{expected_base}/.claude",
                "AAI_MODULES_PATH": f"{expected_base}/Roman Dependencies/foundation_layer",
                "AAI_INSTRUCTIONS_PATH": f"{expected_base}/.claude/instructions",
                "AAI_LOGS_PATH": f"{expected_base}/logs"
            }
            
            for var, expected_path in expected_paths.items():
                actual_path = env_vars.get(var, "")
                if actual_path != expected_path:
                    issues.append(f"Path mismatch for {var}: expected {expected_path}, got {actual_path}")
                else:
                    result["details"].append(f"✅ {var} configuration is correct")
                    
        else:
            issues.append("Environment file not found for configuration validation")
            
        if issues:
            result["passed"] = False
            result["message"] = f"Configuration validation failed: {len(issues)} issues found"
            result["details"].extend([f"❌ {issue}" for issue in issues])
        else:
            result["message"] = "Configuration validation passed"
            
        return result
        
    def _load_env_file(self, env_file: Path) -> Dict[str, str]:
        """Load environment variables from .env file"""
        env_vars = {}
        
        try:
            with open(env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        env_vars[key.strip()] = value.strip()
        except Exception:
            pass
            
        return env_vars
        
    def _generate_validation_summary(self, test_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate validation summary"""
        total_tests = len(test_results)
        passed_tests = sum(1 for result in test_results.values() if result["passed"])
        failed_tests = total_tests - passed_tests
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": (passed_tests / total_tests * 100) if total_tests > 0 else 0
        }
        
    def create_validation_report(self, validation_results: Dict[str, Any]) -> str:
        """
        Create comprehensive validation report
        
        Args:
            validation_results: Results from validate_complete_system
            
        Returns:
            str: Formatted validation report
        """
        lines = []
        lines.append("=" * 60)
        lines.append("UNIVERSAL PROJECT FOUNDATION - SYSTEM VALIDATION REPORT")
        lines.append("=" * 60)
        
        # Overall status
        overall_status = "✅ PASSED" if validation_results["all_passed"] else "❌ FAILED"
        lines.append(f"Overall Status: {overall_status}")
        lines.append("")
        
        # Summary
        summary = validation_results["summary"]
        lines.append("Summary:")
        lines.append(f"  Total Tests: {summary['total_tests']}")
        lines.append(f"  Passed: {summary['passed_tests']}")
        lines.append(f"  Failed: {summary['failed_tests']}")
        lines.append(f"  Success Rate: {summary['success_rate']:.1f}%")
        lines.append("")
        
        # Detailed test results
        lines.append("Detailed Test Results:")
        for test_name, result in validation_results["tests"].items():
            status = "✅ PASSED" if result["passed"] else "❌ FAILED"
            lines.append(f"  {test_name}: {status}")
            lines.append(f"    {result['message']}")
            
            # Show first few details
            if result.get("details"):
                for detail in result["details"][:3]:
                    lines.append(f"    {detail}")
                if len(result["details"]) > 3:
                    lines.append(f"    ... and {len(result['details']) - 3} more details")
                    
        lines.append("")
        
        # Recommendations
        if not validation_results["all_passed"]:
            lines.append("Recommendations:")
            lines.append("  1. Review failed tests above")
            lines.append("  2. Check file permissions and directory structure")
            lines.append("  3. Verify environment configuration")
            lines.append("  4. Re-run setup if necessary: python setup/initialize.py --force-rebuild")
        else:
            lines.append("🎉 All tests passed! Your Universal Project Foundation is ready to use.")
            
        lines.append("=" * 60)
        
        return "\n".join(lines)


# Testing function
def test_system_validator():
    """Test system validator functionality"""
    print("Testing Universal Project Foundation System Validator...")
    print("=" * 60)
    
    # Create validator
    repo_root = Path(__file__).parent.parent
    validator = SystemValidator(repo_root)
    
    print(f"Repository Root: {repo_root}")
    
    # Run validation
    print("\nRunning system validation...")
    results = validator.validate_complete_system()
    
    # Create report
    report = validator.create_validation_report(results)
    print(report)
    
    return validator, results


if __name__ == "__main__":
    test_validator, test_results = test_system_validator()