# 🚀 GitHub Actions

> Automate, test, and deploy your code with GitHub's CI/CD platform

## 🎯 Overview

GitHub Actions is a powerful CI/CD platform that allows you to automate workflows directly in your GitHub repository. Build, test, and deploy your applications with customizable workflows triggered by GitHub events.

## 🏗️ Core Concepts

### Workflows

YAML files that define automated processes, stored in `.github/workflows/`

### Events

Triggers that start workflows (push, pull request, schedule, etc.)

### Jobs

Sets of steps that execute on the same runner

### Steps

Individual tasks within a job (actions or shell commands)

### Actions

Reusable units of code that perform specific tasks

### Runners

Servers that execute workflows (GitHub-hosted or self-hosted)

## 📁 Basic Structure

```
.github/
└── workflows/
    ├── ci.yml          # Continuous Integration
    ├── deploy.yml      # Deployment workflow
    ├── test.yml        # Testing workflow
    └── release.yml     # Release automation
```

## 🚀 Getting Started

### Basic Workflow Example

Create `.github/workflows/hello-world.yml`:

```yaml
name: Hello World

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  greet:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        
      - name: Say hello
        run: echo "Hello, World!"
        
      - name: Show environment
        run: |
          echo "Runner OS: ${{ runner.os }}"
          echo "GitHub Actor: ${{ github.actor }}"
          echo "Repository: ${{ github.repository }}"
```

### Workflow Triggers

```yaml
on:
  # Single event
  push:
  
  # Multiple events
  [push, pull_request]
  
  # Event with filters
  push:
    branches: [ main, develop ]
    paths: [ 'src/**', 'tests/**' ]
    
  # Scheduled workflows
  schedule:
    - cron: '0 2 * * 1-5'  # 2 AM, Monday-Friday
    
  # Manual trigger
  workflow_dispatch:
    inputs:
      environment:
        description: 'Environment to deploy'
        required: true
        default: 'staging'
        type: choice
        options:
          - staging
          - production
```

## 🛠️ Common Workflow Patterns

### 1. Node.js CI/CD

```yaml
name: Node.js CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        node-version: [16.x, 18.x, 20.x]
        
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js ${{ matrix.node-version }}
        uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
          cache: 'npm'
          
      - name: Install dependencies
        run: npm ci
        
      - name: Run linting
        run: npm run lint
        
      - name: Run tests
        run: npm test
        
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        
  build:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'
          cache: 'npm'
          
      - name: Install dependencies
        run: npm ci
        
      - name: Build application
        run: npm run build
        
      - name: Deploy to staging
        run: npm run deploy:staging
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
```

### 2. Python Application

```yaml
name: Python Application

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        python-version: ['3.8', '3.9', '3.10', '3.11']
        
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
          
      - name: Cache pip dependencies
        uses: actions/cache@v3
        with:
          path: ~/.cache/pip
          key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
          
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
          
      - name: Lint with flake8
        run: |
          flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
          flake8 . --count --exit-zero --max-complexity=10 --statistics
          
      - name: Test with pytest
        run: |
          pytest --cov=./ --cov-report=xml
          
      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
```

### 3. Docker Build & Deploy

```yaml
name: Docker Build and Deploy

on:
  push:
    branches: [ main ]
    tags: [ 'v*' ]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
      
    steps:
      - name: Checkout
        uses: actions/checkout@v4
        
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
        
      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
          
      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=ref,event=branch
            type=ref,event=pr
            type=semver,pattern={{version}}
            type=semver,pattern={{major}}.{{minor}}
            
      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: .
          platforms: linux/amd64,linux/arm64
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

### 4. Multi-Environment Deployment

```yaml
name: Multi-Environment Deploy

on:
  push:
    branches: [ main, develop ]
  workflow_dispatch:
    inputs:
      environment:
        description: 'Environment to deploy'
        required: true
        default: 'staging'
        type: choice
        options:
          - staging
          - production

