#!/bin/bash

# Development Scripts for Documentation Repository

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

echo_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

echo_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

echo_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Function to check documentation quality
check_quality() {
    echo_info "Checking documentation quality..."
    python3 scripts/check_quality.py --verbose
    echo_success "Quality check completed"
}

# Function to generate table of contents
generate_toc() {
    echo_info "Generating table of contents..."
    python3 scripts/generate_toc.py --check-links
    echo_success "TOC generation completed"
}

# Function to fix common markdown issues
fix_markdown() {
    echo_info "Fixing common markdown issues..."
    
    # Fix trailing spaces
    find . -name "*.md" -not -path "./.git/*" -exec sed -i '' 's/[[:space:]]*$//' {} \;
    
    # Ensure files end with newline
    find . -name "*.md" -not -path "./.git/*" -exec sed -i '' -e '$a\' {} \;
    
    echo_success "Markdown fixes applied"
}

# Function to validate directory structure
validate_structure() {
    echo_info "Validating repository structure..."
    
    # Check for main directories
    required_dirs=(
        "frontend" "backend" "devops" "programming" 
        "computer-science" "tools" "data-analysis"
    )
    
    for dir in "${required_dirs[@]}"; do
        if [[ ! -d "$dir" ]]; then
            echo_error "Missing required directory: $dir"
            return 1
        fi
    done
    
    # Check for README files in main directories
    for dir in "${required_dirs[@]}"; do
        if [[ ! -f "$dir/README.md" ]]; then
            echo_warning "Missing README.md in: $dir"
        fi
    done
    
    echo_success "Structure validation completed"
}

# Function to setup development environment
setup() {
    echo_info "Setting up development environment..."
    
    # Make scripts executable
    chmod +x scripts/*.py
    chmod +x dev.sh
    
    # Check if Python is available
    if ! command -v python3 &> /dev/null; then
        echo_error "Python 3 is required but not installed"
        exit 1
    fi
    
    echo_success "Development environment setup completed"
}

# Function to validate all documentation
validate() {
    echo_info "Running full validation..."
    
    check_quality
    generate_toc
    
    # Count files
    md_files=$(find . -name "*.md" -not -path "./.git/*" | wc -l | tr -d ' ')
    readme_files=$(find . -name "README.md" -not -path "./.git/*" | wc -l | tr -d ' ')
    
    echo_info "📊 Repository Statistics:"
    echo "  - Total markdown files: $md_files"
    echo "  - README files: $readme_files"
    echo "  - Directories with README: $(echo "scale=1; $readme_files * 100 / $(find . -type d -not -path "./.git/*" | wc -l | tr -d ' ')" | bc)%"
    
    echo_success "Validation completed"
}

# Function to show help
show_help() {
    echo "📚 Documentation Repository Development Scripts"
    echo ""
    echo "Usage: ./dev.sh [command]"
    echo ""
    echo "Commands:"
    echo "  setup       Set up development environment"
    echo "  check       Check documentation quality"
    echo "  toc         Generate table of contents"
    echo "  fix         Fix common markdown issues"
    echo "  validate    Run full validation suite"
    echo "  help        Show this help message"
    echo ""
    echo "Examples:"
    echo "  ./dev.sh setup"
    echo "  ./dev.sh validate"
    echo "  ./dev.sh check"
}

# Main script logic
case "${1:-help}" in
    setup)
        setup
        ;;
    check)
        check_quality
        ;;
    toc)
        generate_toc
        ;;
    fix)
        fix_markdown
        ;;
    validate)
        validate
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo_error "Unknown command: $1"
        show_help
        exit 1
        ;;
esac
