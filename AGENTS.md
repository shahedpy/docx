# AGENTS.md

## Project Overview

This repository contains my personal documentation website built with Sphinx.

Live website:

- https://docx.hridoy.com.bd

The documentation contains reusable guidance for recurring technical tasks, commands, troubleshooting, development workflows, architecture concepts, programming topics, networking, databases, DevOps, and server administration.

The primary goal of this project is to maintain a clear, searchable, accurate, visually polished, and well-organized personal knowledge base.

---

## Core Principles

When adding, editing, reorganizing, or reviewing documentation, always prioritize:

1. Readability
2. Discoverability
3. Technical accuracy
4. Consistent structure
5. Avoiding duplicate content
6. Preserving useful existing information
7. Keeping related topics together
8. Maintaining visual consistency without making every page identical
9. Verifying rendered output instead of trusting source code alone
10. Improving the existing knowledge base instead of unnecessarily expanding it

Do not create a new page, section, infographic, or duplicate explanation before checking whether the topic already exists elsewhere in the documentation.

The documentation should remain useful independently of the original conversation, screenshot, social-media post, or prompt that caused a topic to be added.

---

## Mandatory Workflow Before Adding Content

Before creating or adding any topic:

1. Search the entire repository for:

   - The proposed title
   - Important keywords
   - Alternative spellings
   - Related commands
   - Similar technical concepts
   - Existing graphics covering the same concept
   - Existing terminology that should be reused

2. Inspect:

   - The existing table of contents
   - Nearby related pages
   - Existing canonical pages
   - Related SVG or infographic assets

3. Determine whether the content should:

   - Update an existing section
   - Extend an existing page
   - Be merged with a similar topic
   - Become a new subsection
   - Become a completely new page
   - Replace or improve an existing infographic
   - Require no visual at all

4. Only create a new page when no suitable existing location is available.

5. Determine whether a visual summary would materially improve understanding.

6. Create or update an infographic only when it contributes explanatory value beyond what text, code, or a simple table already provides.

7. Determine whether animation is needed to communicate flow, direction, sequence, or state changes, and implement purposeful SVG animations where movement makes the concept immediately clearer.

Example searches:

```bash
rg -i "django deployment"
rg -i "nginx"
rg -i "postgres.*backup"
rg -i "networkmanager|nmcli"
rg -i "retrieval augmented|rag"
rg -i "vector search|embedding"
```

Do not rely only on exact title matches. Search using related terminology and concepts.

---

## Duplicate Content Prevention

Duplicate or near-duplicate topics must not be added in different locations.

Before adding content, compare it with existing documentation for:

- Similar titles
- Repeated explanations
- Identical commands
- Slightly reworded troubleshooting steps
- The same task documented under multiple categories
- Infographics explaining the same concept
- Similar diagrams that differ only in wording or colors

If duplicate content is found:

- Keep the most complete version.
- Merge useful details into one canonical section.
- Remove unnecessary repetition.
- Add a cross-reference from another relevant page when useful.
- Do not maintain two independent copies of the same instructions.
- Do not create multiple infographics that communicate the same idea unless each one serves a genuinely different purpose.

Use Sphinx references instead of copying the same content.

Example:

```rst
For the complete deployment process, see :ref:`django-deployment`.
```

---

## Canonical Topic Rule

Each topic should have one primary or canonical location.

Examples:

- Django deployment instructions belong in the Django or Deployment section.
- Nginx configuration belongs in the Server or Nginx section.
- PostgreSQL commands belong in the Database or PostgreSQL section.
- Flutter build issues belong in the Flutter section.
- Linux networking commands belong in the Networking section.
- Git commands belong in the Git section.

Other pages may link to the canonical topic, but they should not repeat the full content.

When a topic fits multiple categories, select the location users are most likely to search first.

---

## Content Organization

Use the following hierarchy where appropriate:

```text
Category
└── Technology or System
    └── Task or Problem
        ├── Context
        ├── Steps
        ├── Commands
        ├── Verification
        └── Troubleshooting
```

Preferred page structure:

