#!/usr/bin/env python3
"""
Universal Project Foundation - Environment Configuration Generator
Generates properly configured .env files for any cloned repository location

This module creates environment configurations that automatically adapt
to the current repository location and structure.

Author: Universal Project Foundation
Version: 1.0
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime


class EnvironmentGenerator:
    """
    Environment configuration generator for Universal Project Foundation
    
    Creates .env files and environment configurations that adapt to
    any repository location after cloning.
    """
    
    def __init__(self, repo_root: Path):
        """
        Initialize environment generator
        
        Args:
            repo_root: Repository root directory
        """
        self.repo_root = Path(repo_root).resolve()
        self.env_template_cache = {}
        
    def generate_environment_config(
        self, 
        base_path: str, 
        repo_name: str,
        custom_config: Optional[Dict[str, Any]] = None
    ) -> Dict[str, str]:
        """
        Generate complete environment configuration
        
        Args:
            base_path: Repository base path
            repo_name: Repository name
            custom_config: Optional custom configuration overrides
            
        Returns:
            Dict: Complete environment configuration
        """
        config = {}
        
        # Basic Roman system compatibility paths
        config.update(self._generate_roman_paths(base_path))
        
        # Infrastructure and logging paths
        config.update(self._generate_infrastructure_paths(base_path))
        
        # Quality and validation settings
        config.update(self._generate_quality_settings())
        
        # Logging configuration
        config.update(self._generate_logging_config())
        
        # Repository-specific settings
        config.update(self._generate_repository_settings(base_path, repo_name))
        
        # Service configurations (placeholders)
        config.update(self._generate_service_placeholders())
        
        # Apply custom overrides
        if custom_config:
            config.update(custom_config)
            
        return config
        
    def _generate_roman_paths(self, base_path: str) -> Dict[str, str]:
        """Generate Roman Dependencies compatible paths (v2.0 layered architecture)"""
        return {
            # Core Roman system paths for backward compatibility
            "AAI_BASE_PATH": base_path,
            "AAI_BRAIN_PATH": f"{base_path}/.claude",
            "AAI_MODULES_PATH": f"{base_path}/intelligence/roman-core/foundation_layer",
            "AAI_INSTRUCTIONS_PATH": f"{base_path}/.claude/instructions",
            "AAI_STANDARDS_PATH": f"{base_path}/standards",
            
            # Layered architecture paths (v2.0)
            "UPF_FOUNDATION_LAYER": f"{base_path}/foundation",
            "UPF_INTELLIGENCE_LAYER": f"{base_path}/intelligence",
            "UPF_WORKFLOWS_LAYER": f"{base_path}/workflows",
            "UPF_CONFIG_LAYER": f"{base_path}/config",
            "UPF_EXTENSIONS_LAYER": f"{base_path}/extensions",
            
            # BMAD Core paths
            "BMAD_CORE_PATH": f"{base_path}/foundation/bmad-core",
            "BMAD_TEMPLATES_PATH": f"{base_path}/foundation/bmad-core/templates",
            "BMAD_AGENTS_PATH": f"{base_path}/foundation/bmad-core/agents",
            "BMAD_TASKS_PATH": f"{base_path}/foundation/bmad-core/tasks",
            
            # Roman Dependencies (new location)
            "ROMAN_CORE_PATH": f"{base_path}/intelligence/roman-core",
            "ROMAN_FOUNDATION_PATH": f"{base_path}/intelligence/roman-core/foundation_layer",
            "ROMAN_INTEGRATION_PATH": f"{base_path}/intelligence/roman-core/integration_layer",
            
            # Legacy compatibility
            "AAI_MODULES_PATH_LEGACY": f"{base_path}/Roman Dependencies/foundation_layer"
        }
        
    def _generate_infrastructure_paths(self, base_path: str) -> Dict[str, str]:
        """Generate infrastructure and logging paths (v2.0 layered architecture)"""
        return {
            # Infrastructure directories
            "AAI_LOGS_PATH": f"{base_path}/logs",
            "AAI_DASHBOARDS_PATH": f"{base_path}/dashboards", 
            "AAI_CACHE_PATH": f"{base_path}/cache",
            "AAI_AGENTS_PATH": f"{base_path}/.claude/agents",
            "AAI_RESEARCH_PATH": f"{base_path}/research",
            
            # Layered architecture infrastructure
            "UPF_MCP_SERVERS": f"{base_path}/config/mcp-servers",
            "UPF_CLAUDE_CONFIG": f"{base_path}/config/claude",
            "UPF_TOOL_CATALOG": f"{base_path}/workflows/tool-catalog.yaml",
            "UPF_FEEDBACK_SYSTEMS": f"{base_path}/extensions/feedback-systems",
            
            # Extended infrastructure
            "UPF_TEMP_PATH": f"{base_path}/temp",
            "UPF_BACKUP_PATH": f"{base_path}/backups",
            "UPF_EXPORT_PATH": f"{base_path}/exports"
        }
        
    def _generate_quality_settings(self) -> Dict[str, str]:
        """Generate quality and validation settings"""
        return {
            # Validation thresholds
            "AAI_MIN_CONFIDENCE": "0.70",
            "AAI_MAX_CONFIDENCE": "0.95", 
            "AAI_TARGET_CONFIDENCE": "0.85",
            "AAI_VALIDATION_TIMEOUT": "30",
            "AAI_MAX_RETRIES": "3",
            "AAI_CACHE_TTL": "300",
            "AAI_OPENROUTER_MIN_RATIO": "0.8",
            
            # Quality gates
            "UPF_QUALITY_GATE_ENABLED": "true",
            "UPF_AUTO_VALIDATION": "true", 
            "UPF_STRICT_MODE": "false"
        }
        
    def _generate_logging_config(self) -> Dict[str, str]:
        """Generate logging configuration"""
        return {
            # Logging settings
            "AAI_LOG_LEVEL": "INFO",
            "AAI_LOG_FORMAT": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "AAI_MAX_LOG_SIZE_MB": "10",
            "AAI_LOG_BACKUP_COUNT": "5",
            "AAI_CONSOLE_LOGGING": "true",
            
            # Advanced logging
            "UPF_DEBUG_MODE": "false",
            "UPF_TRACE_ENABLED": "false",
            "UPF_LOG_ROTATION": "daily"
        }
        
    def _generate_repository_settings(self, base_path: str, repo_name: str) -> Dict[str, str]:
        """Generate repository-specific settings"""
        return {
            # Repository identification
            "UPF_REPO_ROOT": base_path,
            "UPF_REPO_NAME": repo_name,
            "UPF_SETUP_DATE": datetime.now().isoformat(),
            "UPF_VERSION": "1.0",
            
            # Setup tracking
            "UPF_INITIALIZED": "true",
            "UPF_SETUP_DIR": f"{base_path}/setup",
            "UPF_CONFIG_VERSION": "1.0"
        }
        
    def _generate_service_placeholders(self) -> Dict[str, str]:
        """Generate external service configuration placeholders"""
        return {
            # External API services (commented out as examples)
            "# SUPABASE_URL": "your_supabase_url_here",
            "# SUPABASE_SERVICE_ROLE_KEY": "your_supabase_key_here", 
            "# OPENROUTER_API_KEY": "your_openrouter_api_key_here",
            "# JINA_API_KEY": "your_jina_api_key_here",
            "# HUGGINGFACE_API_TOKEN": "your_huggingface_token_here",
            
            # Optional integrations
            "# GITHUB_TOKEN": "your_github_token_here",
            "# CLAUDE_SESSION_ID": "auto_generated_or_custom_id",
            "# OPENAI_API_KEY": "your_openai_key_here"
        }
        
    def write_env_file(
        self, 
        config: Dict[str, str], 
        file_path: Optional[Path] = None,
        backup_existing: bool = True
    ) -> Path:
        """
        Write environment configuration to .env file
        
        Args:
            config: Environment configuration dictionary
            file_path: Optional custom file path (defaults to repo_root/.env)
            backup_existing: Whether to backup existing .env file
            
        Returns:
            Path: Path to written .env file
        """
        if file_path is None:
            file_path = self.repo_root / ".env"
        else:
            file_path = Path(file_path)
            
        # Backup existing file if requested
        if backup_existing and file_path.exists():
            backup_path = file_path.with_suffix(f".env.backup.{int(datetime.now().timestamp())}")
            file_path.rename(backup_path)
            
        # Write new .env file
        with open(file_path, 'w') as f:
            f.write(self._format_env_content(config))
            
        return file_path
        
    def _format_env_content(self, config: Dict[str, str]) -> str:
        """Format environment configuration as .env file content"""
        lines = []
        
        # Header
        lines.append("# Universal Project Foundation - Environment Configuration")
        lines.append("# Auto-generated configuration for clone adaptability")
        lines.append(f"# Generated: {datetime.now().isoformat()}")
        lines.append(f"# Repository: {self.repo_root.name}")
        lines.append("")
        
        # Group configuration by category
        categories = {
            "# Roman Dependencies System Paths": [
                "AAI_BASE_PATH", "AAI_BRAIN_PATH", "AAI_MODULES_PATH", 
                "AAI_INSTRUCTIONS_PATH", "AAI_STANDARDS_PATH"
            ],
            "# Infrastructure and Logging Paths": [
                "AAI_LOGS_PATH", "AAI_DASHBOARDS_PATH", "AAI_CACHE_PATH",
                "AAI_AGENTS_PATH", "AAI_RESEARCH_PATH", "UPF_TEMP_PATH",
                "UPF_BACKUP_PATH", "UPF_EXPORT_PATH"
            ],
            "# Quality and Validation Settings": [
                "AAI_MIN_CONFIDENCE", "AAI_MAX_CONFIDENCE", "AAI_TARGET_CONFIDENCE",
                "AAI_VALIDATION_TIMEOUT", "AAI_MAX_RETRIES", "AAI_CACHE_TTL",
                "AAI_OPENROUTER_MIN_RATIO", "UPF_QUALITY_GATE_ENABLED",
                "UPF_AUTO_VALIDATION", "UPF_STRICT_MODE"
            ],
            "# Logging Configuration": [
                "AAI_LOG_LEVEL", "AAI_LOG_FORMAT", "AAI_MAX_LOG_SIZE_MB",
                "AAI_LOG_BACKUP_COUNT", "AAI_CONSOLE_LOGGING", "UPF_DEBUG_MODE",
                "UPF_TRACE_ENABLED", "UPF_LOG_ROTATION"
            ],
            "# Repository Settings": [
                "UPF_REPO_ROOT", "UPF_REPO_NAME", "UPF_SETUP_DATE", 
                "UPF_VERSION", "UPF_INITIALIZED", "UPF_SETUP_DIR", "UPF_CONFIG_VERSION"
            ],
            "# External Service Configuration (Add your API keys here)": [
                "# SUPABASE_URL", "# SUPABASE_SERVICE_ROLE_KEY", "# OPENROUTER_API_KEY",
                "# JINA_API_KEY", "# HUGGINGFACE_API_TOKEN", "# GITHUB_TOKEN", 
                "# CLAUDE_SESSION_ID", "# OPENAI_API_KEY"
            ]
        }
        
        # Write categorized configuration
        for category_name, keys in categories.items():
            lines.append(category_name)
            for key in keys:
                if key in config:
                    lines.append(f"{key}={config[key]}")
            lines.append("")
            
        # Add any remaining keys not in categories
        used_keys = set()
        for keys in categories.values():
            used_keys.update(keys)
            
        remaining_keys = [k for k in config.keys() if k not in used_keys]
        if remaining_keys:
            lines.append("# Additional Configuration")
            for key in remaining_keys:
                lines.append(f"{key}={config[key]}")
            lines.append("")
            
        return "\n".join(lines)
        
    def generate_env_template(self, template_name: str = "default") -> Dict[str, str]:
        """
        Generate environment template for different use cases
        
        Args:
            template_name: Template type (default, development, production, testing)
            
        Returns:
            Dict: Environment template
        """
        base_config = self.generate_environment_config(
            base_path="${UPF_REPO_ROOT}",  # Template placeholder
            repo_name="${UPF_REPO_NAME}"   # Template placeholder
        )
        
        if template_name == "development":
            base_config.update({
                "UPF_DEBUG_MODE": "true",
                "AAI_LOG_LEVEL": "DEBUG", 
                "UPF_STRICT_MODE": "false",
                "AAI_CONSOLE_LOGGING": "true"
            })
        elif template_name == "production":
            base_config.update({
                "UPF_DEBUG_MODE": "false",
                "AAI_LOG_LEVEL": "INFO",
                "UPF_STRICT_MODE": "true",
                "AAI_CONSOLE_LOGGING": "false"
            })
        elif template_name == "testing":
            base_config.update({
                "UPF_DEBUG_MODE": "true", 
                "AAI_LOG_LEVEL": "DEBUG",
                "UPF_AUTO_VALIDATION": "false",
                "AAI_CACHE_TTL": "0"
            })
            
        self.env_template_cache[template_name] = base_config
        return base_config
        
    def validate_env_config(self, config: Dict[str, str]) -> Tuple[bool, List[str]]:
        """
        Validate environment configuration
        
        Args:
            config: Environment configuration to validate
            
        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_issues)
        """
        issues = []
        
        # Required keys
        required_keys = [
            "AAI_BASE_PATH", "AAI_BRAIN_PATH", "AAI_MODULES_PATH",
            "AAI_INSTRUCTIONS_PATH", "AAI_LOGS_PATH"
        ]
        
        for key in required_keys:
            if key not in config:
                issues.append(f"Missing required environment variable: {key}")
                
        # Validate paths exist
        path_keys = [k for k in config.keys() if k.endswith("_PATH") and not k.startswith("#")]
        for key in path_keys:
            path_value = config[key]
            if path_value and not path_value.startswith("${"):  # Skip template variables
                if not Path(path_value).parent.exists():
                    issues.append(f"Parent directory does not exist for {key}: {path_value}")
                    
        # Validate numeric settings
        numeric_settings = {
            "AAI_MIN_CONFIDENCE": (0.0, 1.0),
            "AAI_MAX_CONFIDENCE": (0.0, 1.0), 
            "AAI_TARGET_CONFIDENCE": (0.0, 1.0),
            "AAI_VALIDATION_TIMEOUT": (1, 300),
            "AAI_MAX_RETRIES": (0, 10)
        }
        
        for key, (min_val, max_val) in numeric_settings.items():
            if key in config:
                try:
                    value = float(config[key])
                    if not (min_val <= value <= max_val):
                        issues.append(f"{key} value {value} not in valid range [{min_val}, {max_val}]")
                except ValueError:
                    issues.append(f"{key} is not a valid numeric value: {config[key]}")
                    
        return len(issues) == 0, issues
        
    def create_setup_summary(self, config: Dict[str, str]) -> str:
        """
        Create setup summary report
        
        Args:
            config: Environment configuration
            
        Returns:
            str: Formatted setup summary
        """
        lines = []
        lines.append("=" * 50)
        lines.append("ENVIRONMENT CONFIGURATION SUMMARY")
        lines.append("=" * 50)
        
        # Basic info
        lines.append(f"Repository: {config.get('UPF_REPO_NAME', 'Unknown')}")
        lines.append(f"Location: {config.get('UPF_REPO_ROOT', 'Unknown')}")
        lines.append(f"Setup Date: {config.get('UPF_SETUP_DATE', 'Unknown')}")
        lines.append("")
        
        # Key paths
        lines.append("Key Paths:")
        key_paths = [
            ("Base Path", "AAI_BASE_PATH"),
            ("Claude System", "AAI_BRAIN_PATH"),
            ("Roman Dependencies", "AAI_MODULES_PATH"),
            ("Instructions", "AAI_INSTRUCTIONS_PATH"),
            ("Logs", "AAI_LOGS_PATH")
        ]
        
        for name, key in key_paths:
            value = config.get(key, "Not configured")
            lines.append(f"  {name}: {value}")
            
        lines.append("")
        
        # Quality settings
        lines.append("Quality Settings:")
        lines.append(f"  Min Confidence: {config.get('AAI_MIN_CONFIDENCE', 'Unknown')}")
        lines.append(f"  Target Confidence: {config.get('AAI_TARGET_CONFIDENCE', 'Unknown')}")
        lines.append(f"  Log Level: {config.get('AAI_LOG_LEVEL', 'Unknown')}")
        lines.append("")
        
        # Validation
        is_valid, issues = self.validate_env_config(config)
        lines.append(f"Configuration Valid: {'✅' if is_valid else '❌'}")
        if issues:
            lines.append("Issues Found:")
            for issue in issues[:5]:  # Show first 5 issues
                lines.append(f"  - {issue}")
                
        lines.append("=" * 50)
        
        return "\n".join(lines)


# Testing and utility functions
def test_environment_generator():
    """Test environment generator functionality"""
    print("Testing Universal Project Foundation Environment Generator...")
    print("=" * 60)
    
    # Create generator
    repo_root = Path(__file__).parent.parent
    generator = EnvironmentGenerator(repo_root)
    
    # Test configuration generation
    print("1. Configuration Generation:")
    config = generator.generate_environment_config(
        base_path=str(repo_root),
        repo_name=repo_root.name
    )
    print(f"   Generated {len(config)} configuration items")
    
    # Test validation
    print("\n2. Configuration Validation:")
    is_valid, issues = generator.validate_env_config(config)
    print(f"   Valid: {'✅' if is_valid else '❌'}")
    if issues:
        for issue in issues[:3]:
            print(f"   - {issue}")
            
    # Test templates
    print("\n3. Template Generation:")
    templates = ["default", "development", "production"]
    for template in templates:
        template_config = generator.generate_env_template(template)
        print(f"   {template}: {len(template_config)} items")
        
    # Test summary
    print("\n4. Setup Summary:")
    summary = generator.create_setup_summary(config)
    print(summary)
    
    return generator


if __name__ == "__main__":
    test_generator = test_environment_generator()