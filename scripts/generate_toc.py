#!/usr/bin/env python3
"""
Table of Contents Generator for Documentation Repository
Automatically generates TOC for README files and validates links
"""

import os
import re
from pathlib import Path
import argparse

def generate_toc_entry(file_path, base_path):
    """Generate a TOC entry for a given file."""
    relative_path = os.path.relpath(file_path, base_path)
    
    # Extract title from README.md
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Look for the first heading
            match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            if match:
                title = match.group(1).strip()
            else:
                # Fallback to directory name
                title = os.path.basename(os.path.dirname(file_path)).replace('_', ' ').title()
    except Exception:
        title = os.path.basename(os.path.dirname(file_path)).replace('_', ' ').title()
    
    return f"- [{title}]({relative_path})"

def find_readme_files(root_dir):
    """Find all README.md files in the repository."""
    readme_files = []
    for root, dirs, files in os.walk(root_dir):
        # Skip hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        
        if 'README.md' in files:
            readme_path = os.path.join(root, 'README.md')
            readme_files.append(readme_path)
    
    return sorted(readme_files)

def check_broken_links(content, base_dir):
    """Check for broken internal links in markdown content."""
    broken_links = []
    
    # Find markdown links
    link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    matches = re.findall(link_pattern, content)
    
    for text, url in matches:
        # Skip external links
        if url.startswith(('http://', 'https://', 'mailto:')):
            continue
        
        # Skip anchors
        if url.startswith('#'):
            continue
            
        # Convert relative path to absolute
        if url.startswith('/'):
            url = url[1:]  # Remove leading slash
        
        target_path = os.path.join(base_dir, url)
        
        # Check if file or directory exists
        if not os.path.exists(target_path):
            broken_links.append(url)
    
    return broken_links

def main():
    parser = argparse.ArgumentParser(description='Generate TOC and validate links')
    parser.add_argument('--root', default='.', help='Root directory to scan')
    parser.add_argument('--check-links', action='store_true', help='Check for broken links')
    args = parser.parse_args()
    
    root_dir = os.path.abspath(args.root)
    
    print(f"📚 Scanning documentation in: {root_dir}")
    
    # Find all README files
    readme_files = find_readme_files(root_dir)
    
    print(f"\n📄 Found {len(readme_files)} README files:")
    
    # Generate TOC
    toc_entries = []
    broken_links_total = []
    
    for readme_file in readme_files:
        # Skip the main README
        if os.path.basename(os.path.dirname(readme_file)) == os.path.basename(root_dir):
            continue
            
        toc_entry = generate_toc_entry(readme_file, root_dir)
        toc_entries.append(toc_entry)
        
        if args.check_links:
            try:
                with open(readme_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    broken_links = check_broken_links(content, os.path.dirname(readme_file))
                    if broken_links:
                        broken_links_total.extend([(readme_file, link) for link in broken_links])
            except Exception as e:
                print(f"⚠️  Error reading {readme_file}: {e}")
    
    # Print TOC
    print("\n📋 Generated Table of Contents:")
    print("```markdown")
    for entry in toc_entries:
        print(entry)
    print("```")
    
    # Print broken links if checking
    if args.check_links:
        if broken_links_total:
            print(f"\n❌ Found {len(broken_links_total)} broken links:")
            for file_path, broken_link in broken_links_total:
                rel_path = os.path.relpath(file_path, root_dir)
                print(f"  - {rel_path}: {broken_link}")
        else:
            print("\n✅ No broken links found!")
    
    print(f"\n📊 Summary:")
    print(f"  - Total README files: {len(readme_files)}")
    print(f"  - TOC entries generated: {len(toc_entries)}")
    if args.check_links:
        print(f"  - Broken links: {len(broken_links_total)}")

if __name__ == '__main__':
    main()