```rst
Title
=====

Overview
--------

Briefly explain what the page covers and when it is useful.

Prerequisites
-------------

List requirements, permissions, packages, services, or assumptions.

Steps
-----

Provide the procedure in a logical order.

Verification
------------

Explain how to confirm that the task was completed successfully.

Troubleshooting
---------------

Document common errors and their solutions.

Related Topics
--------------

Add Sphinx references to related documentation.
```

Do not add empty sections merely to follow the template.

Include only sections that improve the page.

## Documentation Source Structure

Treat the source tree as the physical counterpart of the existing Sphinx
navigation. Preserve its learning order when reorganizing pages.

Use `tree.txt` as the current layout reference. Follow it and the conventions
below when adding or reorganizing documentation.

- Keep a small, single-page topic as a `.rst` file beside its section index.
- Use lowercase `snake_case` for canonical RST filenames and topic-directory
  names; retain established asset naming conventions.
- Use a topic directory with `index.rst` when it contains multiple related
  pages or supporting files; keep its assets, examples, and templates inside
  that directory.

For a multi-page topic, prefer:

```text
topic/
├── index.rst
├── subtopic.rst
└── assets/
```

- Keep one canonical source page per topic. A same-named `.rst` file beside a
  topic directory is allowed only as a `:orphan:` compatibility page for an
  existing public URL, and it must link to the canonical page.
- Place canonical content under the conceptual section that owns it in the
  current navigation. Do not add directories just to mirror every sidebar
  entry.
- When moving content, update all Sphinx references, relative links, includes,
  and asset paths. Preserve useful old URLs with small compatibility pages
  when a move would otherwise break them.
- Keep generated files, caches, bytecode, and operating-system metadata out of
  `source/`; retain ignore rules for `__pycache__`, `*.py[cod]`, and `.DS_Store`.

---

## Information Architecture and Navigation Governance

Follow these rules when adding, moving, or reorganizing documentation topics:

### 1. Determining the Canonical Section for New Topics

- Place each topic under the domain where developers naturally search first:
  - Version control workflows (Git, GitHub, PRs, branching) belong in **Version Control and Collaboration** (`git/`).
  - Architecture, scaling, caching strategies, and modeling belong in **System Analysis and Design** (`system_analysis_and_design/`).
  - Web frameworks, API contracts, token vaults, and authentication belong in **Backend Development** (`backend/`, `authentication/`).
  - Server provisioning, web servers, containers, IaC, CI/CD, and monitoring belong in **DevOps and Infrastructure** (`devops/`).
  - Testing strategies, frameworks, and QA management belong in **Software Testing and Quality Assurance** (`software_testing/`).
- Do not create parallel silos (e.g. do not document Git in DevOps or SQL inside Backend; link to the canonical page instead).

### 2. Ordering Topics Based on Prerequisites

- Sequence topics educationally within each section:
  **Introduction → Fundamentals → Core Concepts → Practical Application → Advanced Concepts → Best Practices**
- Prerequisite concepts must precede dependent topics in both reading order and `toctree` order.
- Provide explicit cross-references (`:doc:` or `:ref:`) to prerequisites at the top of practical or advanced guides.

### 3. When to Extend vs. When to Create a New Top-Level Section

- **Extend existing sections by default:** Almost all new topics belong as a new page or subsection within an existing subject.
- **Do not create single-topic top-level sections:** Having many sections with only one or two pages clutters navigation and obscures learning flow.
- **Top-level section criteria:** A new top-level section is justified only when introducing an entirely distinct engineering discipline containing multiple cohesive pages that cannot fit logically into existing categories.

### 4. Directory and File Naming

- Always use lowercase `snake_case` for canonical RST filenames and directories (e.g., `rest_api_design_patterns.rst`).
- Keep single-page topics directly beside their section `index.rst`.
- Create a dedicated subdirectory with `index.rst` only when a topic requires multiple sub-pages or its own local `assets/` directory.

### 5. Sidebar and Table of Contents Consistency

- Top-level `toctree` captions in `source/index.rst` must use consistent Title Case noun phrases (e.g., `Programming Fundamentals`, `Backend Development`, `DevOps and Infrastructure`).
- When modifying navigation or topic locations, always update both `source/index.rst` and `source/_includes/table-of-contents.inc`.
- Ensure the landing page recommended learning path, goal index, and reference links directly match the sidebar navigation.

