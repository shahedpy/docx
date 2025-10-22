# GitHub Pages Deployment

This repository is configured to automatically deploy Sphinx documentation to GitHub Pages.

## How it works

1. **Automatic Deployment**: Every push to the `main` branch triggers the GitHub Actions workflow that builds and deploys the documentation.

2. **Workflow File**: The deployment is configured in `.github/workflows/deploy-docs.yml`

3. **Build Process**: 
   - Sets up Python environment
   - Installs dependencies from `requirements.txt`
   - Builds Sphinx documentation using `make html`
   - Deploys to GitHub Pages

## Accessing the Documentation

Once deployed, your documentation will be available at:
`https://shahedpy.github.io/docx/`

## Manual Setup Required

To enable GitHub Pages for this repository:

1. Go to your repository on GitHub
2. Navigate to **Settings** → **Pages**
3. Under **Source**, select **GitHub Actions**
4. The documentation will be automatically deployed on the next push to `main`

## Local Development

To build the documentation locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Build documentation
make html

# View the built documentation
open build/html/index.html
```

## Customization

- Edit `source/conf.py` to customize Sphinx settings
- Add new documentation files to the `source/` directory
- Update the theme or add extensions as needed