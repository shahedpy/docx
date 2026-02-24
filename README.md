# DOCX

> A comprehensive collection of programming resources, tutorials, and documentation covering web development, software engineering, and computer science fundamentals.

## 🎨 Frontend Development

| Technology | Description | Resources |
|------------|-------------|-----------|
| **[JavaScript](frontend/languages/javascript/)** | Modern JS concepts and frameworks | ES6+, DOM manipulation, async programming |
| **[React](frontend/frameworks/react/)** | Component-based UI development | Hooks, state management, routing |
| **[Angular](frontend/frameworks/angular/)** | Full-featured framework | Components, services, routing |
| **[Flutter](frontend/flutter/)** | Cross-platform mobile development | Dart, widgets, state management |
| **[HTML/CSS](frontend/languages/html/)** | Web fundamentals | Semantic HTML, responsive design |
| **[Android](frontend/android/)** | Native Android development | Java/Kotlin, UI components |

## ⚡ Backend Development

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Django](backend/django/)** | Python web framework | Models, views, templates, REST APIs |
| **[PostgreSQL](backend/postgres/)** | Relational database | Queries, optimization, administration |
| **[Laravel](backend/laravel/)** | PHP framework | MVC, Eloquent ORM, authentication |
| **[APIs](backend/api/)** | API development | REST, JSON, authentication |

## 🔧 DevOps & Infrastructure

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[GitHub Actions](devops/github-actions/)** | CI/CD automation and workflows | Workflows, jobs, actions, deployment |
| **[Docker](devops/containerization/)** | Containerization and orchestration | Images, containers, Docker Compose |
| **[AWS](devops/aws/)** | Cloud services and deployment | EC2, S3, Lambda, networking |
| **[Infrastructure](devops/infrastructure/)** | Server configuration and deployment | Nginx, server setup, automation |
| **[Linux](systems/linux/)** | System administration and commands | Command line, permissions, processes |

## 💻 Programming Languages

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Python](programming/languages/python/)** | General purpose programming, data science||
| **[Java](programming/languages/java/)** | Enterprise development and Android||
| **[C Programming](programming/languages/c/)** | System programming fundamentals||
| **[Programming Fundamentals](programming/)** | Core concepts, operators, and best practices||
| **[Naming Conventions](programming/naming_conventions.md)** | Code style standards||

## 🎓 Computer Science


| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Data Structures & Algorithms](computer-science/dsa/)** | Fundamental CS concepts and complexity analysis ||
| **[Operating Systems](computer-science/os/)** | OS concepts and system programming ||
| **[Design Patterns](computer-science/design-patterns/)** | Architectural and behavioral patterns ||
| **[Mathematics](computer-science/mathematics/)** | Mathematical foundations for computing ||
| **[System Analysis & Design](computer-science/system_analysis_and_design/)** | SDLC and architecture ||
| **[CS Fundamentals](computer-science/)** | Comprehensive computer science topics ||

## 📊 Data Analysis

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Pandas](data-analysis/pandas/)** | Data manipulation and analysis ||
| **[Jupyter](data-analysis/tools/jupyter/)** | Interactive computing environments ||

## 🤖 Artificial Intelligence

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Large Language Models](ai/#-large-language-models-llm)** | Neural networks for text understanding | GPT, BERT, Transformers, fine-tuning |
| **[Vector Databases](ai/#-vector-databases)** | High-dimensional data storage | Embeddings, similarity search, Pinecone, Chroma |
| **[RAG Systems](ai/#-rag-retrieval-augmented-generation)** | Retrieval-augmented generation | Knowledge retrieval, context injection |
| **[Agentic AI](ai/#-agentic-ai)** | Autonomous AI systems | Decision making, action execution, learning |
| **[Model Architectures](ai/)** | Advanced AI architectures | MoE, reasoning models, context protocols |

## 🔒 Cybersecurity

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Password Security](cybersecurity/password-cracking/)** | Password assessment tools | Brutus, John the Ripper, Hydra, Aircrack-ng |
| **[Penetration Testing](cybersecurity/penetration-testing/)** | Security assessment methodologies | OWASP, NIST, vulnerability scanning |
| **[Network Security](cybersecurity/network-security/)** | Network protection strategies | Firewalls, IDS/IPS, VPN, monitoring |
| **[Cryptography](cybersecurity/cryptography/)** | Encryption and security protocols | AES, RSA, TLS/SSL, digital signatures |

## 🌐 Networking

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[HTTP](networking/protocols/http.md)** | Web protocol fundamentals||
| **[JSON](networking/web-technologies/json/)** | Data interchange format||
| **[Network Concepts](networking/)** | Ports, protocols, and communication||

## 🖥️ Systems

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[Linux Administration](systems/linux/)** | System management and automation||

## 🛠 Tools & Utilities

| Technology | Description | Key Topics |
|------------|-------------|------------|
| **[VS Code](tools/vs_code/)** | Editor configuration and extensions||
| **[Git](tools/git/)** | Version control workflows||
| **[pip](tools/pip/)** | Python package management||
| **[Markdown Linting](tools/linting/)** | Documentation quality and consistency tools||
| **[Productivity Tools](tools/productivity/)** | CKEditor, office applications||

## 💼 Professional Development

- **[Skills Development](professional/skills/)** - Technical and soft skills
- **[Project Ideas](professional/project-ideas/)** - Practice projects and inspiration
- **[Team Collaboration](professional/team-collaboration/)** - Team formation and workflows

## � Resources

- **[Templates](resources/templates/)** - Documentation templates and standards
- **[Tips](resources/tips/)** - Development tips and best practices
- **[Abbreviations](resources/abbreviations/)** - Technical glossary
- **[Assets](resources/assets/)** - Icons, graphics, and media
- **[Programming Resources](resources/)** - Bengali tutorials and comprehensive guides

## 🎨 Additional Sections

- **[Graphics & Design](graphics/)** - Visual design resources, mockups, and design tools
- **[SIP Protocol](sip/)** - VoIP communication and Session Initiation Protocol resources


## 📚 Documentation Generation

```bash
make html               # Build HTML documentation
make singlehtml         # Build single-page HTML documentation
make epub               # Build ePub documentation
make mobi               # Build MOBI documentation
make json               # Build JSON documentation
make xml                # Build XML documentation
make text               # Build plain text documentation
make man                # Build Unix manual pages
make info               # Build GNU info documentation
make latexpdf           # Build PDF documentation using LaTeX
```

## Run python server

```bash
python -m http.server 8000 --directory build/html
```