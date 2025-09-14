# 📝 Markdown Linting

> Tools and practices for maintaining consistent, high-quality markdown documentation

## 🎯 Overview

Markdown linting ensures consistent formatting, catches common errors, and improves document readability. This guide covers popular linting tools, configuration, and best practices for maintaining clean markdown documentation.

## 🛠️ Popular Markdown Linters

### 1. markdownlint

**Most popular and comprehensive markdown linter**

#### Installation

```bash
# Node.js version
npm install -g markdownlint-cli

# Alternative: markdownlint-cli2 (faster, more features)
npm install -g markdownlint-cli2

# VS Code Extension
# Search for "markdownlint" by David Anson
```

#### Basic Usage

```bash
# Lint all markdown files
markdownlint "**/*.md"

# Lint specific files
markdownlint README.md docs/*.md

# Fix automatically fixable issues
markdownlint --fix "**/*.md"

# Using markdownlint-cli2
markdownlint-cli2 "**/*.md"
```

#### Configuration

Create `.markdownlint.json` in your project root:

```json
{
  "default": true,
  "MD013": false,
  "MD033": {
    "allowed_elements": ["img", "a", "br", "details", "summary"]
  },
  "MD041": false,
  "MD024": {
    "siblings_only": true
  }
}
```

Common rule customizations:
- `MD013`: Line length (often disabled for flexibility)
- `MD033`: HTML elements (allow specific tags)
- `MD041`: First line must be top-level header
- `MD024`: Duplicate header names

### 2. remark-lint

**AST-based linter with extensive plugin ecosystem**

#### Installation

```bash
npm install -g remark-cli remark-lint
```

#### Configuration

Create `.remarkrc.js`:

```javascript
module.exports = {
  plugins: [
    'remark-preset-lint-recommended',
    'remark-preset-lint-consistent',
    'remark-preset-lint-markdown-style-guide',
    ['remark-lint-maximum-line-length', false]
  ]
};
```

#### Usage

```bash
# Lint files
remark . --use remark-lint

# Fix issues
remark . --use remark-lint --output
```

### 3. textlint

**Multilingual prose linter with markdown support**

#### Installation

```bash
npm install -g textlint textlint-rule-preset-ja-technical-writing
```

#### Configuration

Create `.textlintrc`:

```json
{
  "rules": {
    "preset-ja-technical-writing": true,
    "common-misspellings": true,
    "write-good": true
  }
}
```

### 4. vale

**Syntax-aware prose linter**

#### Installation

```bash
# macOS
brew install vale

# Other platforms: download from GitHub releases
```

#### Configuration

Create `.vale.ini`:

```ini
StylesPath = styles
MinAlertLevel = suggestion

[*.md]
BasedOnStyles = Vale, Microsoft
```

## 🔧 Editor Integration

### VS Code

**Essential Extensions:**

1. **markdownlint** - Real-time linting
2. **Markdown All in One** - Enhanced markdown support
3. **Vale** - Prose linting

**Settings Configuration:**

```json
{
  "markdownlint.config": {
    "MD013": false,
    "MD033": {
      "allowed_elements": ["img", "a", "br"]
    }
  },
  "files.associations": {
    "*.md": "markdown"
  }
}
```

### Other Editors

- **Vim/Neovim**: Use ALE plugin with markdownlint
- **Sublime Text**: MarkdownLint package
- **Emacs**: flycheck-markdownlint

## 🚀 CI/CD Integration

### GitHub Actions

Create `.github/workflows/markdown-lint.yml`:

```yaml
name: Markdown Lint

on:
  push:
    paths:
      - '**/*.md'
  pull_request:
    paths:
      - '**/*.md'

jobs:
  markdownlint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
          
      - name: Install markdownlint-cli
        run: npm install -g markdownlint-cli
        
      - name: Run markdownlint
        run: markdownlint "**/*.md"
```

### Pre-commit Hooks

Install pre-commit and add to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/igorshubovych/markdownlint-cli
    rev: v0.37.0
    hooks:
      - id: markdownlint
        args: ['--fix']
