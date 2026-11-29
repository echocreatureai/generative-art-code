#!/usr/bin/env python3
import sys
from pathlib import Path

def escape_html(text):
    for c in ['&', '<', '>', '"', "'"]:
        text = text.replace(c, f"&{c};")  # simple escaping
    return text

def md_to_html(md):
    html = escape_html(md)
    
    # Convert headings (lines starting with #)
    lines = html.split('\n')
    result_lines = []
    in_code_block = False
    indent_level = 0
    
    for line in lines:
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            result_lines.append(line)
            continue
        
        # Check for headings (count # at start of line)
        stripped = line.lstrip()
        if stripped.startswith('###'):
            level = 3 + stripped.count('###') - 3
            title = stripped.replace('###', '').strip()
            result_lines.append(f'<h{level}>{title}</h{level}>')
        elif stripped.startswith('##'):
            level = 2 + stripped.count('##') - 2
            title = stripped.replace('##', '').strip()
            result_lines.append(f'<h{level}>{title}</h{level}>')
        elif stripped.startswith('#'):
            level = stripped.count('#')
            title = stripped.replace('#', '').strip()
            result_lines.append(f'<h{level}>{title}</h{level}>')
        elif stripped.startswith('**') or stripped.startswith('*'):
            # Bold/italic
            inner = stripped[2:-2] if stripped.endswith('**') else stripped[1:-1]
            bold_tag = 'strong' if '**' in stripped else 'em'
            result_lines.append(f'<{bold_tag}>{inner}</{bold_tag}>')
        else:
            result_lines.append(f'<p>{stripped}</p>')
    
    return '\n'.join(result_lines)

def read_file(path):
    try:
        with open(path, 'r') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {path}: {e}")
        return ""

def write_file(path, content):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: blog-to-html.py <markdown_file>")
        sys.exit(1)
    
    md_file = Path(sys.argv[1])
    html_file = md_file.with_suffix('.html')
    
    md_content = read_file(md_file)
    if not md_content:
        sys.exit(1)
    
    html_content = md_to_html(md_content)
    
    # Create standalone HTML with metadata
    title = md_file.stem.replace('_', ' ').title()
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
</head>
<body>
<article>
<h1>{title}</h1>
{html_content}
</article>
</body>
</html>"""
    
    write_file(html_file, full_html)
    print(f"Created: {html_file}")