### 6. Preventing Duplicated Topics and Unnecessary Nesting

- Search the repository before creating content (`rg -i "<topic>"`).
- Reuse canonical explanations through Sphinx links (`:doc:` / `:ref:`) rather than duplicating guidance across pages.
- Avoid nesting deeper than 2 levels in `toctree` to keep navigation clean and scannable.
- Whenever moving a file, preserve the old URL with a minimal `:orphan:` compatibility page linking to the canonical guide.

---

## SVG and Infographic Guidelines

All SVG and infographic creation, editing, and review tasks must follow the complete standards in:

**[`agent_guidelines/svg.md`](agent_guidelines/svg.md)**

Read that file in full before creating or modifying any SVG asset. It covers composition, accessibility, responsive layouts, connector geometry, typography, animation, theme compatibility, text containment, rendering, and visual validation.

### Policy Summary

- Create or update an infographic only when it explains a topic better than structured text, code, or a simple table.
- Prefer multiple smaller, focused infographics over a single monolithic canvas.
- Place each infographic directly beside the section it illustrates.
- Choose a subject-driven composition — do not default to flowcharts, card grids, or node maps for every topic.
- Maintain shared typography, color tokens, and border styling across related infographics.
- Render every SVG and inspect the output before considering work complete.
- When a visual defect is found in one infographic, search the related SVG family and fix all occurrences.
- Use standard $+X$ arrowhead paths for `<marker orient="auto">` (never pre-flip for leftward lines, preventing double-inversion backward arrows).
- Sequence packet animations chronologically in protocol flows and multi-step handshakes (never animate all packets simultaneously).
- Ensure zero text collision: connector lines and moving dots must maintain $\ge 8\text{px}$ clearance from labels.
- Use dedicated `<g transform="translate(x, y)">` for repeated chips/columns to prevent zero-offset label collapses.
- Container cards with secondary UI badges require $\ge 95\text{px}$ height with badges placed in a dedicated row below title/description.

---

## Title Guidelines

Titles must be:

- Specific
- Searchable
- Descriptive
- Stable as the content grows
- Consistent with existing naming conventions

Prefer:

```text
Restart a Network Interface with nmcli
Configure an Nginx Health Check Endpoint
Delete a PostgreSQL Record with Foreign Key Dependencies
Deploy a Django Application with uWSGI
Retrieval-Augmented Generation
Database Replication Strategies
```

Avoid vague titles such as:

```text
Issue Fix
Important Commands
Server Problem
Useful Information
New Topic
Notes
```

Avoid embedding counts in titles when the number is likely to change.

For example, prefer:

```text
Engineering Concepts Every Developer Should Know
```

instead of:

```text
57 Engineering Concepts Every Developer Should Know
```

when the collection may grow later.

Do not create multiple titles that describe the same task differently.

---

## Writing Style

Write documentation in clear, direct English.

Use:

- Short paragraphs
- Descriptive headings
- Numbered steps for procedures
- Bullet lists for related items
- Code blocks for commands
- Notes and warnings only when useful

Prefer direct instructions:

```text
Restart the Nginx service.
```

Avoid unnecessarily conversational wording:

```text
Now we are going to restart the Nginx service.
```

Avoid repeating the same explanation before and after a command.

Avoid filler.

Prefer clarity over stylistic flourish.

---

## Command Documentation

Commands must be presented in executable code blocks.

Example:

```bash
sudo systemctl restart nginx
sudo systemctl status nginx
```

For destructive or high-risk commands:

- Explain what the command changes.
- Include a warning.
- Provide a verification command.
- Avoid unsafe placeholders that could cause accidental deletion.

Example:

```rst
.. warning::

   This command deletes the selected record permanently. Verify the record ID
   before running it.
```

Do not include shell prompts unless needed to explain the environment.

Prefer:

```bash
sudo systemctl restart nginx
```

Instead of:

```bash
[user@server ~]$ sudo systemctl restart nginx
```

---

## Code Example Guidelines

Code examples should:

- Be complete enough to understand.
- Use consistent indentation.
- Include the correct language identifier.
- Avoid unrelated code.
- Preserve important context.
- Use placeholders for secrets.
- Use placeholders for environment-specific values.

Example:

```nginx
location = /health {
    access_log off;
    default_type text/plain;
    return 200 "OK\n";
}
```

Never include real:

- Passwords
- Tokens
- API keys
- Private keys
- Secret credentials
- Confidential connection strings

Use placeholders:

```text
YOUR_DATABASE_PASSWORD
YOUR_API_KEY
YOUR_SERVER_IP
YOUR_DOMAIN
```

---

## Image-Based Topic Workflow

Some topics may originate from:

- Screenshots
- Instagram posts
- Social-media graphics
- Diagrams
- Photos
- Existing infographics

When documenting content from an image:

1. Extract the underlying concept, not only the visible caption.
2. Correct spelling and formatting.
3. Verify technical claims.
4. Verify commands and code.
5. Rewrite the content in the documentation's established style.
6. Search for an existing related topic.
7. Do not mention the original social platform unless the source itself matters.
8. Do not copy promotional or engagement-focused text.
9. Add only information useful for future reference.
10. Create a replacement infographic only if it improves comprehension.

An image may contain incomplete or misleading information.

Treat it as source material, not authoritative documentation.

---

## Sphinx Formatting

Use valid reStructuredText unless the project page explicitly uses Markdown through MyST.

Follow the formatting style already used in the target file.

For reStructuredText headings:

```rst
Page Title
==========

Main Section
------------

Subsection
~~~~~~~~~~
```

.. note::

   **Heading Underline Length**: In reStructuredText, the underline string (`====`, `----`, `~~~~`, `""""`)
   MUST be at least as long as the heading text above it. Shorter underlines trigger Sphinx build warnings
   that fail `-W` strict validation.

Use Sphinx directives where appropriate:

```rst
.. note::

   This is additional information.

.. warning::

   This action may interrupt the running service.

.. code-block:: bash

   sudo systemctl restart nginx
```

Prefer references over hardcoded internal URLs.

Example target:

```rst
.. _nginx-health-check:

Configure an Nginx Health Check
===============================
```

Example reference:

```rst
See :ref:`nginx-health-check`.
```

---

## Table of Contents Management

When adding a new page:

1. Add it to the most relevant `toctree`.
2. Keep navigation order logical.
3. Place related topics next to each other.
4. Avoid adding the same page to multiple unrelated `toctree` sections.
5. Confirm the page is reachable from main navigation.
6. Avoid deeply nested navigation without a clear need.

Example:

```rst
.. toctree::
   :maxdepth: 2
   :caption: Server Administration

   nginx/index
   systemd/index
   networking/index
```

---

## File Naming