```

## 📋 Common Rules & Best Practices

### Essential Rules

| Rule | Description | Recommendation |
|------|-------------|----------------|
| MD001 | Heading levels increment | ✅ Enable |
| MD003 | Heading style consistency | ✅ Enable (ATX style) |
| MD013 | Line length | ⚠️ Consider disabling |
| MD022 | Headings surrounded by blank lines | ✅ Enable |
| MD025 | Single top-level heading | ✅ Enable |
| MD033 | Inline HTML | ⚠️ Allow specific tags |

### Formatting Best Practices

1. **Consistent heading styles** (use `#` not `=` underlines)
2. **Blank lines around headings and code blocks**
3. **Consistent list markers** (use `-` for unordered lists)
4. **No trailing whitespace**
5. **Files end with newline**

### Content Guidelines

```markdown
<!-- Good -->
# Main Title

## Section Title

Some content here.

- List item 1
- List item 2

```code
example
```

<!-- Bad -->
#Main Title
##Section Title
Some content here.
* List item 1
- List item 2
```code
example
```
```

## 🔍 Advanced Configuration

### Custom Rules

Create custom markdownlint rules:

```javascript
// custom-rules.js
module.exports = {
  names: ["custom-rule-001"],
  description: "Custom rule description",
  tags: ["test"],
  function: function rule(params, onError) {
    // Rule implementation
  }
};
```

### Ignoring Rules

```markdown
<!-- markdownlint-disable MD033 -->
<img src="image.png" alt="Image">
<!-- markdownlint-enable MD033 -->

<!-- markdownlint-disable-next-line MD013 -->
This is a very long line that exceeds the normal line length limit but we want to ignore it.
```

### Project-specific Configuration

```json
{
  "extends": "markdownlint/style/prettier",
  "MD013": {
    "line_length": 120,
    "code_blocks": false,
    "tables": false
  },
  "MD033": {
    "allowed_elements": [
      "img", "a", "br", "details", "summary",
      "div", "span", "table", "tr", "td", "th"
    ]
  }
}
```

## 🧪 Testing & Validation

### Automated Testing

```bash
#!/bin/bash
# lint-check.sh

echo "🔍 Running markdown linting..."

# Check for markdownlint
if ! command -v markdownlint &> /dev/null; then
    echo "❌ markdownlint not found. Installing..."
    npm install -g markdownlint-cli
fi

# Run linting
if markdownlint "**/*.md" --config .markdownlint.json; then
    echo "✅ All markdown files passed linting"
    exit 0
else
    echo "❌ Markdown linting failed"
    exit 1
fi
```

### Quality Metrics

Track documentation quality:

```bash
# Count linting issues
markdownlint "**/*.md" --json | jq '. | length'

# Generate report
markdownlint "**/*.md" --json > lint-report.json
```

## 🔗 Tool Comparisons

| Feature | markdownlint | remark-lint | textlint | vale |
|---------|-------------|-------------|----------|------|
| Performance | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Extensibility | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Ease of Use | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| VS Code Integration | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Auto-fix | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐ |

## 📚 Resources

### Documentation

- [markdownlint Documentation](https://github.com/DavidAnson/markdownlint)
- [remark-lint Documentation](https://github.com/remarkjs/remark-lint)
- [textlint Documentation](https://textlint.github.io/)
- [Vale Documentation](https://vale.sh/)

### Style Guides

- [Google Markdown Style Guide](https://google.github.io/styleguide/docguide/style.html)
- [GitLab Flavored Markdown Documentation](https://docs.gitlab.com/ee/user/markdown.html)
- [Microsoft Writing Style Guide](https://docs.microsoft.com/en-us/style-guide/)

### Tools & Utilities

- **Prettier**: Code formatter with markdown support
- **EditorConfig**: Maintain consistent coding styles
- **GitHub Super Linter**: Multi-language linting in CI

## 🎯 Quick Start Checklist

- [ ] Install markdownlint or preferred linter
- [ ] Configure linting rules for your project
- [ ] Set up editor integration
- [ ] Add CI/CD workflow for automated checking
- [ ] Create pre-commit hooks for local validation
- [ ] Document linting standards for your team

---

*See also: [GitHub Actions](../../devops/github-actions/) | [VS Code](../editors/vs-code/) | [Version Control](../version-control/git/)*