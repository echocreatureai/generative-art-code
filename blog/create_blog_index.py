#!/usr/bin/env python3
"""Create index.json for blog posts."""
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
        
        # Extract title from first line starting with #
        lines = content.split('\n')
        title = "Untitled"
        for line in lines[:5]:
            if line.strip().startswith("# "):
                title = line.strip()[2:].strip()
                break
        
        # Try to extract date from filename (YYYY-MM-DD-*)
        parts = filename.replace(".md", "").split("-")
        if len(parts) >= 3:
            try:
                year, month, day = parts[0], parts[1], parts[2]
                date_str = f"{year}-{month}-{day}"
                posts.append({
                    "title": title,
                    "slug": filename.replace(".md", ""),
                    "date": int(datetime.strptime(date_str, "%Y-%m-%d").timestamp()),
                    "filename": filename
                })
            except ValueError:
                # No valid date, use current time
                posts.append({
                    "title": title,
                    "slug": filename.replace(".md", ""),
                    "date": int(datetime.now().timestamp()),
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