jobs:
  deploy-staging:
    if: github.ref == 'refs/heads/develop' || (github.event_name == 'workflow_dispatch' && github.event.inputs.environment == 'staging')
    runs-on: ubuntu-latest
    environment: staging
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Staging
        run: |
          echo "Deploying to staging environment"
          # Add deployment commands
        env:
          STAGING_URL: ${{ secrets.STAGING_URL }}
          API_KEY: ${{ secrets.STAGING_API_KEY }}
          
  deploy-production:
    if: github.ref == 'refs/heads/main' || (github.event_name == 'workflow_dispatch' && github.event.inputs.environment == 'production')
    runs-on: ubuntu-latest
    environment: production
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Production
        run: |
          echo "Deploying to production environment"
          # Add deployment commands
        env:
          PRODUCTION_URL: ${{ secrets.PRODUCTION_URL }}
          API_KEY: ${{ secrets.PRODUCTION_API_KEY }}
```

## 🔐 Security & Secrets

### Managing Secrets

```yaml
# In your workflow
steps:
  - name: Deploy
    run: ./deploy.sh
    env:
      API_KEY: ${{ secrets.API_KEY }}
      DB_PASSWORD: ${{ secrets.DB_PASSWORD }}
```

**Best Practices:**
- Use repository secrets for sensitive data
- Use environment secrets for environment-specific values
- Never hardcode secrets in workflows
- Use `GITHUB_TOKEN` for GitHub API access
- Rotate secrets regularly

### OIDC Authentication

```yaml
permissions:
  id-token: write
  contents: read

steps:
  - name: Configure AWS credentials
    uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: arn:aws:iam::123456789012:role/my-github-actions-role
      aws-region: us-east-1
```

## 🎯 Advanced Features

### Matrix Builds

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest, macos-latest]
    node-version: [16, 18, 20]
    include:
      - os: ubuntu-latest
        node-version: 16
        extra-flag: '--legacy-peer-deps'
    exclude:
      - os: windows-latest
        node-version: 16
```

### Conditional Execution

```yaml
steps:
  - name: Run only on main branch
    if: github.ref == 'refs/heads/main'
    run: echo "This runs only on main"
    
  - name: Run on success
    if: success()
    run: echo "Previous steps succeeded"
    
  - name: Run on failure
    if: failure()
    run: echo "Previous steps failed"
    
  - name: Always run
    if: always()
    run: echo "This always runs"
```

### Reusable Workflows

**`.github/workflows/reusable-deploy.yml`:**
```yaml
name: Reusable Deploy

on:
  workflow_call:
    inputs:
      environment:
        required: true
        type: string
      version:
        required: false
        type: string
        default: 'latest'
    secrets:
      api-key:
        required: true

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: ${{ inputs.environment }}
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy
        run: |
          echo "Deploying version ${{ inputs.version }} to ${{ inputs.environment }}"
        env:
          API_KEY: ${{ secrets.api-key }}
```

**Using reusable workflow:**
```yaml
jobs:
  call-deploy:
    uses: ./.github/workflows/reusable-deploy.yml
    with:
      environment: 'production'
      version: 'v1.2.3'
    secrets:
      api-key: ${{ secrets.PRODUCTION_API_KEY }}
```

### Custom Actions

**action.yml:**
```yaml
name: 'Hello World Action'
description: 'Greet someone and record the time'
inputs:
  who-to-greet:
    description: 'Who to greet'
    required: true
    default: 'World'
outputs:
  time:
    description: 'The time we greeted you'
runs:
  using: 'node16'
  main: 'index.js'
```

## 📊 Monitoring & Debugging

### Workflow Status Badges

```markdown
![CI](https://github.com/username/repo/workflows/CI/badge.svg)
[![Deploy](https://github.com/username/repo/actions/workflows/deploy.yml/badge.svg)](https://github.com/username/repo/actions/workflows/deploy.yml)
```

### Debug Logging

```yaml
steps:
  - name: Debug information
    run: |
      echo "Event name: ${{ github.event_name }}"
      echo "Ref: ${{ github.ref }}"
      echo "SHA: ${{ github.sha }}"
      echo "Actor: ${{ github.actor }}"
    
  - name: Enable debug logging
    run: echo "ACTIONS_STEP_DEBUG=true" >> $GITHUB_ENV
```

### Artifacts & Reports

```yaml
steps:
  - name: Upload test results
    uses: actions/upload-artifact@v3
    if: always()
    with:
      name: test-results
      path: test-results.xml
      
  - name: Download artifacts
    uses: actions/download-artifact@v3
    with:
      name: test-results
      path: ./results
```

## 🔧 Optimization Tips

### Performance

1. **Use caching:**
   ```yaml
   - uses: actions/cache@v3
     with:
       path: ~/.npm
       key: ${{ runner.os }}-node-${{ hashFiles('**/package-lock.json') }}
   ```

