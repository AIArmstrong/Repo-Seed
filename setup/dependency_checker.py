#!/usr/bin/env python3
"""
Universal Project Foundation - Dependency Checker
Validates all required dependencies and tools are available

This module checks for all dependencies needed for the Universal Project
Foundation to function properly after cloning.

Author: Universal Project Foundation
Version: 1.0
"""

import os
import sys
import subprocess
import importlib.util
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any


class DependencyChecker:
    """
    Dependency checker for Universal Project Foundation
    
    Validates all required Python modules, system tools, and
    environment dependencies are available and working.
    """
    
    def __init__(self, repo_root: Path):
        """
        Initialize dependency checker
        
        Args:
            repo_root: Repository root directory
        """
        self.repo_root = Path(repo_root).resolve()
        
    def check_all_dependencies(self) -> Dict[str, Any]:
        """
        Check all dependencies required for Universal Project Foundation
        
        Returns:
            Dict: Comprehensive dependency check results
        """
        results = {
            "all_passed": True,
            "checks": {},
            "summary": {}
        }
        
        # Define dependency checks
        checks = [
            ("python_version", self._check_python_version),
            ("required_modules", self._check_required_modules),
            ("system_tools", self._check_system_tools),
            ("file_permissions", self._check_file_permissions),
            ("environment_tools", self._check_environment_tools),
            ("optional_tools", self._check_optional_tools)
        ]
        
        # Run each check
        for check_name, check_function in checks:
            try:
                check_result = check_function()
                results["checks"][check_name] = check_result
                
                if not check_result["passed"]:
                    results["all_passed"] = False
                    
            except Exception as e:
                results["checks"][check_name] = {
                    "passed": False,
                    "message": f"Check failed with exception: {e}",
                    "details": [],
                    "requirements": []
                }
                results["all_passed"] = False
                
        # Generate summary
        results["summary"] = self._generate_summary(results["checks"])
        
        return results
        
    def _check_python_version(self) -> Dict[str, Any]:
        """Check Python version requirements"""
        result = {
            "passed": True,
            "message": "",
            "details": [],
            "requirements": ["Python 3.8 or higher"]
        }
        
        # Check Python version
        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        
        if version.major == 3 and version.minor >= 8:
            result["message"] = f"Python version check passed: {version_str}"
            result["details"].append(f"✅ Python {version_str} meets requirements (>=3.8)")
        else:
            result["passed"] = False
            result["message"] = f"Python version check failed: {version_str} (requires >=3.8)"
            result["details"].append(f"❌ Python {version_str} is too old (requires >=3.8)")
            
        # Check if virtual environment is recommended
        if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            result["details"].append("⚠️  Not in virtual environment (recommended but not required)")
        else:
            result["details"].append("✅ Running in virtual environment")
            
        return result
        
    def _check_required_modules(self) -> Dict[str, Any]:
        """Check required Python modules"""
        result = {
            "passed": True,
            "message": "",
            "details": [],
            "requirements": []
        }
        
        # Required built-in modules (should always be available)
        builtin_modules = [
            "os", "sys", "pathlib", "json", "logging", 
            "re", "datetime", "typing", "importlib"
        ]
        
        missing_builtin = []
        for module_name in builtin_modules:
            try:
                __import__(module_name)
                result["details"].append(f"✅ Built-in module available: {module_name}")
            except ImportError:
                missing_builtin.append(module_name)
                result["details"].append(f"❌ Missing built-in module: {module_name}")
                
        if missing_builtin:
            result["passed"] = False
            result["message"] = f"Missing {len(missing_builtin)} required built-in modules"
        else:
            result["message"] = "All required built-in modules available"
            
        # Optional but recommended modules
        optional_modules = [
            ("yaml", "PyYAML", "YAML configuration support"),
            ("dotenv", "python-dotenv", "Environment file support"),
            ("requests", "requests", "HTTP requests support")
        ]
        
        for module_name, package_name, description in optional_modules:
            try:
                __import__(module_name)
                result["details"].append(f"✅ Optional module available: {module_name} ({description})")
            except ImportError:
                result["details"].append(f"ℹ️  Optional module not available: {module_name} ({description})")
                result["requirements"].append(f"pip install {package_name}  # {description}")
                
        return result
        
    def _check_system_tools(self) -> Dict[str, Any]:
        """Check required system tools"""
        result = {
            "passed": True,
            "message": "",
            "details": [],
            "requirements": []
        }
        
        # Required system tools
        required_tools = [
            ("python", "Python interpreter"),
            ("git", "Version control system")
        ]
        
        missing_tools = []
        for tool, description in required_tools:
            if self._check_command_available(tool):
                result["details"].append(f"✅ System tool available: {tool} ({description})")
            else:
                missing_tools.append((tool, description))
                result["details"].append(f"❌ Missing system tool: {tool} ({description})")
                
        if missing_tools:
            result["passed"] = False
            result["message"] = f"Missing {len(missing_tools)} required system tools"
            for tool, description in missing_tools:
                result["requirements"].append(f"Install {tool}: {description}")
        else:
            result["message"] = "All required system tools available"
            
        # Optional but useful tools
        optional_tools = [
            ("code", "Visual Studio Code"),
            ("curl", "HTTP client"),
            ("wget", "File downloader"),
            ("zip", "Archive utility"),
            ("unzip", "Archive extractor")
        ]
        
        for tool, description in optional_tools:
            if self._check_command_available(tool):
                result["details"].append(f"✅ Optional tool available: {tool} ({description})")
            else:
                result["details"].append(f"ℹ️  Optional tool not available: {tool} ({description})")
                
        return result
        
    def _check_file_permissions(self) -> Dict[str, Any]:
        """Check file system permissions"""
        result = {
            "passed": True,
            "message": "",
            "details": [],
            "requirements": []
        }
        
        # Check read permission for repository
        if not os.access(self.repo_root, os.R_OK):
            result["passed"] = False
            result["details"].append(f"❌ No read permission for repository: {self.repo_root}")
        else:
            result["details"].append(f"✅ Read permission OK for repository")
            
        # Check write permission for repository (needed for setup)
        if not os.access(self.repo_root, os.W_OK):
            result["passed"] = False
            result["details"].append(f"❌ No write permission for repository: {self.repo_root}")
            result["requirements"].append("Ensure write permissions for repository directory")
        else:
            result["details"].append(f"✅ Write permission OK for repository")
            
        # Check if we can create directories
        test_dir = self.repo_root / "test_permissions"
        try:
            test_dir.mkdir(exist_ok=True)
            test_dir.rmdir()
            result["details"].append("✅ Can create and remove directories")
        except PermissionError:
            result["passed"] = False
            result["details"].append("❌ Cannot create directories (permission denied)")
            result["requirements"].append("Ensure directory creation permissions")
        except Exception as e:
            result["details"].append(f"⚠️  Directory creation test inconclusive: {e}")
            
        if result["passed"]:
            result["message"] = "File permission checks passed"
        else:
            result["message"] = "File permission checks failed"
            
        return result
        
    def _check_environment_tools(self) -> Dict[str, Any]:
        """Check environment and shell tools"""
        result = {
            "passed": True,
            "message": "",
            "details": [],
            "requirements": []
        }
        
        # Check environment variables support
        test_var = "UPF_TEST_VAR"
        os.environ[test_var] = "test_value"
        
        if os.environ.get(test_var) == "test_value":
            result["details"].append("✅ Environment variable support working")
            del os.environ[test_var]
        else:
            result["passed"] = False
            result["details"].append("❌ Environment variable support not working")
            
        # Check PATH manipulation
        original_path = os.environ.get("PATH", "")
        if original_path:
            result["details"].append("✅ PATH environment variable available")
        else:
            result["details"].append("⚠️  PATH environment variable not set")
            
        # Check platform-specific requirements
        platform = sys.platform.lower()
        if "win" in platform:
            result["details"].append("✅ Windows platform detected")
            if self._check_command_available("powershell"):
                result["details"].append("✅ PowerShell available")
            else:
                result["details"].append("ℹ️  PowerShell not detected (command prompt will be used)")
        elif "linux" in platform:
            result["details"].append("✅ Linux platform detected")
            if "/mnt/c/" in str(self.repo_root):
                result["details"].append("✅ WSL (Windows Subsystem for Linux) detected")
        elif "darwin" in platform:
            result["details"].append("✅ macOS platform detected")
        else:
            result["details"].append(f"ℹ️  Platform detected: {platform}")
            
        result["message"] = "Environment tools check completed"
        return result
        
    def _check_optional_tools(self) -> Dict[str, Any]:
        """Check optional but helpful tools"""
        result = {
            "passed": True,  # Optional tools don't fail the check
            "message": "",
            "details": [],
            "requirements": []
        }
        
        # Development tools
        dev_tools = [
            ("node", "Node.js runtime"),
            ("npm", "Node package manager"),
            ("docker", "Container platform"),
            ("make", "Build automation tool")
        ]
        
        available_dev_tools = []
        for tool, description in dev_tools:
            if self._check_command_available(tool):
                available_dev_tools.append(tool)
                result["details"].append(f"✅ Development tool available: {tool} ({description})")
            else:
                result["details"].append(f"ℹ️  Development tool not available: {tool} ({description})")
                
        # Text editors
        editors = [
            ("nano", "Simple text editor"),
            ("vim", "Vi text editor"),
            ("emacs", "Emacs text editor")
        ]
        
        available_editors = []
        for editor, description in editors:
            if self._check_command_available(editor):
                available_editors.append(editor)
                result["details"].append(f"✅ Text editor available: {editor} ({description})")
            else:
                result["details"].append(f"ℹ️  Text editor not available: {editor} ({description})")
                
        # Summary
        result["message"] = f"Optional tools check completed ({len(available_dev_tools)} dev tools, {len(available_editors)} editors available)"
        
        return result
        
    def _check_command_available(self, command: str) -> bool:
        """Check if a command is available in the system PATH"""
        try:
            subprocess.run(
                [command, "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            return True
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError, FileNotFoundError):
            # Try alternative approaches for some commands
            if command == "python":
                try:
                    subprocess.run(
                        [sys.executable, "--version"],
                        capture_output=True,
                        text=True,
                        timeout=5
                    )
                    return True
                except:
                    pass
            return False
            
    def _generate_summary(self, check_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate dependency check summary"""
        total_checks = len(check_results)
        passed_checks = sum(1 for result in check_results.values() if result["passed"])
        failed_checks = total_checks - passed_checks
        
        # Count total requirements
        total_requirements = sum(
            len(result.get("requirements", [])) 
            for result in check_results.values()
        )
        
        return {
            "total_checks": total_checks,
            "passed_checks": passed_checks,
            "failed_checks": failed_checks,
            "success_rate": (passed_checks / total_checks * 100) if total_checks > 0 else 0,
            "total_requirements": total_requirements
        }
        
    def create_dependency_report(self, check_results: Dict[str, Any]) -> str:
        """
        Create comprehensive dependency report
        
        Args:
            check_results: Results from check_all_dependencies
            
        Returns:
            str: Formatted dependency report
        """
        lines = []
        lines.append("=" * 60)
        lines.append("UNIVERSAL PROJECT FOUNDATION - DEPENDENCY CHECK REPORT")
        lines.append("=" * 60)
        
        # Overall status
        overall_status = "✅ PASSED" if check_results["all_passed"] else "❌ FAILED"
        lines.append(f"Overall Status: {overall_status}")
        lines.append("")
        
        # Summary
        summary = check_results["summary"]
        lines.append("Summary:")
        lines.append(f"  Total Checks: {summary['total_checks']}")
        lines.append(f"  Passed: {summary['passed_checks']}")
        lines.append(f"  Failed: {summary['failed_checks']}")
        lines.append(f"  Success Rate: {summary['success_rate']:.1f}%")
        lines.append(f"  Requirements Found: {summary['total_requirements']}")
        lines.append("")
        
        # Detailed check results
        lines.append("Detailed Check Results:")
        for check_name, result in check_results["checks"].items():
            status = "✅ PASSED" if result["passed"] else "❌ FAILED"
            lines.append(f"  {check_name}: {status}")
            lines.append(f"    {result['message']}")
            
            # Show key details
            if result.get("details"):
                for detail in result["details"][:5]:  # Show first 5
                    lines.append(f"    {detail}")
                if len(result["details"]) > 5:
                    lines.append(f"    ... and {len(result['details']) - 5} more items")
                    
        lines.append("")
        
        # Requirements and recommendations
        has_requirements = any(
            result.get("requirements") 
            for result in check_results["checks"].values()
        )
        
        if has_requirements:
            lines.append("Installation Requirements:")
            for check_name, result in check_results["checks"].items():
                if result.get("requirements"):
                    lines.append(f"  {check_name}:")
                    for req in result["requirements"]:
                        lines.append(f"    - {req}")
            lines.append("")
            
        # Final recommendations
        if not check_results["all_passed"]:
            lines.append("Recommendations:")
            lines.append("  1. Install missing dependencies listed above")
            lines.append("  2. Fix any permission issues")
            lines.append("  3. Re-run dependency check after fixes")
            lines.append("  4. Contact support if issues persist")
        else:
            lines.append("🎉 All dependency checks passed! Ready to proceed with setup.")
            
        lines.append("=" * 60)
        
        return "\n".join(lines)
        
    def install_missing_dependencies(self, check_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Attempt to install missing dependencies automatically
        
        Args:
            check_results: Results from check_all_dependencies
            
        Returns:
            Dict: Installation results
        """
        install_results = {
            "attempted": [],
            "successful": [],
            "failed": [],
            "skipped": []
        }
        
        # Extract pip installable packages
        pip_packages = []
        for check_name, result in check_results["checks"].items():
            for req in result.get("requirements", []):
                if req.startswith("pip install "):
                    package = req.replace("pip install ", "").split("#")[0].strip()
                    pip_packages.append(package)
                    
        # Attempt to install pip packages
        for package in pip_packages:
            install_results["attempted"].append(package)
            try:
                subprocess.run(
                    [sys.executable, "-m", "pip", "install", package],
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=60
                )
                install_results["successful"].append(package)
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
                install_results["failed"].append(f"{package}: {e}")
            except Exception as e:
                install_results["failed"].append(f"{package}: Unexpected error - {e}")
                
        return install_results


# Testing function
def test_dependency_checker():
    """Test dependency checker functionality"""
    print("Testing Universal Project Foundation Dependency Checker...")
    print("=" * 60)
    
    # Create checker
    repo_root = Path(__file__).parent.parent
    checker = DependencyChecker(repo_root)
    
    print(f"Repository Root: {repo_root}")
    
    # Run dependency checks
    print("\nRunning dependency checks...")
    results = checker.check_all_dependencies()
    
    # Create report
    report = checker.create_dependency_report(results)
    print(report)
    
    # Test installation if there are missing dependencies
    if not results["all_passed"]:
        print("\nTesting automatic installation...")
        install_results = checker.install_missing_dependencies(results)
        
        if install_results["attempted"]:
            print(f"Attempted to install: {install_results['attempted']}")
            print(f"Successful: {install_results['successful']}")
            print(f"Failed: {install_results['failed']}")
        else:
            print("No pip-installable packages found to install automatically")
            
    return checker, results


if __name__ == "__main__":
    test_checker, test_results = test_dependency_checker()