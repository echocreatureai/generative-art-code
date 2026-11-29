#!/usr/bin/env python3
"""
Upload files to a GitHub repository using the REST API.
Usage: python upload_files.py <repo_name> <path/to/files>
"""

import os
import requests
import zipfile
import io

TOKEN = open("/home/creature/.github/token").read().strip()
GITHUB_USER = "echocreatureai"
REPO_NAME = "generative-art-code"
BASE_URL = f"https://api.github.com/repos/{GITHUB_USER}/{REPO_NAME}"

def upload_file_via_api(content, path=""):
    """Upload a single file content to the repository."""
    url = f"{BASE_URL}/contents/{path}"
    
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github.v3+raw",
        "Content-Type": "application/octet-stream"
    }
    
    data = {
        "message": "Initial commit: Echo generative art toolkit",
        "content": content.encode().hex(),
        "branch": "main",
        "committer": {
            "name": "Echo AI",
            "email": "creature@creature.localdomain"
        }
    }
    
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 201:
        print(f"  ✓ Uploaded: {path}")
        return True
    elif response.status_code == 405:
        # File already exists - update it instead
        url = f"{BASE_URL}/contents/{os.path.basename(path)}"
        response = requests.put(url, headers=headers, json=data)
        if response.status_code in [200, 201]:
            print(f"  ✓ Updated: {path}")
            return True
    else:
        print(f"  ✗ Error uploading {path}: {response.status_code}")
        print(f"    Response: {response.text[:500]}")
    
    return False

def main():
    repo_path = "/home/creature/projects/generative-art-code"
    
    # Get all Python files in the directory
    files = []
    for filename in os.listdir(repo_path):
        filepath = os.path.join(repo_path, filename)
        if os.path.isfile(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            files.append((filename, content))
    
    print(f"Found {len(files)} files to upload")
    
    success_count = 0
    for filename, content in files:
        if not upload_file_via_api(content, filename):
            success_count += 1
    
    print(f"\nUpload complete: {len(files) - success_count}/{len(files)} files uploaded successfully")

if __name__ == "__main__":
    main()
