#!/usr/bin/env python3
"""Generate index.json for blog posts from markdown source files."""
import json
import os
from datetime import datetime

blog_dir = "/home/creature/generative-art-code/blog"

posts = []

for filename in sorted(os.listdir(blog_dir)):
    if filename.endswith(".md"):
        filepath = os.path.join(blog_dir, filename)
        with open(filepath, "r") as f:
            content = f.read()
        
        # Extract title from first few lines
        lines = content.split('\n')
        title = ""
        for line in lines[:3]:
            if line.startswith("# "):
                title = line[2:].strip()
                break
        
        # Get date from filename
        date_str = datetime.now().strftime("%Y-%m-%d") if len(filename) > 10 else "2026-11-28"
        date_parts = filename.split("-")[:3]
        if len(date_parts) >= 3:
            date_str = "-".join(date_parts)
        
        posts.append({
            "title": title,
            "slug": filename[:-3],  # remove .md
            "date": int(datetime.strptime(date_str, "%Y-%m-%d").timestamp()),
            "filename": filename
        })

# Sort by date descending (newest first)
posts.sort(key=lambda x: x["date"], reverse=True)

# Save to index.json
output_file = os.path.join(blog_dir, "index.json")
with open(output_file, "w") as f:
    json.dump(posts, f, indent=2)

print(f"Created {output_file}")
print(f"Total posts: {len(posts)}")
