#!/bin/bash

# Repository Organization Validation Script
# Checks for common organizational issues after reorganization

echo "🔍 Repository Organization Validation"
echo "====================================="

# Check for consistent naming (kebab-case)
echo ""
echo "📏 Checking naming conventions..."
find . -maxdepth 1 -type d ! -name ".*" ! -name "scripts" | while read dir; do
    dirname=$(basename "$dir")
    if [[ "$dirname" == *"_"* ]]; then
        echo "⚠️  Warning: Directory '$dirname' uses underscores (should be kebab-case)"
    fi
done

# Check for README files in main sections
echo ""
echo "📚 Checking for README files..."
main_sections=("tools" "networking" "systems" "resources" "professional" "data-analysis")
for section in "${main_sections[@]}"; do
    if [ -d "$section" ]; then
        if [ -f "$section/README.md" ]; then
            echo "✅ $section/README.md exists"
        else
            echo "❌ Missing $section/README.md"
        fi
    else
        echo "❌ Section '$section' not found"
    fi
done

# Check for orphaned files (common after reorganization)
echo ""
echo "🔍 Checking for potential orphaned content..."
if [ -d "others" ]; then
    echo "⚠️  'others/' directory still exists - content may need reorganization"
fi

if [ -d "server-side" ]; then
    echo "⚠️  'server-side/' directory still exists - should be moved to devops/infrastructure/"
fi

# Count total directories for metrics
echo ""
echo "📊 Repository metrics..."
total_dirs=$(find . -type d ! -path "./.git*" | wc -l)
readme_count=$(find . -name "README.md" | wc -l)
echo "📁 Total directories: $total_dirs"
echo "📄 README files: $readme_count"

echo ""
echo "✅ Organization validation complete!"
echo "💡 Run this script periodically to maintain organization standards"
