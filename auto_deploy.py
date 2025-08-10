#!/usr/bin/env python3
"""
Automated Git Repository Deployment Script
Chronos Temporal Orchestrator - Cross-Platform Execution Module
"""

import subprocess
import os
import sys
from pathlib import Path

class RepoDeployer:
    def __init__(self):
        self.repo_path = Path(r"C:\Users\Brandon\AAI\Repo-Seed")
        self.repo_name = "AI-Armstrong/Repo-Seed"
        self.phases_complete = []
        
    def run_command(self, command, phase_name, shell=True):
        """Execute command with phase tracking"""
        print(f"\n[{phase_name}] Executing: {command}")
        try:
            result = subprocess.run(
                command, 
                shell=shell, 
                capture_output=True, 
                text=True, 
                cwd=str(self.repo_path)
            )
            if result.returncode == 0:
                print(f"✓ {phase_name} completed successfully")
                self.phases_complete.append(phase_name)
                if result.stdout:
                    print(result.stdout)
                return True
            else:
                print(f"✗ {phase_name} failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"✗ {phase_name} error: {str(e)}")
            return False
    
    def deploy(self):
        """Execute full deployment sequence"""
        print("=" * 60)
        print("CHRONOS TEMPORAL ORCHESTRATION - REPO DEPLOYMENT")
        print("=" * 60)
        
        # Change to repository directory
        os.chdir(self.repo_path)
        
        # Phase 1: Initialize repository
        if not self.run_command("git init", "Phase 1: Git Initialization"):
            return False
            
        # Phase 2: Configure Git
        self.run_command('git config user.name "Brandon"', "Phase 2.1: Set Username")
        self.run_command('git config user.email "brandon@example.com"', "Phase 2.2: Set Email")
        
        # Phase 3: Stage files
        if not self.run_command("git add .", "Phase 3: Stage Files"):
            return False
            
        # Phase 4: Commit
        commit_msg = '"Initial commit: Repo-Seed template - Orchestrated by Chronos"'
        if not self.run_command(f"git commit -m {commit_msg}", "Phase 4: Initial Commit"):
            print("Note: Commit might have failed if no changes detected")
            
        # Phase 5: Create and push to GitHub
        print("\n[Phase 5: GitHub Repository Creation]")
        gh_command = f'gh repo create {self.repo_name} --public --source=. --remote=origin --push'
        
        if self.run_command(gh_command, "Phase 5: GitHub Creation & Push"):
            print("\n" + "=" * 60)
            print("✓ TEMPORAL ORCHESTRATION COMPLETE")
            print(f"✓ Repository: https://github.com/{self.repo_name}")
            print(f"✓ Phases Completed: {', '.join(self.phases_complete)}")
            print("=" * 60)
            return True
        else:
            # Alternative approach if gh command fails
            print("\nAttempting alternative push method...")
            self.run_command(f"git remote add origin https://github.com/{self.repo_name}.git", 
                           "Alt: Add Remote")
            self.run_command("git branch -M main", "Alt: Set Main Branch")
            self.run_command("git push -u origin main", "Alt: Push to Origin")
            return True
            
if __name__ == "__main__":
    deployer = RepoDeployer()
    success = deployer.deploy()
    sys.exit(0 if success else 1)