2. **Minimize checkout depth:**
   ```yaml
   - uses: actions/checkout@v4
     with:
       fetch-depth: 1
   ```

3. **Use appropriate runners:**
   ```yaml
   runs-on: ubuntu-latest  # Fastest and cheapest
   # runs-on: windows-latest  # Use only when needed
   # runs-on: macos-latest    # Use only when needed
   ```

### Cost Optimization

- Use public repositories (free minutes)
- Optimize workflow triggers
- Use self-hosted runners for high-volume projects
- Cache dependencies effectively
- Use matrix builds efficiently

## 🛠️ Popular Actions

### Essential Actions

```yaml
# Checkout repository
- uses: actions/checkout@v4

# Setup programming languages
- uses: actions/setup-node@v4
- uses: actions/setup-python@v4
- uses: actions/setup-java@v3
- uses: actions/setup-go@v4

# Caching
- uses: actions/cache@v3

# Upload/Download artifacts
- uses: actions/upload-artifact@v3
- uses: actions/download-artifact@v3
```

### Third-Party Actions

```yaml
# Code quality
- uses: github/super-linter@v4
- uses: codecov/codecov-action@v3

# Security scanning
- uses: github/codeql-action/init@v2
- uses: aquasecurity/trivy-action@master

# Deployment
- uses: peaceiris/actions-gh-pages@v3
- uses: aws-actions/configure-aws-credentials@v4

# Notifications
- uses: 8398a7/action-slack@v3
```

## 📋 Best Practices

### Workflow Design

1. **Keep workflows focused** - One responsibility per workflow
2. **Use descriptive names** - Clear job and step names
3. **Fail fast** - Put quick checks first
4. **Use environments** - Separate staging and production
5. **Version your actions** - Pin to specific versions

### Security

1. **Principle of least privilege** - Minimal permissions
2. **Use secrets properly** - Never log secrets
3. **Review third-party actions** - Check action source code
4. **Pin action versions** - Use commit SHA for security
5. **Use CODEOWNERS** - Review workflow changes

### Maintenance

1. **Regular updates** - Keep actions updated
2. **Monitor workflows** - Set up failure notifications
3. **Document workflows** - Clear README and comments
4. **Test workflow changes** - Use feature branches
5. **Archive old workflows** - Remove unused workflows

## 🚨 Troubleshooting

### Common Issues

**Workflow not triggering:**
```yaml
# Check trigger conditions
on:
  push:
    paths: ['!docs/**']  # Excludes docs changes
```

**Permission errors:**
```yaml
permissions:
  contents: read
  packages: write
  pull-requests: write
```

**Secrets not available:**
```yaml
# Check environment settings
environment: production
```

**Action version conflicts:**
```yaml
# Pin to specific versions
- uses: actions/checkout@8e5e7e5ab8b370d6c329ec480221332ada57f0ab
```

### Debug Techniques

1. **Enable debug logging:**
   ```bash
   # Set repository secret
   ACTIONS_STEP_DEBUG = true
   ```

2. **Use tmate for SSH debugging:**
   ```yaml
   - name: Setup tmate session
     uses: mxschmitt/action-tmate@v3
   ```

3. **Add debug outputs:**
   ```yaml
   - name: Debug environment
     run: env | sort
   ```

## 📚 Resources

### Official Documentation

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Workflow Syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)

### Learning Resources

- [GitHub Actions Tutorial](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions)
- [Awesome GitHub Actions](https://github.com/sdras/awesome-actions)
- [GitHub Actions Examples](https://github.com/actions/starter-workflows)

### Tools & Utilities

- **act**: Run GitHub Actions locally
- **GitHub CLI**: Manage workflows from command line
- **VS Code Extension**: GitHub Actions extension
- **Action Validator**: Validate workflow syntax

## 🎯 Quick Start Checklist

- [ ] Create `.github/workflows/` directory
- [ ] Set up basic CI workflow
- [ ] Configure necessary secrets
- [ ] Add status badges to README
- [ ] Set up branch protection rules
- [ ] Configure environments (staging/production)
- [ ] Add deployment workflows
- [ ] Set up monitoring and notifications

---

*See also: [Docker](../containerization/docker/) | [AWS](../aws/) | [Infrastructure](../infrastructure/) | [Linting](../../tools/linting/)*