#!/usr/bin/env python3
"""
Automated GitHub Repository Creation Script
Creates and pushes the Repo-Seed repository to GitHub
"""

import subprocess
import os
import sys

def run_command(command, cwd=None):
    """Execute a command and return the output"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(f"Error executing: {command}")
            print(f"Error output: {result.stderr}")
            return False, result.stderr
        print(f"✓ {command}")
        if result.stdout:
            print(f"  Output: {result.stdout.strip()}")
        return True, result.stdout
    except Exception as e:
        print(f"Exception executing {command}: {str(e)}")
        return False, str(e)

def main():
    # Set working directory
    repo_path = r"C:\Users\Brandon\AAI\Repo-Seed"
    os.chdir(repo_path)
    print(f"Working directory: {os.getcwd()}")
    
    # Step 1: Initialize git repository
    print("\n1. Initializing git repository...")
    success, _ = run_command("git init", repo_path)
    if not success:
        print("Failed to initialize git repository")
        return False
    
    # Step 2: Configure git if needed
    print("\n2. Configuring git...")
    run_command("git config user.name \"AI-Armstrong\"", repo_path)
    run_command("git config user.email \"ai-armstrong@example.com\"", repo_path)
    
    # Step 3: Add all files
    print("\n3. Adding all files...")
    success, _ = run_command("git add .", repo_path)
    if not success:
        print("Failed to add files")
        return False
    
    # Step 4: Create initial commit
    print("\n4. Creating initial commit...")
    success, _ = run_command('git commit -m "Initial commit: AAI Repo-Seed Template System - Intelligent project initialization with multi-agent architecture"', repo_path)
    if not success:
        print("Failed to create commit")
        return False
    
    # Step 5: Create GitHub repository using gh CLI
    print("\n5. Creating GitHub repository...")
    gh_command = '''gh repo create AI-Armstrong/Repo-Seed --public --description "AAI Repository Seed Template - Intelligent project initialization system with multi-agent architecture" --source=. --remote=origin --push'''
    
    success, output = run_command(gh_command, repo_path)
    
    if not success:
        # Try alternative approach: create repo first, then add remote and push
        print("\n5a. Trying alternative approach...")
        
        # Create repo without push
        success, _ = run_command('gh repo create AI-Armstrong/Repo-Seed --public --description "AAI Repository Seed Template - Intelligent project initialization system with multi-agent architecture"', repo_path)
        
        if success:
            # Add remote
            run_command("git remote add origin https://github.com/AI-Armstrong/Repo-Seed.git", repo_path)
            
            # Push to main branch
            success, _ = run_command("git push -u origin main", repo_path)
            if not success:
                # Try master branch
                run_command("git branch -M main", repo_path)
                success, _ = run_command("git push -u origin main", repo_path)
    
    if success:
        print("\n" + "="*60)
        print("✅ REPOSITORY CREATED SUCCESSFULLY!")
        print("="*60)
        print("Repository URL: https://github.com/AI-Armstrong/Repo-Seed")
        print("="*60)
        return True
    else:
        print("\n❌ Failed to create repository")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)