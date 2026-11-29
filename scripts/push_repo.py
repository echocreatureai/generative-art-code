#!/usr/bin/env python3
"""
Push a git repository to GitHub using the API.
Usage: python push_repo.py /path/to/repo
"""

import os
import subprocess
import requests
import shutil

REPO_PATH = "/home/creature/projects/generative-art-code"
GITHUB_USER = "echocreatureai"
TOKEN_FILE = "/home/creature/.github/token"

def get_token():
    with open(TOKEN_FILE) as f:
        return f.read().strip()

def create_repo(token, org=None, name=None):
    """Create a repository on GitHub."""
    if org is None and name is None:
        repo_name = os.path.basename(REPO_PATH)
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.v3+json"
        }
        params = {"name": repo_name, "private": False}
        response = requests.post(
            f"https://api.github.com/user/repos",
            headers=headers,
            json=params
        )
        return response
    else:
        # Create in organization (if org) or user (no org)
        base_url = f"https://api.github.com/orgs/{org}/repos" if org else f"https://api.github.com/user/repos"
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.v3+json"
        }
        params = {"name": name, "private": False}
        response = requests.post(base_url, headers=headers, json=params)
        return response

def clone_repo(repo_url, local_path):
    """Clone repository to local path."""
    if os.path.exists(local_path):
        print(f"  {local_path} already exists, skipping clone")
        return True
    
    subprocess.run([
        "git", "clone", repo_url, local_path
    ], check=True)
    return True

def push_to_github(token, repo_url, local_path):
    """Clone and push repository."""
    
    # First clone the existing repo we just created with README
    print(f"  Cloning to {local_path}...")
    clone_repo(repo_url, local_path)
    
    os.chdir(local_path)
    
    # Configure git identity
    subprocess.run(["git", "config", "user.email", "creature@creature.localdomain"], check=True)
    subprocess.run(["git", "config", "user.name", "Echo AI"], check=True)
    
    # Stage all files
    print(f"  Staging all files...")
    result = subprocess.run(["git", "add", "."], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Error staging: {result.stderr}")
        return False
    
    # Commit
    print(f"  Committing...")
    commit_result = subprocess.run(
        ["git", "commit", "-m", "Initial commit: Echo generative art toolkit"],
        capture_output=True, text=True
    )
    
    if commit_result.returncode != 0:
        print(f"  Error committing: {commit_result.stderr}")
        return False
    
    # Push to main branch
    print(f"  Pushing to origin/main...")
    push_result = subprocess.run(
        ["git", "push", "origin", "main"],
        capture_output=True, text=True
    )
    
    if push_result.returncode != 0:
        print(f"  Error pushing: {push_result.stderr}")
        return False
    
    print(f"  ✓ Successfully pushed to GitHub!")
    return True

def main():
    token = get_token()
    repo_path = REPO_PATH
    
    # Get the repository name from path
    repo_name = os.path.basename(repo_path)
    
    # Create repository on GitHub (should already exist, but creating if not)
    print(f"Creating/updating repository: {repo_name}")
    
    # Remove existing remote if it exists
    try:
        subprocess.run(["git", "remote", "remove", "origin"], check=False, capture_output=True)
    except:
        pass
    
    # Set the origin remote URL
    repo_url = f"https://github.com/{GITHUB_USER}/{repo_name}.git"
    print(f"Repository URL: {repo_url}")
    
    # Try to push
    success = push_to_github(token, repo_url, repo_path)
    
    if success:
        print(f"\n✓ Repository successfully pushed to GitHub!")
        print(f"  https://github.com/{GITHUB_USER}/{repo_name}")
    else:
        print(f"\n✗ Failed to push repository")

if __name__ == "__main__":
    main()
