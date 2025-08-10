#!/usr/bin/env python3
"""
Universal Project Foundation - Setup Initializer
Main orchestrator for making the repository clone-adaptable

This script automatically configures the Universal Project Foundation
to work in any directory after cloning.

Usage:
    python setup/initialize.py [--force-rebuild] [--config path/to/config.json]

Author: Universal Project Foundation
Version: 1.0
"""

import os
import sys
import json
import logging
import argparse
from pathlib import Path
from typing import Dict, List, Tuple, Optional

# Add setup directory to path for imports
setup_dir = Path(__file__).parent
sys.path.insert(0, str(setup_dir))

try:
    from path_detector import PathDetector
    from environment_generator import EnvironmentGenerator
    from roman_configurator import RomanConfigurator
    from validator import SystemValidator
    from dependency_checker import DependencyChecker
except ImportError as e:
    print(f"❌ Failed to import setup modules: {e}")
    print("Please ensure all setup components are present in the setup/ directory")
    sys.exit(1)


class UniversalSetupOrchestrator:
    """
    Main orchestrator for Universal Project Foundation setup
    
    Handles the complete setup process from path detection through validation
    """
    
    def __init__(self, force_rebuild: bool = False, config_file: Optional[str] = None):
        """Initialize setup orchestrator"""
        self.force_rebuild = force_rebuild
        self.config_file = config_file
        self.repo_root = Path(__file__).parent.parent.resolve()
        self.setup_log = self.repo_root / "logs" / "setup.log"
        
        # Ensure logs directory exists
        self.setup_log.parent.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self.logger = self._setup_logging()
        
        # Initialize components
        self.path_detector = PathDetector(self.repo_root)
        self.env_generator = EnvironmentGenerator(self.repo_root)
        self.roman_configurator = RomanConfigurator(self.repo_root)
        self.validator = SystemValidator(self.repo_root)
        self.dependency_checker = DependencyChecker(self.repo_root)
        
        self.setup_results = {}
        
    def _setup_logging(self) -> logging.Logger:
        """Setup comprehensive logging for setup process"""
        logger = logging.getLogger("universal_setup")
        logger.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter('%(levelname)s - %(message)s')
        console_handler.setFormatter(console_formatter)
        
        # File handler
        file_handler = logging.FileHandler(self.setup_log)
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        return logger
        
    def run_setup(self) -> bool:
        """
        Run complete setup process
        
        Returns:
            bool: True if setup successful, False otherwise
        """
        self.logger.info("🚀 Starting Universal Project Foundation Setup")
        self.logger.info(f"Repository Root: {self.repo_root}")
        self.logger.info(f"Force Rebuild: {self.force_rebuild}")
        
        try:
            # Check if already initialized (unless force rebuild)
            if self._is_already_initialized() and not self.force_rebuild:
                self.logger.info("✅ Repository already initialized!")
                self.logger.info("Use --force-rebuild to reinitialize")
                return True
            
            # Stage 1: Pre-flight checks
            self.logger.info("\n📋 Stage 1: Pre-flight Checks")
            if not self._run_preflight_checks():
                return False
                
            # Stage 2: Path Detection
            self.logger.info("\n🔍 Stage 2: Path Detection")
            if not self._detect_and_configure_paths():
                return False
                
            # Stage 3: Environment Configuration
            self.logger.info("\n⚙️  Stage 3: Environment Configuration")
            if not self._configure_environment():
                return False
                
            # Stage 4: Roman Dependencies Update
            self.logger.info("\n🏛️  Stage 4: Roman Dependencies Configuration")
            if not self._configure_roman_dependencies():
                return False
                
            # Stage 5: Infrastructure Setup
            self.logger.info("\n🏗️  Stage 5: Infrastructure Setup")
            if not self._setup_infrastructure():
                return False
                
            # Stage 6: System Validation
            self.logger.info("\n✅ Stage 6: System Validation")
            if not self._validate_system():
                return False
                
            # Stage 7: Finalization
            self.logger.info("\n🎉 Stage 7: Finalization")
            self._finalize_setup()
            
            self.logger.info("\n🎊 Universal Project Foundation Setup Complete!")
            self._print_setup_summary()
            
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Setup failed with exception: {e}")
            self.logger.debug("Full traceback:", exc_info=True)
            return False
            
    def _is_already_initialized(self) -> bool:
        """Check if repository is already initialized"""
        marker_file = self.repo_root / ".upf_initialized"
        env_file = self.repo_root / ".env"
        
        return marker_file.exists() and env_file.exists()
        
    def _run_preflight_checks(self) -> bool:
        """Run pre-flight dependency and environment checks"""
        try:
            check_results = self.dependency_checker.check_all_dependencies()
            
            if not check_results["all_passed"]:
                self.logger.error("❌ Pre-flight checks failed:")
                for check, result in check_results["checks"].items():
                    if not result["passed"]:
                        self.logger.error(f"  - {check}: {result['message']}")
                return False
                
            self.logger.info("✅ Pre-flight checks passed")
            self.setup_results["preflight"] = check_results
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Pre-flight checks failed: {e}")
            return False
            
    def _detect_and_configure_paths(self) -> bool:
        """Detect current paths and prepare configuration"""
        try:
            path_config = self.path_detector.detect_all_paths()
            
            self.logger.info(f"✅ Detected repository at: {path_config['repo_root']}")
            self.logger.info(f"✅ Directory name: {path_config['repo_name']}")
            
            self.setup_results["paths"] = path_config
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Path detection failed: {e}")
            return False
            
    def _configure_environment(self) -> bool:
        """Generate and configure environment variables"""
        try:
            path_config = self.setup_results["paths"]
            
            env_config = self.env_generator.generate_environment_config(
                base_path=path_config["repo_root"],
                repo_name=path_config["repo_name"]
            )
            
            env_file = self.env_generator.write_env_file(env_config)
            
            self.logger.info(f"✅ Environment configured: {env_file}")
            self.setup_results["environment"] = {"env_file": env_file, "config": env_config}
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Environment configuration failed: {e}")
            return False
            
    def _configure_roman_dependencies(self) -> bool:
        """Update Roman Dependencies with correct paths"""
        try:
            path_config = self.setup_results["paths"]
            
            update_results = self.roman_configurator.update_all_paths(
                new_base_path=path_config["repo_root"]
            )
            
            self.logger.info(f"✅ Updated {update_results['files_updated']} Roman Dependencies files")
            self.setup_results["roman"] = update_results
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Roman Dependencies configuration failed: {e}")
            return False
            
    def _setup_infrastructure(self) -> bool:
        """Create required directories and infrastructure"""
        try:
            required_dirs = [
                "logs",
                "logs/approvals", 
                "cache",
                "standards",
                "dashboards",
                "research"
            ]
            
            created_dirs = []
            for dir_name in required_dirs:
                dir_path = self.repo_root / dir_name
                dir_path.mkdir(parents=True, exist_ok=True)
                created_dirs.append(str(dir_path))
                
            self.logger.info(f"✅ Created {len(created_dirs)} infrastructure directories")
            self.setup_results["infrastructure"] = {"directories": created_dirs}
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Infrastructure setup failed: {e}")
            return False
            
    def _validate_system(self) -> bool:
        """Validate that all systems are working correctly"""
        try:
            validation_results = self.validator.validate_complete_system()
            
            if not validation_results["all_passed"]:
                self.logger.error("❌ System validation failed:")
                for test, result in validation_results["tests"].items():
                    if not result["passed"]:
                        self.logger.error(f"  - {test}: {result['message']}")
                return False
                
            self.logger.info("✅ System validation passed")
            self.setup_results["validation"] = validation_results
            return True
            
        except Exception as e:
            self.logger.error(f"❌ System validation failed: {e}")
            return False
            
    def _finalize_setup(self) -> None:
        """Finalize setup and create completion markers"""
        # Create initialization marker
        marker_file = self.repo_root / ".upf_initialized"
        marker_data = {
            "initialized_at": str(Path.cwd().resolve()),
            "setup_timestamp": self.logger.handlers[1].stream.name if len(self.logger.handlers) > 1 else "unknown",
            "version": "1.0"
        }
        
        with open(marker_file, 'w') as f:
            json.dump(marker_data, f, indent=2)
            
        # Generate setup report
        report_file = self.repo_root / "logs" / "setup_report.json"
        with open(report_file, 'w') as f:
            json.dump(self.setup_results, f, indent=2, default=str)
            
    def _print_setup_summary(self) -> None:
        """Print setup completion summary"""
        print("\n" + "="*60)
        print("🎊 UNIVERSAL PROJECT FOUNDATION - SETUP COMPLETE")
        print("="*60)
        print(f"📁 Repository: {self.repo_root.name}")
        print(f"📍 Location: {self.repo_root}")
        print(f"📋 Commands: {len(list((self.repo_root / '.claude' / 'commands').glob('*.md')))} available")
        print(f"🏛️  Roman: {self.setup_results.get('roman', {}).get('files_updated', 0)} files updated")
        print(f"📝 Logs: {self.setup_log}")
        print("\n🚀 Ready to use! Try running: /analyze or /implement")
        print("📖 See CLAUDE.md for full documentation")
        print("="*60 + "\n")


def main():
    """Main entry point for setup script"""
    parser = argparse.ArgumentParser(
        description="Universal Project Foundation Setup Initializer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python setup/initialize.py                    # Normal setup
  python setup/initialize.py --force-rebuild   # Force complete rebuild
  python setup/initialize.py --config custom.json  # Custom configuration
        """
    )
    
    parser.add_argument(
        "--force-rebuild", 
        action="store_true",
        help="Force complete rebuild even if already initialized"
    )
    
    parser.add_argument(
        "--config",
        type=str,
        help="Path to custom configuration file"
    )
    
    args = parser.parse_args()
    
    # Create and run orchestrator
    orchestrator = UniversalSetupOrchestrator(
        force_rebuild=args.force_rebuild,
        config_file=args.config
    )
    
    success = orchestrator.run_setup()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()