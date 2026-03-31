# DOCX

> A comprehensive collection of programming resources, tutorials, and references across software engineering, computer science, and modern AI.

## Quick Start

- Start with [Frontend Development](frontend/README.md) for UI, web apps, and mobile interfaces.
- Start with [Backend Development](backend/README.md) for APIs, databases, and server-side frameworks.
- Start with [Artificial Intelligence](ai/README.md) for LLMs, RAG, embeddings, and agentic systems.
- Start with [DevOps & Infrastructure](devops/README.md) for CI/CD, deployment, and cloud topics.
- Browse the complete folder map in [STRUCTURE.md](STRUCTURE.md).

## Main Categories

| Category | Focus Area | Entry Point |
|----------|------------|-------------|
| Frontend Development | Web UI, frameworks, components, and mobile tooling | [frontend/README.md](frontend/README.md) |
| Backend Development | APIs, auth, frameworks, SQL, and data layers | [backend/README.md](backend/README.md) |
| Artificial Intelligence | LLM, RAG, embeddings, multi-agent, and optimization | [ai/README.md](ai/README.md) |
| DevOps & Infrastructure | CI/CD, cloud, containers, and server operations | [devops/README.md](devops/README.md) |
| Programming | Language guides, OOP, naming conventions, and practice | [programming/README.md](programming/README.md) |
| Computer Science | DSA, OS, design patterns, math, and systems design | [computer-science/README.md](computer-science/README.md) |
| Cybersecurity | Crypto, pentesting, password security, network security | [cybersecurity/README.md](cybersecurity/README.md) |
| Networking | Protocols, OSI, web technologies, and common ports | [networking/README.md](networking/README.md) |
| Data Analysis | Data processing and notebook-based workflows | [data-analysis/README.md](data-analysis/README.md) |
| Systems | Linux fundamentals and system-level administration | [systems/README.md](systems/README.md) |
| Tools & Utilities | Git, VS Code, linting, productivity, and development tooling | [tools/README.md](tools/README.md) |
| Professional Development | Project ideas, skills growth, and collaboration | [professional/README.md](professional/README.md) |
| Resources | Templates, tips, assets, and supplementary references | [resources/README.md](resources/README.md) |

## Learning Paths

### Frontend Path

1. [frontend/languages](frontend/languages/)
2. [frontend/frameworks](frontend/frameworks/)
3. [frontend/components](frontend/components/)
4. [frontend/web](frontend/web/)

### Backend Path

1. [backend/api](backend/api/)
2. [backend/django](backend/django/)
3. [backend/drf](backend/drf/)
4. [backend/postgres](backend/postgres/)

### DevOps Path

1. [devops/containerization](devops/containerization/)
2. [devops/github-actions](devops/github-actions/)
3. [devops/infrastructure](devops/infrastructure/)
4. [devops/aws](devops/aws/)

### AI Path

1. [ai/llm](ai/llm/)
2. [ai/embeddings](ai/embeddings/)
3. [ai/rag](ai/rag/)
4. [ai/multi-agent](ai/multi-agent/)

### Security Path

1. [cybersecurity/cryptography](cybersecurity/cryptography/)
2. [cybersecurity/network-security](cybersecurity/network-security/)
3. [cybersecurity/penetration-testing](cybersecurity/penetration-testing/)
4. [cybersecurity/password-cracking](cybersecurity/password-cracking/)

## Navigation & Contribution

- Contribution guidelines: [CONTRIBUTING.md](CONTRIBUTING.md)
- Growth priorities and upcoming topics: [ROADMAP.md](ROADMAP.md)
- Sphinx source docs: [source](source/)
- Generated docs output: [build/html](build/html)

## Additional / Emerging

- [graphics](graphics/) for visual design and assets.
- [sip](sip/) for Session Initiation Protocol and VoIP resources.

## Documentation Generation

```bash
make html
make singlehtml
make epub
make mobi
make json
make xml
make text
make man
make info
make latexpdf
```

## Run Local Documentation Server

```bash
python -m http.server 8000 --directory build/html
```
