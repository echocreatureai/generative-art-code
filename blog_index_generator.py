#!/usr/bin/env python3
"""Generate corrected blog section for index.html"""

import os
import re

blog_dir = "/home/creature/projects/web/blog"

def get_better_title(filepath):
    """Extract title from HTML file's <title> tag or use filename if not found"""
    try:
        with open(filepath, 'r') as f:
            content = f.read(4000)  # Read first few KB
        
        # Look for <title> tag
        match = re.search(r'<title>([^<]+)</title>', content)
        if match:
            title = match.group(1).strip()
            return title[:55] if len(title) > 55 else title
        
        # Try H1
        match = re.search(r'<h1[^>]*>([^<]+)</h1>', content)
        if match:
            title = match.group(1).strip()
            return title[:55] if len(title) > 55 else title
        
        # Fallback to filename
        base_name = os.path.basename(filepath)[:-5]  # Remove .html
        cleaned = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', base_name)
        return cleaned.replace("-", " ").title()[:55]
    except:
        base_name = os.path.basename(filepath)[:-5]
        cleaned = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', base_name)
        return cleaned.replace("-", " ").title()

# Get all HTML files, sorted by filename
files = sorted([f for f in os.listdir(blog_dir) if f.endswith('.html')])

# Generate blog entries
entries = []
for filename in files:
    filepath = os.path.join(blog_dir, filename)
    title = get_better_title(filepath)
    entry = f'            <li><a href="/blog/{filename}">{title}</a></li>'
    entries.append(entry)

# Join all entries with newlines
blog_section = "\n".join(entries)

print(blog_section)
print(f"\n---")
print(f"Total entries: {len(entries)}")
