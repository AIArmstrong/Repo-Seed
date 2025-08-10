#!/usr/bin/env python3
"""
Universal Project Foundation - Quick Setup
Simple entry point for immediate post-clone setup

Run this immediately after cloning the repository to any new location.
This will automatically configure everything for the new directory.

Usage:
    python quick-setup.py

Author: Universal Project Foundation
Version: 1.0
"""

import sys
from pathlib import Path

def main():
    """Quick setup entry point"""
    print("🚀 Universal Project Foundation - Quick Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    repo_root = Path(__file__).parent
    if not (repo_root / "setup" / "initialize.py").exists():
        print("❌ Error: setup/initialize.py not found")
        print("   Please run this script from the repository root directory")
        sys.exit(1)
        
    print(f"📁 Repository: {repo_root.name}")
    print(f"📍 Location: {repo_root}")
    print("")
    
    # Import and run the main setup
    sys.path.insert(0, str(repo_root / "setup"))
    
    try:
        from initialize import UniversalSetupOrchestrator
        
        print("🔧 Starting automatic configuration...")
        orchestrator = UniversalSetupOrchestrator()
        success = orchestrator.run_setup()
        
        if success:
            print("\n🎊 Setup completed successfully!")
            print("✅ Your Universal Project Foundation is ready to use")
            print("\n📚 Next steps:")
            print("   - See CLAUDE.md for full documentation")
            print("   - Try running a command like: /analyze or /implement")
            print("   - Check .env file for configuration")
        else:
            print("\n❌ Setup failed!")
            print("📋 Check logs/setup.log for details")
            print("💡 Try running: python setup/initialize.py --force-rebuild")
            sys.exit(1)
            
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        print("📋 Check that all required files are present")
        print("💡 Try running: python setup/initialize.py directly")
        sys.exit(1)

if __name__ == "__main__":
    main()