Use lowercase `snake_case` for canonical RST filenames, consistent with the
[Documentation Source Structure](#documentation-source-structure) conventions.

Prefer:

```text
configure_nginx_health_check.rst
restart_network_interface.rst
postgresql_delete_dependent_records.rst
retrieval_augmented_generation.rst
```

Avoid:

```text
new_topic.rst
notes2.rst
fix.rst
important.rst
test_page.rst
```

Do not create a new file when the content can be added cleanly to an existing page.

---

## Editing Existing Documentation

When updating an existing page:

- Preserve correct and useful information.
- Improve unclear wording.
- Fix outdated commands when verified.
- Merge repeated sections.
- Remove obsolete duplication.
- Keep the page focused on its primary topic.
- Avoid rewriting unrelated sections without a reason.
- Preserve existing Sphinx labels unless incorrect.
- Preserve stable URLs and references when practical.
- Review associated infographics when page content changes materially.

If moving a section:

1. Move the complete relevant content.
2. Add an appropriate Sphinx label at the destination.
3. Replace old duplicated content with a reference when useful.
4. Confirm no internal references are broken.

---

## Cross-References

Use cross-references for related content instead of duplication.

Example:

```rst
Related Topics
--------------

- See :ref:`nginx-health-check`.
- See :ref:`django-uwsgi-deployment`.
- See :ref:`postgresql-backup`.
```

Do not add a related-topic link merely because two pages mention the same technology.

The relationship should help the reader complete or understand the task.

---

## Readability Checks

Before completing any documentation change, verify:

- The title clearly describes the topic.
- The title will remain sensible if the page grows.
- The topic is in the correct category.
- No equivalent section already exists.
- Steps are in the correct order.
- Commands are separated from explanations.
- Long paragraphs are divided where appropriate.
- Repeated text has been removed.
- Related pages use references instead of duplicate content.
- Terminology is consistent.
- The page is understandable without the original image or conversation.
- Each infographic has accurate alt text and a useful caption.
- Infographic text is readable and contained within its intended shapes.
- Arrows and connectors are clearly visible and correctly directed.

For the complete infographic readability checklist, see `agent_guidelines/svg.md`.

- The documentation builds without warnings caused by the change.

---

## Build and Validation

After changing documentation, run the available Sphinx build command.

For this repository, prefer:

```bash
./dev.sh validate
```

Other common commands may include:

```bash
make html
```

or:

```bash
sphinx-build -b html source build/html
```

Use the command supported by this repository.

Check for:

- Build errors
- Sphinx warnings
- Missing references
- Duplicate labels
- Invalid directives
- Pages missing from a `toctree`
- Broken formatting
- Incorrect code-block indentation
- SVG rendering regressions (see `agent_guidelines/svg.md` for the full list)

Do not report the task as successfully completed while the documentation build has errors caused by the change.

Report unrelated pre-existing failures separately.

---

# Final Review Checklist

Before finalizing a change:

## Documentation

- [ ] Searched for existing related content
- [ ] Confirmed the canonical topic location
- [ ] Avoided duplicate documentation
- [ ] Used a clear and searchable title
- [ ] Avoided unstable numeric counts in titles when appropriate
- [ ] Followed existing Sphinx formatting
- [ ] Confirmed all heading underline strings are at least as long as the heading text
- [ ] Added or updated the correct `toctree`
- [ ] Used cross-references where appropriate
- [ ] Verified commands and code examples
- [ ] Removed secrets and private information

## Infographics

- [ ] Every pill, capsule, badge, and chip is mathematically sized: `badge_width >= (char_count * 8.5px) + 24px` with $\ge 12\text{px}$ inner padding on both sides
- [ ] No badge (e.g., `HTTP GET`, `HTTP / JSON`, role chips) touches, grazes, or overflows container borders or rounded corners (`rx`)
- [ ] Multi-part status or fallback annotations (e.g., `default → const SizedBox.shrink()`) use structured 2-line containers rather than single crowded pills
- [ ] Code snippet boxes provide $\ge 20\text{px}$ vertical clearance so closing brackets/braces (`]`, `}`) do not poke out
- [ ] Summary rail columns wrap descriptions into multi-line `<tspan>` lines (max 20–26 chars/line); zero horizontal collisions
- [ ] Marker arrowheads use standard $+X$ definitions with `orient="auto"` (never pre-flipped paths on reverse lines)
- [ ] Multi-step protocol handshakes sequence packet animations chronologically (never all dots moving simultaneously)
- [ ] Connector lines, dashed rails, and moving packet dots have $\ge 8\text{px}$ clearance from text labels (never crossing through text)
- [ ] Container cards with secondary UI badges have $\ge 95\text{px}$ height with badges placed in a dedicated row below title/description
- [ ] Repeated chips/columns wrap both `<rect>` and `<text>` inside their own `<g transform="translate(x, y)">` (zero zero-offset text stacking)
- [ ] See `agent_guidelines/svg.md` for the complete SVG infographic checklist.

## Validation

- [ ] Ran `git diff --check`
- [ ] Ran the Sphinx build
- [ ] Ran `./dev.sh validate`
- [ ] Resolved relevant warnings
- [ ] Reviewed the rendered page
- [ ] Did not declare success based only on syntactically valid source

---

# Prohibited Behaviors

Do not:

- Add the same topic to multiple pages.
- Create a new page without searching the repository.
- Copy image text without reviewing it.
- Invent commands.
- Invent configuration options.
- Invent technical facts.
- Add unverified solutions as confirmed fixes.
- Place unrelated tasks on the same page.
- Use vague page titles.
- Use unstable numeric counts in titles when the number is expected to change.
- Include credentials or sensitive information.
- Break existing Sphinx labels without a reason.
- Break internal references.
- Add pages that are absent from navigation.
- Rewrite the entire documentation structure unnecessarily.
- Create files such as `notes.rst`, `misc.rst`, or `random.rst` as dumping grounds.
- Violate any SVG or infographic rule defined in `agent_guidelines/svg.md`.

---

# Decision Rule for New Content

Use this decision order:

1. **Does the exact topic already exist?**

   Update the existing topic.

2. **Does a closely related topic exist?**

   Add a subsection or merge the content there.

3. **Does the content belong to an existing category page?**

   Add it to that page.

4. **Is the topic large and independent enough for a separate page?**

   Create a new page and add it to the appropriate `toctree`.

5. **Does the topic overlap multiple pages?**

   Keep one canonical explanation and add cross-references elsewhere.

6. **Would an infographic materially improve understanding?**

   Create or update one following `agent_guidelines/svg.md`.

7. **Does an existing infographic already explain the concept?**

   Improve that graphic instead of adding another one when possible.

8. **Was a visual defect discovered in one infographic?**

   Search related infographics for the same defect and correct the affected family.

When uncertain, prefer improving an existing page over creating a new one.

---

# Completion Rule

A documentation task is complete only when:

1. The content is in the correct canonical location.
2. Duplicate information has been avoided.
3. Technical content has been verified as far as the task allows.
4. Formatting follows repository conventions.
5. Associated visuals are accurate and readable.
6. Any affected SVG has been rendered and visually inspected per `agent_guidelines/svg.md`.
7. Text remains contained at supported sizes.
8. Arrows and connectors remain clearly visible and understandable.
9. Related infographics have been checked when a reusable visual defect was discovered.
10. Relevant validation commands pass or unrelated pre-existing failures are clearly identified.
11. Mandatory Sphinx build and artifact synchronization passed:
    Every modification to `source/` documentation (`.rst`) or visual assets (`.svg`) has been compiled with
    `venv/bin/sphinx-build -b html -W source build/html` and validated with `python3 scripts/validate_docs.py build/html`
    before declaring completion.
    The documentation site is served and tested from `build/html/`. Modifying files in `source/` without rebuilding
    leaves `build/html/` stale, causing the user to review outdated assets and re-report already fixed defects.
    Verify that built assets in `build/html/_images/` have fresh modification timestamps and match `source/`.

Source correctness alone is not sufficient.

Rendered quality is part of correctness.

## Audit Regression Conventions

- Preserve stable page paths and existing fragment IDs when changing titles.
  Add an explicit target for a renamed heading when the old fragment is useful.
- Keep normal pages reachable from the root toctree. Use `:orphan:` only for
  intentional compatibility pages or special routes, and link compatibility
  pages to their canonical replacement. The generated navigation manifest is
  checked by strict validation.
- Keep diagram text alternatives available at every viewport width. Generate
  them from the SVG source so labels cannot drift between two copies.
- Reserve space for controls added by JavaScript; copy buttons must not cover
  code. Check unavailable browser APIs and keep navigation state accessible.
- Inspect downloadable practice archives as published content. Preserve source
  and useful fixtures; exclude credentials, bytecode caches, and runtime state.
  Document a reproducible setup and verify it in an isolated environment.
- Classify external-link failures before changing references. A 403, timeout,
  or rate limit does not prove that a resource is gone. Preserve unavailable
  references as clearly labeled archival text when no verified replacement exists.
- Prevent badge and pill container overflow in SVG assets. Never assign arbitrary
  fixed small widths (such as 48px or 62px) to compound or uppercase labels
  (e.g., `HTTP GET`, `HTTP / JSON`, `BACKEND`, `CLIENT`). Size badges using
  `badge_width >= (character_count * 8.5px) + 24px` to guarantee at least 12px
  of horizontal inner padding on both sides. Multi-part annotations must use
  structured 2-line containers rather than single overcrowded pills, and code
  boxes must maintain $\ge 20\text{px}$ vertical floor clearance above closing braces.

## Git Commit Guidelines

When creating Git commits, follow the atomic commit guidelines defined in:

[`agent_guidelines/atomic_commit.md`](agent_guidelines/atomic_commit.md)

### Branch and Pull Request Workflow

Never commit directly to `main`. Follow the branch and PR workflow defined in:

[`agent_guidelines/git_branch_workflow.md`](agent_guidelines/git_branch_workflow.md)
