#!/usr/bin/env python3
"""
Documentation Quality Checker
Validates markdown files for consistency, completeness, and best practices
"""

import os
import re
from pathlib import Path
import argparse
from typing import List, Dict, Tuple

class DocumentationChecker:
    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        self.issues = []
        
    def check_file(self, file_path: str) -> List[Dict]:
        """Check a single markdown file for issues."""
        file_issues = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.split('\n')
                
            # Check for required elements
            file_issues.extend(self._check_structure(content, file_path))
            file_issues.extend(self._check_headings(lines, file_path))
            file_issues.extend(self._check_links(content, file_path))
            file_issues.extend(self._check_code_blocks(content, file_path))
            
        except Exception as e:
            file_issues.append({
                'file': file_path,
                'type': 'error',
                'message': f"Error reading file: {e}",
                'line': 0
            })
        
        return file_issues
    
    def _check_structure(self, content: str, file_path: str) -> List[Dict]:
        """Check basic file structure."""
        issues = []
        
        # Check if file has a main heading
        if not re.search(r'^#\s+', content, re.MULTILINE):
            issues.append({
                'file': file_path,
                'type': 'warning',
                'message': 'No main heading (H1) found',
                'line': 1
            })
        
        # Check for very short files (likely incomplete)
        if len(content.strip()) < 50:
            issues.append({
                'file': file_path,
                'type': 'warning',
                'message': 'File appears to be very short or incomplete',
                'line': 1
            })
        
        return issues
    
    def _check_headings(self, lines: List[str], file_path: str) -> List[Dict]:
        """Check heading structure and hierarchy."""
        issues = []
        heading_levels = []
        
        for i, line in enumerate(lines, 1):
            if line.strip().startswith('#'):
                # Count heading level
                level = len(re.match(r'^#+', line.strip()).group())
                heading_levels.append((level, i))
                
                # Check for heading without space
                if not re.match(r'^#+\s+', line.strip()):
                    issues.append({
                        'file': file_path,
                        'type': 'style',
                        'message': 'Heading should have space after #',
                        'line': i
                    })
        
        # Check heading hierarchy
        for i in range(1, len(heading_levels)):
            current_level, current_line = heading_levels[i]
            prev_level, _ = heading_levels[i-1]
            
            # Skip more than one level
            if current_level > prev_level + 1:
                issues.append({
                    'file': file_path,
                    'type': 'style',
                    'message': f'Heading hierarchy skip detected (from H{prev_level} to H{current_level})',
                    'line': current_line
                })
        
        return issues
    
    def _check_links(self, content: str, file_path: str) -> List[Dict]:
        """Check for link issues."""
        issues = []
        
        # Find all markdown links
        link_pattern = r'\[([^\]]*)\]\(([^)]+)\)'
        for match in re.finditer(link_pattern, content):
            text, url = match.groups()
            line_num = content[:match.start()].count('\n') + 1
            
            # Check for empty link text
            if not text.strip():
                issues.append({
                    'file': file_path,
                    'type': 'warning',
                    'message': 'Empty link text',
                    'line': line_num
                })
            
            # Check for suspicious URLs
            if url.strip() == '':
                issues.append({
                    'file': file_path,
                    'type': 'warning',
                    'message': 'Empty link URL',
                    'line': line_num
                })
        
        return issues
    
    def _check_code_blocks(self, content: str, file_path: str) -> List[Dict]:
        """Check code block formatting."""
        issues = []
        
        # Find unmatched code fences
        fences = re.finditer(r'^```', content, re.MULTILINE)
        fence_count = len(list(fences))
        
        if fence_count % 2 != 0:
            issues.append({
                'file': file_path,
                'type': 'error',
                'message': 'Unmatched code fences (``` blocks)',
                'line': 0
            })
        
        return issues
    
    def check_directory_structure(self) -> List[Dict]:
        """Check overall directory structure."""
        issues = []
        
        # Check for directories without README
        for root, dirs, files in os.walk(self.root_dir):
            # Skip hidden directories
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            # Skip if this is the root directory
            if root == self.root_dir:
                continue
                
            # Check if directory has content but no README
            has_content = len(files) > 0 or len(dirs) > 0
            has_readme = 'README.md' in files
            
            if has_content and not has_readme:
                rel_path = os.path.relpath(root, self.root_dir)
                issues.append({
                    'file': rel_path,
                    'type': 'suggestion',
                    'message': 'Directory has content but no README.md',
                    'line': 0
                })
        
        return issues
    
    def run_checks(self) -> Dict:
        """Run all checks and return results."""
        results = {
            'files_checked': 0,
            'issues': [],
            'summary': {}
        }
        
        # Check individual files
        for root, dirs, files in os.walk(self.root_dir):
            # Skip hidden directories
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for file in files:
                if file.endswith('.md'):
                    file_path = os.path.join(root, file)
                    results['files_checked'] += 1
                    file_issues = self.check_file(file_path)
                    results['issues'].extend(file_issues)
        
        # Check directory structure
        dir_issues = self.check_directory_structure()
        results['issues'].extend(dir_issues)
        
        # Generate summary
        issue_types = {}
        for issue in results['issues']:
            issue_type = issue['type']
            issue_types[issue_type] = issue_types.get(issue_type, 0) + 1
        
        results['summary'] = issue_types
        
        return results

def main():
    parser = argparse.ArgumentParser(description='Check documentation quality')
    parser.add_argument('--root', default='.', help='Root directory to check')
    parser.add_argument('--verbose', '-v', action='store_true', help='Show detailed output')
    parser.add_argument('--type', choices=['error', 'warning', 'style', 'suggestion'], 
                       help='Filter by issue type')
    args = parser.parse_args()
    
    checker = DocumentationChecker(args.root)
    results = checker.run_checks()
    
    print(f"📋 Documentation Quality Report")
    print(f"{'='*50}")
    print(f"Files checked: {results['files_checked']}")
    print(f"Total issues: {len(results['issues'])}")
    
    if results['summary']:
        print(f"\nIssue Summary:")
        for issue_type, count in results['summary'].items():
            emoji = {'error': '❌', 'warning': '⚠️', 'style': '💅', 'suggestion': '💡'}
            print(f"  {emoji.get(issue_type, '•')} {issue_type.title()}: {count}")
    
    if results['issues'] and args.verbose:
        print(f"\nDetailed Issues:")
        print(f"{'-'*50}")
        
        for issue in results['issues']:
            if args.type and issue['type'] != args.type:
                continue
                
            emoji = {'error': '❌', 'warning': '⚠️', 'style': '💅', 'suggestion': '💡'}
            rel_path = os.path.relpath(issue['file'], args.root)
            line_info = f":{issue['line']}" if issue['line'] > 0 else ""
            print(f"{emoji.get(issue['type'], '•')} {rel_path}{line_info}")
            print(f"    {issue['message']}")
    
    # Exit with appropriate code
    error_count = results['summary'].get('error', 0)
    if error_count > 0:
        print(f"\n❌ Found {error_count} errors that should be fixed.")
        exit(1)
    else:
        print(f"\n✅ No critical errors found!")

if __name__ == '__main__':
    main()
