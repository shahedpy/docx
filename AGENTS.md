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
11. Practical learning, conceptual understanding, and real-world application over exam or interview preparation

Do not create a new page, section, infographic, or duplicate explanation before checking whether the topic already exists elsewhere in the documentation.

The documentation should remain useful independently of the original conversation, screenshot, social-media post, or prompt that caused a topic to be added.

---

## Educational Focus and Practical Learning Standards

The primary goal of DOCX is **practical learning, conceptual understanding, and real-world application**, not preparing for interviews, exams, or test-taking.

All agents must strictly uphold these rules when adding, editing, reorganizing, or reviewing documentation:

### 1. Prohibition of Interview and Exam Framing

- **No Interview or Exam Terminology:** Never frame documentation, sections, guides, roadmaps, cheatsheets, or checklists around interviews, exams, interview preparation, exam preparation, or mock candidate evaluations.
- **No Question-Style Titles:** Avoid question-style headings (e.g., *"What is an API?"*, *"Question 4: How does Kafka partition data?"*, *"Top 10 Docker Interview Questions"*, *"Common Candidate Mistakes"*). Instead, use clear, declarative, professional topic headings (e.g., *"API Definition and Contract Principles"*, *"Kafka Partitioning and Consumer Group Architecture"*, *"Docker Architecture and Container Lifecycle"*, *"Common Architectural Pitfalls"*).
- **No Test-Taking Tricks:** Frame technical scenarios as architectural deep dives, real-world failure analyses, production scenarios, operational checklists, or practical engineering trade-offs, never as interview questions or exam traps.

### 2. File and Asset Naming Rules

- **Zero "Interview" or "Exam" Filenames:** Never include `interview`, `exam`, `exam_prep`, or similar terms in filenames, directory names, or SVG asset names across the repository.
- Use topic-based, descriptive filenames in lowercase `snake_case` (e.g., `api_architecture.rst`, `llm_foundations.rst`, `administration_fundamentals.rst`, `backend_and_system_design_topics.rst`, `test_scenarios.rst`).

### 3. Progressive Learning Structure

- Organize content to support progressive learning from foundational concepts to advanced production engineering:
  **Introduction & Fundamentals → Core Architecture → Practical Application → Production Scenarios & Edge Cases → Architectural Pitfalls & Best Practices**.
- Preserve deep technical details, mechanics, and trade-offs while presenting them in a clear, educational, and structured manner.

### 4. Differentiating Business Domain Models from Test Preparation

- Distinguish between prohibited interview/exam preparation framing and legitimate real-world software domain models or established engineering methodologies:
  - **Recruitment & HR Software Domain Models:** Entity models, schemas, and status workflows in ATS, job portal platforms, or HRMS applications (such as candidate pipeline stages `APPLIED → SCREENING → INTERVIEW → OFFER → HIRED`, interview scheduling modules, or candidate scorecards) represent authentic software features and must be preserved.
  - **Academic ERP Software Domain Models:** Database models and workflows in School Management or Campus ERP systems (such as examination masters, continuous assessments, gradebooks, and report card generation) represent authentic business application features and must be preserved.
  - **Requirements Engineering:** Stakeholder interviews in Software Requirements Specifications (SRS) are standard elicitation techniques and are fully appropriate.
  - **External Proper Nouns & Citations:** Direct citations or links to third-party tools, books (e.g., Alex Xu's system design books), or external GitHub repositories whose canonical titles contain these terms are permitted, but their contextual descriptions in DOCX should emphasize technical problem-solving and software design.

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
- Never include `interview`, `exam`, or `exam_prep` in filenames, directory names, or SVG asset names across the repository (e.g., use `api_architecture.rst`, `llm_foundations.rst`, `administration_fundamentals.rst`).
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

All SVG and infographic creation, editing, and review tasks must follow the complete standards detailed below. These rules cover composition, accessibility, responsive layouts, connector geometry, typography, animation, theme compatibility, text containment, rendering, and visual validation.

### Purpose and When to Create

Create or update an infographic only when it explains a topic better than
structured text, code, or a simple table.

Preserve the information and purpose of an existing graphic, but redesign
its composition when the current layout is:

- Generic
- Repetitive
- Unreadable
- Visually misleading
- Poorly aligned
- Too dense
- Excessively empty
- Difficult to follow
- Suffering from unclear connectors
- Allowing text to overflow
- Built from a weak reusable template

The default visual approach should be subject-driven.

Do not automatically turn every topic into:

- A flowchart
- A row of cards
- A grid of boxes
- A node graph
- A numbered timeline
- A repeated template

A process diagram is appropriate only when sequence, routing, branching,
dependency, lifecycle behavior, hierarchy, or another structural relationship
is genuinely part of the subject.

#### Smaller, Modular Infographics vs. Monolithic Canvases

When explaining complex, multi-part architectures, protocol stacks, or workflows:

- **Deconstruct into focused visuals:** Instead of creating a single massive, monolithic canvas that tries to illustrate every concept at once, prefer creating multiple smaller, topic-specific infographics.
- **Contextual proximity:** Place each smaller visual directly within the specific section that discusses that mechanism. This keeps visual reference and textual explanation side by side.
- **Compact aspect ratios:** Keep canvas heights compact (e.g., aspect ratios around 960x380 to 960x420) so diagrams enhance readability rather than pushing textual content off the screen.
- **Visual family consistency:** Maintain unified color tokens, typography, border styling, and animation speed across the group of smaller graphics while letting each individual composition focus purely on its subject.


---

### Concept and Composition Review

Before drawing or editing an SVG, determine:

- The single idea the graphic should make memorable.
- The primary visual subject or metaphor.
- What the reader should notice first.
- What the reader should notice second.
- What the reader should notice last.
- Which relationships need visual encoding.
- Which labels can be shortened or omitted.
- Whether the composition should be:
  - an illustration
  - an annotated object
  - a cutaway
  - an exploded view
  - a landscape
  - a comparison tableau
  - a relationship map
  - a timeline
  - a process diagram
  - a decision tree
  - another topic-specific composition

Do not start from a fixed collection of cards, columns, nodes, numbered
points, or connectors and then decorate it.

Build the layout around the subject.

Do not create one text card for every bullet in the documentation.

---

### Infographic Family Review

When several SVGs are created or updated together, inspect them as a
collection.

They may share:

- Typography
- Accent colors
- Accessibility conventions
- Border treatment
- Icon family
- Technical quality
- Visual polish

However, deliberately vary where appropriate:

- Visual concept
- Silhouette
- Focal object
- Scale
- Reading path
- Composition
- Illustration style
- Diagram structure

Changing only colors, labels, or icons does not make a repeated template
specific to a new topic.

Visual consistency does not mean identical layouts.

---

### Visual Structure and Styling

Use illustration as the default when appropriate.

Possible approaches:

- Scene
- Metaphor
- Annotated object
- Cutaway
- Symbolic composition
- Technical object in context
- Layered view
- Exploded view
- Comparison tableau
- Relationship map
- Timeline
- Process flow
- Decision tree

Use:

- layers when boundaries or components matter
- comparison layouts for alternatives and trade-offs
- relationship maps for ownership, hierarchy, dependency, or parent-child
  relationships
- flows only when order matters

Keep visuals responsible for as much meaning as possible.

Use:

- concise labels
- short descriptions
- meaningful shapes
- deliberate scale
- deliberate depth
- controlled texture
- controlled color
- deliberate hierarchy

Do not add decorative effects that compete with the subject.

---

### Pre-Layout Inventory

Before placing geometry, inventory the actual visual elements.

Determine:

- The real number of steps or concept anchors.
- The heading associated with every step.
- The description associated with every step.
- The start element.
- The destination or goal element.
- The central illustration, if any.
- All icons.
- All paths.
- All directed connectors.
- All secondary connectors.
- Estimated text widths.
- Expected line counts.
- Safe areas.
- Minimum clearances.
- Required internal padding.
- Available connector space.
- Canvas boundaries.

Do not begin final coordinate placement until these requirements are
understood.

---

### Point, Path, and Text Grouping

For every numbered step or concept anchor:

1. Treat the point, heading, and description as one coordinated visual
   group.

2. Keep the heading and description together.

3. Do not let a heading appear associated with one point while its
   description visually belongs to another.

4. Position markers on their actual intended path or visual anchor.

5. For curved paths, calculate or deliberately place the marker relative
   to the curve rather than using unrelated fixed coordinates.

6. Keep markers, labels, leaders, and connectors in compatible coordinate
   systems.

7. Use a leader line when the label cannot sit near the point without
   creating crowding.

8. Maintain intentional clearance between:

   - marker
   - path
   - heading
   - description
   - icon
   - neighboring groups

9. Preserve a readable sequence.

The reader must be able to identify the next point without tracing
ambiguous relationships.

A marker that is mathematically near a path but visually detached fails
this rule.

A label that is technically close but appears associated with another
element also fails.

---

### Dynamic Spacing

Spacing must respond to the content that actually exists.

#### Uniform Inter-Card Vertical Stacking Gap (Zero 0px Card Collisions)

When stacking sequential cards, filesystem layers, execution phases, or pipeline steps vertically:

1. **Strictly Uniform Gaps**: The vertical gap between every adjacent pair of stacked cards MUST be strictly uniform (standard **8px** or **12px**).
2. **Formula**: Calculate each card's $Y$ translation explicitly:
   $$y_{n+1} = y_n + \text{height}_n + \text{gap}_{\text{uniform}}$$
   For example, with cards of height $48\text{px}$ and an $8\text{px}$ gap:
   - Layer 4: `y = 48` (bottom at $48 + 48 = 96$)
   - Layer 3: `y = 104` ($96 + 8$) (bottom at $104 + 48 = 152$)
   - Layer 2: `y = 160` ($152 + 8$) (bottom at $160 + 48 = 208$)
   - Layer 1: `y = 216` ($208 + 8$)
3. **Zero 0px Collisions**: Never allow any two adjacent cards to touch with a 0px gap while neighboring cards have spacing. Uneven stacking looks unpolished and visually merges separate architectural layers into a single confusing block.

- Distribute points based on the real number of points.
- Do not reserve space for nonexistent steps.
- Recalculate positions when steps are added or removed.
- Equal spacing is not mandatory when content lengths differ.
- Longer labels may require larger intervals.
- Large illustrations may require asymmetric spacing.
- The final step and destination must form an intentional visual
  relationship.
- Avoid excessively long empty connector segments.
- Avoid compressed final segments.
- Adjust the path, target, markers, illustration, or viewBox when
  necessary.

Check both:

- Point-to-point spacing
- Final-point-to-goal spacing

after every structural change.

---

### Text Containment Rules

Text containment is mandatory.

No infographic is complete while any text:

- Leaves its intended container
- Touches a border
- Is visibly cramped
- Overlaps another element
- Crosses a connector
- Crosses an icon
- Is clipped
- Extends beyond the viewBox
- Becomes unreadable after responsive scaling

Every text block must have a defined safe zone.

#### Required Behavior

- Estimate text width while drafting; measure the rendered text before
  finalizing.
- Estimate expected line count.
- Reserve visible inner padding.
- Wrap text intentionally.
- Rewrap long text before reducing font size.
- Increase or rebalance the container before making text excessively small.
- Keep headings and descriptions visually grouped.
- Use consistent line-height.
- Keep centered multiline tspan elements aligned to the same intended
  center.
- Keep text fully inside cards, illustration regions, or label zones.

#### Mathematical Container Sizing for Pills, Capsules, and Badges

1. **Calculate string length vs container width before coding**:
   Never draw a pill, capsule, badge, or container box using an arbitrary fixed width
   (e.g., standardizing on 280px) without calculating the actual text length:
   - For 11px–13px text: allocate at least **7.5px per character**.
   - For 14px–16px text: allocate at least **8.5px per character**.
   - For uppercase, bold, or monospace tokens: allocate at least **9.0px to 9.5px per character**.

2. **Mandatory 16px to 24px inner horizontal clearance**:
   Every pill, capsule, or container box MUST provide at least **16px to 24px of clear horizontal
   inner padding on both sides** (32px to 48px total width beyond text length):
   `container_width >= (char_count × glyph_width) + 32px`
   - Text must never touch, graze, or collide with rounded corners (`rx`) or borders.
   - If a flow capsule contains a 40-character string (e.g. `"2. Return Fresh Access Token (+ Rotated Refresh Token)"`),
     the text alone takes ~310px; the container width MUST be at least **360px–390px**,
     never squeezed into a 280px capsule.

3. **Uniform vs Content-Sized Flow Capsules**:
   In vertical sequence diagrams or step-by-step flows:
   - Either make all step capsules uniform in width based on the **longest** step string
     in the sequence plus safe padding, OR size each capsule dynamically and center it
     on the flow line.
   - Never allow any line of text to extend beyond its capsule border.

4. **Multi-Digit and Range Badges (Capsules vs. Single-Digit Circles)**:
   - Standard circles ($r=9\text{px}-10\text{px}$) are reserved strictly for single characters or single digits (`0`–`9`, `1`, `2`, `P`).
   - Any multi-digit string, milestone range, or multi-character token (e.g., `4-5`, `10-11`, `16-17`, `P1`, `DLQ`)
     MUST use a dynamic rounded capsule/pill (`<rect rx="9">` with width $\ge 26\text{px}-34\text{px}$, height $18\text{px}$) with at least
     $6\text{px}-8\text{px}$ of horizontal inner clearance beyond the text length.
   - Text must never touch or overflow circle boundaries.

5. **Mandatory Multi-Line `<tspan>` Wrapping for Card Descriptions**:
   - In SVG, text does NOT auto-wrap. In multi-column grids or process cards (typically 280px–320px wide), never place a descriptive sentence on a single `<text>` line.
   - Always break body descriptions into structured `<tspan x="..." dy="...">` lines (e.g., `dy="0"`, `dy="11"`, `dy="11"` for 8px–9px text).
   - Enforce a strict line budget of **34 to 42 characters per line** for 8px–9.5px font inside 280px–310px containers.
   - Never let any tspan line approach closer than 14px to the right card border.

6. **Metric Range and Formula Pill Sizing**:
   - Status pills containing mathematical intervals, metrics, or formulas (e.g., `Range: [-1.0, +1.0]`, `Range: [0, +∞)`, `d(u, v) <= τ`) must calculate container width: `pill_width >= (character_count × glyph_width) + 24px`.
   - Never squeeze long descriptive parentheticals (such as `(Lower = Closer)`) into a fixed 100px pill. Either allocate a wider container ($\ge 140\text{px}$) or shorten the pill label to the mathematical range and move the explanation to the subtitle.

7. **Symmetrical Horizontal Rail Distribution**:
   - When placing 5 or 6 capability pillars across a bottom summary rail (e.g., 980px wide on a 1040px canvas), space items evenly: `spacing = (available_width - 2 × padding) / count`.
   - Ensure the rightmost item (e.g., Pillar 5 or 6) maintains at least **20px to 30px of clearance from the right container border** (`x + width <= container_width - padding`), preventing text from colliding with the container stroke.

8. **HTTP Method Chips, Protocol Badges, and Architectural Role Tags**:
   - Never use arbitrary fixed small widths ($\le 60\text{px}$) for multi-word, compound, or uppercase badges such as `HTTP GET`, `HTTP / JSON`, `REST CLIENT`, `BACKEND`, `PAYLOAD`, or `CLIENT`.
   - In bold uppercase typography ($8.5\text{px}$–$10\text{px}$), characters average $7.5\text{px}$–$8.5\text{px}$ wide.
   - Enforce the formula: `badge_width >= (character_count × 8.5px) + 24px` ($12\text{px}$–$14\text{px}$ horizontal margin on both sides).
     - `HTTP GET` (8 chars): requires width $\mathbf{\ge 76\text{px}–80\text{px}}$ (never squeeze into $48\text{px}$).
     - `HTTP / JSON` (11 chars): requires width $\mathbf{\ge 92\text{px}–96\text{px}}$ (never squeeze into $62\text{px}$).
     - `BACKEND` / `PAYLOAD` (7 chars): requires width $\mathbf{\ge 72\text{px}–76\text{px}}$ (never squeeze into $56\text{px}$).
     - `CLIENT` (6 chars): requires width $\mathbf{\ge 68\text{px}–72\text{px}}$.
   - Text must never touch, graze, or extend beyond the pill borders or corner radii (`rx`).

9. **Fallback, Status, and Compound Annotations (Single Pill vs. Structured 2-Line Container)**:
   - Never squeeze a code statement together with an architectural explanation into a single un-wrapped pill (e.g. `DEFAULT: SizedBox.shrink() [SAFE FORWARD-COMPAT]` is 47 characters and will always overflow standard $240\text{px}–260\text{px}$ card columns).
   - Always split compound status annotations into a structured 2-line container ($h \ge 32\text{px}$):
     - Line 1: Primary code action (e.g., `default → const SizedBox.shrink()`) centered with $\ge 30\text{px}$ side clearance.
     - Line 2: Purpose or architectural role (e.g., `[Safe Forward-Compatibility Fallback]`) centered with $\ge 30\text{px}$ side clearance.

10. **Code Snippet Blocks and Vertical Floor Clearance**:
    - When placing multi-line JSON, YAML, or code payloads inside an architecture card, count total lines: `required_height = (line_count × line_height) + (2 × vertical_padding)`.
    - Ensure the bottom-most closing braces (`]`, `}`) or statements maintain at least $\mathbf{20\text{px}–28\text{px}}$ of clear vertical breathing room above the inner code container floor and card bottom border. Never allow closing syntax to sit on or poke through container edges.

11. **Multi-Column Summary Rails and Mandatory `<tspan>` Wrapping**:
    - In bottom summary rails or multi-pillar banners (typically 4–6 columns), each column width is only $180\text{px}–245\text{px}$.
    - A single sentence of 40–50 characters is ~300px wide and WILL horizontally collide with adjacent columns and escape the right canvas edge.
    - NEVER place a column subtitle or description on a single line. ALWAYS wrap column descriptions into multiple structured `<tspan x="..." dy="...">` lines with a strict budget of $\mathbf{20–26}$ characters per line.

12. **Top Title Bar Inline Subtitle Right-Anchoring & Canvas Boundary Budget**:
    - Never use fixed left-anchored `text x="..."` (such as `x="640"` on a 1040px canvas) for inline subtitles on the top title bar.
    - Subtitles must ALWAYS be anchored with `text-anchor="end" x="<canvas_width - margin>"` (e.g., `x="960"` for a 1040px canvas with 40px margin).
    - Enforce a strict length budget of **$\le 55–65$ characters** at `font-size="10"`.
    - Maintain at least $\mathbf{30\text{px}–50\text{px}}$ horizontal separation between the end of the title text and the start of the subtitle text to prevent collision.

13. **Card and Panel Header Bands with Subtitle Pills (Zero Title-Pill Collision)**:
    - In multi-column layouts where card headers contain both a title and a right-aligned pill (e.g. `Footprint: 32KB–16MB RAM`), enforce:
      `title_width + pill_width + inner_margins <= card_width`.
    - Never allow a 35+ character title (e.g., `PANEL A: EMBEDDED OS (FOCUSED FIRMWARE STACK)`) to share a 30px header band with a 200px pill, which guarantees overlap.
    - Either keep the title concise (e.g. `PANEL A: EMBEDDED OS`) leaving $\ge 80\text{px}$ clearance to the pill, or place the pill in a dedicated row below the header.

14. **Multi-Column Matrix Tables and Rightmost Column Safety Clearance**:
    - Distribute table column positions based on actual text lengths across all rows.
    - The rightmost column header (e.g., `REPRESENTATIVE EXAMPLES`) and all its row entries must terminate with at least $\mathbf{35\text{px}–50\text{px}}$ of clear space before the table card's right border and rounded corner (`rx`).
    - Never place an uppercase bold header of 20+ characters ($>130\text{px}$ width) within 135px of the right table border.

15. **Timeline and Gantt Row Block Text Containment**:
    - In timeline or execution flow rows (e.g., `CPU:`, `I/O:`), text inside state blocks (e.g. `<rect width="140">`) must strictly satisfy:
      `text_width <= block_width - 24px` ($\ge 12\text{px}$ inner padding on both sides).
    - Never squeeze long descriptive explanations (e.g. `Program 2 (Compute switch on I/O)`, width ~165px) into narrow 140px blocks. Use concise phase tokens (`Program 2 (Compute)`) and place transition details in subtitles or legends.

16. **Multi-Pillar Takeaway Rails and Rightmost Column Boundary Protection**:
    - In horizontal summary rails (e.g. 4 pillars across a 960px card), distribute column start coordinates evenly (e.g., `x=20`, `250`, `485`, `715`–`720`).
    - The rightmost pillar must cap its text to **at most 34–38 characters per line**, guaranteeing at least $\mathbf{30\text{px}–50\text{px}}$ clearance before the container card's right border. Text must never touch or cross container strokes.

17. **Relative Group Translations and Negative Y Coordinate Collisions**:
    - When placing marker labels (e.g. `IRQ ARRIVES`, `DEADLINE (D)`) above a timeline track using negative coordinates (e.g. `y="-10"` inside `<g transform="translate(x, 26)">`), always calculate the absolute $Y$ position ($26 - 10 = 16$).
    - Never allow the absolute $Y$ position to coincide with adjacent section titles (e.g. title at $y=16$). Maintain at least $\mathbf{10\text{px}–14\text{px}}$ vertical clearance between section titles and track annotation labels.

18. **Multi-Line Body Text Colliding with Secondary Bottom Chips**:
    - When a card contains both descriptive body text and a secondary bottom chip or pill (e.g. `SMP / NUMA`, `HA Failover / RAC`), calculate vertical clearance:
      `chip_top_y - (last_tspan_y + font_size) >= 10px`.
    - If a card has a bottom chip at $y=74$, the description must have at most 2 lines (e.g. $y=54, 65$). A 3rd line at $y=78$ will render directly on top of the chip.

19. **Horizontal Multi-Item Row Containment and Right-Boundary Guard (Zero Boundary Blowout)**:
    - In row containers or instruction cards where two text elements share the same horizontal baseline (e.g. code command on the left and metadata/explanation on the right):
      - Calculate the combined horizontal extent:
        $$\text{extent} = x_{\text{left}} + (\text{char\_count}_{\text{left}} \times 6.5\text{px}) + \text{gap}_{\text{min}} (24\text{px}) + (\text{char\_count}_{\text{right}} \times 5.5\text{px})$$
      - If $\text{extent} > \text{container\_width} - 16\text{px}$, the text WILL blow out through the right card boundary (e.g., `ENV PORT=8080 | EXPOSE 8080` + `Configuration metadata (zero-size layers)` extending $37\text{px}$ outside a $473\text{px}$ card).
      - **Mandatory fix**:
        - Either split into two structured vertical lines (`<text y="16">` and `<text y="28">`).
        - OR anchor the secondary text at the right edge with `text-anchor="end"` and enforce at least $16\text{px}$ inner padding: `x = container_width - 16px`, verifying that `x - (char_count * 5.5px) > x_left + (left_chars * 6.5px) + 24px`.
        - Never place long parentheticals or explanations on the same horizontal row without measuring text length against the remaining width.

20. **Bottom Takeaway, Core Principle, and Formula Banner Standards (Zero Banner Boundary Blowout)**:
    - In horizontal bottom summary rails or principle banners (typically spanning $w = 890\text{px}–1,120\text{px}$ with a leading badge such as `CORE PRINCIPLE`, `BEST PRACTICE`, or `SIZING FORMULA`):
      - **Strict Prohibition of Single-Line Sentences $>75$ Characters**: Never place an unmetered, descriptive prose sentence longer than $70–75$ characters on a single `<text>` line beside a leading pill.
      - **The Blowout Mechanism**: At `font-size="11.5"` and `font-weight="600"`, characters average $7.0\text{px}–7.5\text{px}$ wide. A 150-character sentence occupies $\approx 1,080\text{px}$. When placed beside a 140px badge ($x_{\text{text}} \ge 160\text{px}$), the total horizontal span exceeds $1,240\text{px}$, blowing through the right container boundary ($970\text{px}$) and escaping past the canvas edge ($1,040\text{px}$) by over 200 pixels!
      - **Mandatory 2-Line Structured `<tspan>` Layout**: Whenever a takeaway, principle, or formula description exceeds 75 characters:
        1. Set the banner container height to at least $h \ge 44\text{px}$ (e.g. $44\text{px}–48\text{px}$).
        2. Center the leading badge vertically ($y = 10\text{px}$, $h = 24\text{px}$, $rx = 4\text{px}$, font size $9.5\text{px}$).
        3. Structure the explanation into two distinct vertical lines using `<tspan x="..." dy="...">`:
           - Line 1: `dy="0"` at $y = 19\text{px}$ (font size $10\text{px}$ or $10.5\text{px}$, max 85 characters).
           - Line 2: `dy="14"` at $y = 33\text{px}$ (font size $10\text{px}$ or $10.5\text{px}$, max 85 characters).
        4. Use bullet points (`•`) or logical sentence breaks between lines.
      - **Mandatory $\ge 60\text{px}$ Right-Edge Clearance**:
        Verify programmatically and visually:
        $$x_{\text{start}} + (\text{char\_count}_{\text{longest\_line}} \times 6.5\text{px}) \le \text{banner\_width} - 60\text{px}$$
        Never allow banner text to approach closer than 40px to the right border.

21. **Candidate Plan, Decision Node, and Inner Diagnostic Cards**:
    - Inside inner diagnostic boxes, candidate execution plans (e.g., `REJECTED` vs. `SELECTED`), or comparison rows ($w \approx 380\text{px}–430\text{px}$):
      - Single-line metric and status summaries (such as cost, row counts, and latency) must strictly budget text length to **$\le 55–60$ characters** at `font-size="9"`.
      - Never place full diagnostic strings (e.g. `Inspects 10,000,000 rows. Cost: 245,000 | Latency: 9,200 ms | Heavy Disk I/O.`) on an unmetered single line without measuring against inner container padding.
      - Use concise tokens: `Full scan: 10M rows | Cost: 245,000 | Latency: 9,200 ms (High Disk I/O)` ($\le 350\text{px}$ width) to preserve at least $40\text{px}–60\text{px}$ of clean breathing space before the card's right border.

#### Final Text-Fit Gate

SVG <text> does not wrap automatically. Before accepting a new or edited
SVG:

1. Identify the actual container and safe area for every title, description,
   table cell, badge, code sample, and long token. Include the intended
   inner padding on all sides.
2. Measure each rendered text line, including its tspan children, in the
   same coordinate space as its container. In a browser, use getBBox() and
   account for parent transforms; when browser measurement is unavailable,
   inspect a rendered image at full size and at reduced display widths.
3. Confirm the complete text bounds fit inside that safe area. Check the
   right edge and the bottom edge explicitly; a valid XML file or successful
   Sphinx build does not prove that text fits.
4. For side-by-side labels and descriptions, reserve enough width for the
   longest label and its description. If either crosses the other or the
   card edge, stack each label above its description and increase row
   spacing or card height. Do not keep fixed column positions that only fit
   short rows.
5. Reflow long prose. For token strings, URLs, or commands that cannot wrap
   naturally, split them into meaningful parts or show an explicitly
   shortened example with an ellipsis. Never hide overflow with clipping or
   shrink text until it becomes difficult to read.

Repeat the measurement after changing copy, font, font size, padding, card
geometry, or transforms. Inspect both light and dark renders because theme
styles can change the visible result.

For repeated process cards:

- Headings should normally remain around one or two lines.
- Descriptions should normally remain around two or three concise lines.
- If content requires more room, adjust the card instead of allowing
  overflow.

Never solve a structural text problem by repeatedly moving individual text
elements by a few pixels.

Change the layout.

Possible structural fixes include:

- Rewrap the copy.
- Shorten unnecessary wording without changing meaning.
- Widen the container.
- Increase container height.
- Move the text block.
- Move the illustration.
- Change the path.
- Resize the viewBox.
- Add a leader line.
- Redistribute neighboring elements.

#### Text Overflow and Containment Prevention

Every label, pill, badge, and description must fit entirely within its
bounding shape:

- Use character counts only for rough drafting; proportional fonts, bold
  text, monospace text, emoji, and mixed tspan styles need rendered
  measurement.
- If text exceeds container width, wrap it into multiple tspan elements
  with appropriate dy spacing, or widen the container.
- Never let text touch or overflow the right or bottom border of its
  enclosing box.
- Maintain at least 12px to 16px of horizontal inner padding between text
  and container boundaries.

#### Container Card Height for Secondary UI Badges and Port Chips

When a container card (e.g., an Ethernet Switch, Server, or Gateway card) contains secondary port chips, role badges, or action tags:

1. **Vertical Row Separation:** Badges must never share horizontal or vertical space with the card title or subtitle text.
2. **Adequate Card Height:** Ensure the container card has sufficient height ($\ge 95\text{px}$) to accommodate:
   - Header band: `y=0..24`
   - Card Title: `y=46`
   - Card Description: `y=64`
   - Dedicated Badge Row: `y=72..92` (bottom margin $\ge 6\text{px}$ before card border).
3. **Zero Collision:** Verify visually and programmatically that no badge rectangle overlaps or intersects title/description text baselines.

#### Independent Translation Groups for Repeated Elements

When rendering repeated summary chips, parameter badges, or multi-column data cards:

1. **Wrap in Dedicated `<g transform="translate(x, y)">`:** Every repeated item—including its background `<rect>` and all accompanying `<text>` and `<tspan>` elements—must be enclosed inside its own translation group.
2. **Prevent Zero-Offset Text Collapses:** Never specify `x="..."` on `<rect>` while leaving `<text>` untranslated with `x="0"` or `x="8"`. Omitting individual translation groups causes all text labels across all columns to collapse and stack illegibly in the first box.

---

### Card and Node Rules

When a diagram uses repeated cards or nodes, related cards should be
intentionally consistent.

Review:

- Height
- Width
- Corner radius
- Border
- Shadow
- Internal padding
- Icon position
- Heading position
- Description position
- Vertical rhythm

Use identical dimensions when the content supports them.

Small content-aware differences are acceptable when they improve
readability.

Do not force every card to identical dimensions if doing so causes overflow
or excessive empty space.

Keep repeated-card gaps visually consistent.

Most importantly, reserve enough horizontal or vertical space for
connectors.

Do not make cards so wide that the arrows between them become tiny
fragments.

#### Keep Borders in Front (Mandatory)

MANDATORY: Always keep card borders in front.

In SVG, painting order follows document order. A path header or inner fill
drawn after a bordered rect will paint over the card's outer border stroke,
causing clipped, dimmed, or missing top borders. Always render the border
as an unfilled stroke overlay (fill="none") as the topmost element in the
card's DOM group.

##### Card Header Corners

When a colored header sits directly above a card body:

- Preserve the existing top-left and top-right corner radii.
- Make the header's bottom-left and bottom-right corners square.
- Keep the overall card's rounded bottom corners unchanged.
- Align the header with the card's inner edges so it meets the body
  without a gap, overlap, or doubled border.

An SVG `<rect rx="...">` rounds all four corners. Never use `<rect rx="...">` for a card
header that needs square bottom corners. That rounds the bottom-left and bottom-right corners
and leaves awkward notches and gaps against the card's sidewalls.
Instead, always use a `<path>` with top arcs and square bottom corners (`radius = 0`):

```xml
<!-- Example: Card width w=160, header height h=26, top corner radius r=8, bottom radius 0 -->
<path d="M 0 8 Q 0 0 8 0 L 152 0 Q 160 0 160 8 L 160 26 L 0 26 Z" fill="var(--diagram-success-surface)"/>
<line x1="0" y1="26" x2="160" y2="26" stroke="var(--diagram-success-border)" stroke-width="1"/>
```

Never draw a card's border on the underlying background shape when child
fills exist. Instead, every card with a colored header or inner fill must
be constructed using this exact layering order:

  1. Card background fill (with drop shadow)
  2. Header background fill (rounded top corners, square bottom corners)
  3. Optional header separator line
  4. Inner content: text, badges, icons, pills
  5. CRITICAL: Outer card border brought to the front as the top-most layer

This guarantees that the outer border is 100% visible, crisp, unbroken,
and never obscured by child elements or header fills.

---

### Color Contrast and Dark Mode Legibility

#### 1. Dual-Sided Contrast Rule (Zero Dark-on-Dark and Zero Light-on-Light)

Never hardcode dark text colors (such as `#047857`, `#1D4ED8`, `#92400E`, `#1E293B`)
on surfaces that become dark in dark mode.

Equally critically: **Never hardcode white text (`#FFFFFF`) on solid fills, badges, pills, or circular step indicators (`fill="var(--diagram-accent)"`, `fill="var(--diagram-success)"`, `fill="var(--diagram-warning)"`)!**

In dark mode, brand and status tokens adapt to bright, luminous pastel shades so they pop against dark backgrounds:
- `--diagram-accent`: `#60A5FA` (Sky Blue)
- `--diagram-success`: `#34D399` (Mint Green)
- `--diagram-warning`: `#FBBF24` (Amber)

When white text (`#FFFFFF`) is placed on these luminous fills, contrast plummets:
- White on `#60A5FA`: **2.54:1** (fails WCAG AA 4.5:1)
- White on `#34D399`: **1.92:1** (fails WCAG AA 4.5:1)
- White on `#FBBF24`: **1.42:1** (fails WCAG AA 4.5:1)

This results in washed-out, blurry, unreadable text on dark screens.

#### 2. Standard Contrast Solutions for Badges and Pills

Always implement one of the three verified patterns below:

##### Pattern A: Theme-Aware Badge Text Tokens (Default for Solid Pills)
Define contrast tokens across all four theme blocks (`:root`, `@media (prefers-color-scheme: dark)`, `[data-theme="dark"]`, `[data-theme="light"]`):
```css
/* Light Mode */
--badge-accent-text: #FFFFFF;
--badge-success-text: #FFFFFF;
--badge-warning-text: #FFFFFF;

/* Dark Mode */
--badge-accent-text: #0F172A;   /* 7.24:1 against #60A5FA (WCAG AAA) */
--badge-success-text: #022C22;  /* 7.88:1 against #34D399 (WCAG AAA) */
--badge-warning-text: #451A03;  /* 8.50:1 against #FBBF24 (WCAG AAA) */
```
Bind text elements to these tokens with fallback:
```xml
<rect x="765" y="187" width="80" height="18" rx="4" fill="var(--diagram-accent, #2563EB)"/>
<text x="805" y="200" font-family="Inter,Arial,sans-serif" font-size="10" font-weight="800" fill="var(--badge-accent-text, #FFFFFF)" text-anchor="middle">GET METHOD</text>
```

##### Pattern B: Jewel-Tone Surface with Luminous Border (When White Text Must Be Preserved)
When white text is required for branding, swap the badge background in dark mode from bright pastel to deep jewel-tone solid fill, accented by a 1px glowing border:
```xml
<rect width="84" height="24" rx="4" fill="var(--diagram-accent-solid, #1E40AF)" stroke="var(--diagram-accent, #60A5FA)" stroke-width="1"/>
<text x="42" y="16" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="750" text-anchor="middle" fill="#FFFFFF">8080</text>
```

##### Pattern C: Tinted Surface + Border + Accent Text (For Secondary Chips & Tags)
For secondary status chips, HTTP method tags, or category tags:
```xml
<rect width="128" height="22" rx="4" fill="var(--diagram-accent-surface, #EFF6FF)" stroke="var(--diagram-accent-border, #BFDBFE)" stroke-width="1"/>
<text x="64" y="15" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--diagram-accent, #2563EB)">NAT TRANSLATION</text>
```

#### 4. Semantic Accent vs. Body Text Contrast Rule (Zero Colored Body Sentences on Dark Containers)

Inside dark, tinted, or accent card containers (e.g., database service cards, runtime cache blocks, risk/warning cards):

1. **Accent Colors Are Strictly for Badges, Chips, and Keyword Prefixes**:
   - Accent CSS variables (`var(--accent-*)`, `var(--lifecycle-*)`, `var(--step-*)`, `var(--diagram-*)`) are reserved strictly for:
     - Badge/chip background pills
     - Section icons
     - Bold keyword prefixes (e.g., `<tspan font-weight="700" fill="var(--accent-heavy)">Risk:</tspan>`)
2. **All Body Text, Attributes, and Explanations Must Use Text Tokens**:
   - Secondary attributes (such as `Internal Port: 5432`, `Attached to persistent volume`), configuration descriptions, and explanatory sentences MUST use high-contrast text tokens:
     - `fill="var(--text-primary)"` for headings and primary attributes.
     - `fill="var(--text-secondary)"` for descriptions and secondary details.
     - `fill="var(--text-muted)"` for tertiary parentheticals.
3. **Never Color Entire Body Sentences in Accent Colors**:
   - Coloring multi-word sentences (e.g. `Risk: Unnecessary CVE surface, build credentials exposure...`) in red or green on tinted cards makes them unreadable in dark mode.
   - Use structured tspans to isolate the colored keyword while keeping the body text crisp and high-contrast:
     ```xml
     <text x="14" y="90" font-size="9">
       <tspan font-weight="700" fill="var(--accent-heavy)">Risk:</tspan>
       <tspan fill="var(--text-primary)"> Unnecessary CVE surface, build credentials exposure, slow deployments</tspan>
     </text>
     ```

#### 3. Takeaway and Principle Banner Standards

In bottom takeaway, principle, or diagnostic summary banners:
1. **Never use repeated whitespace characters:** Do not use `xml:space="preserve"` with strings like `"IP Addressing:   "` to push descriptions across. Whitespace rendering varies unpredictably across browsers.
2. **Explicit column alignment:** Use `<tspan x="...">` with dedicated column offsets so labels and descriptions align on crisp vertical rails:
```xml
<text x="70" y="691" font-size="12">
  <tspan font-weight="700" fill="var(--diagram-title, #0F172A)">IP Addressing:</tspan>
  <tspan x="215" fill="var(--diagram-text, #1E293B)">Uniquely identifies interfaces; private blocks (RFC 1918) cannot traverse backbones without NAT.</tspan>
</text>
<text x="70" y="713" font-size="12">
  <tspan font-weight="700" fill="var(--diagram-title, #0F172A)">Hop-by-Hop Routing:</tspan>
  <tspan x="215" fill="var(--diagram-text, #1E293B)">Routers match the longest destination prefix in the FIB table, decrement TTL, and forward packets toward next hops.</tspan>
</text>
```
3. **Safe right margin:** Ensure `column_offset + description_width <= banner_width - 60px` to guarantee breathing room before the right border.
4. **Mandatory 2-Line `<tspan>` Structure for Long Explanations ($\ge 75$ Characters):**
   - Never place a single sentence longer than $70–75$ characters beside a leading badge (such as `CORE PRINCIPLE` or `BEST PRACTICE`).
   - Split long explanations into two structured vertical lines ($y=19$ and $y=33$ inside $h=44\text{px}$ banner, font-size $10\text{px}$ or $10.5\text{px}$):
```xml
<g transform="translate(35, 394)">
  <rect width="970" height="44" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1"/>
  <rect x="12" y="10" width="118" height="24" rx="4" fill="var(--diagram-accent)"/>
  <text x="71" y="26" font-family="Inter,Arial,sans-serif" font-size="9.5" font-weight="800" fill="var(--badge-accent-text)" text-anchor="middle">CORE PRINCIPLE</text>
  <text x="145" y="19" font-family="Inter,Arial,sans-serif" font-size="10" font-weight="600" fill="var(--diagram-title)">
    <tspan x="145" dy="0">• Query optimization eliminates runtime execution waste by selecting optimal access paths.</tspan>
    <tspan x="145" dy="14">• Materialized views trade disk space to eliminate recurring multi-table aggregation compute.</tspan>
  </text>
</g>
```
5. **Zero Boundary Blowout Verification:** The longest line's rightmost pixel coordinate $x + w$ must terminate at least $60\text{px}–100\text{px}$ before the banner card's right boundary.

---

### Arrow and Connector Rules

Connectors are functional visual elements. They must clearly communicate
relationships and direction.

#### General Connector Requirements

- Use connectors only when they communicate a real relationship.

#### Zero-Gap Border Anchoring Rule (Mandatory Edge-to-Edge Touch - Zero Floating Arrows)

Directional connector lines, state transitions, and flow arrows must NEVER float in empty air with gaps separating them from the cards they connect:

1. **Direct Boundary Touch**:
   - Every connector line or path MUST start directly on the source card's outer border edge ($x_1 = x_{\text{source}} + w_{\text{source}}$, or $x_1 = 0$ in local coordinates translated to the card border).
   - Every connector line or path MUST end directly on the destination card's outer border edge ($x_2 = x_{\text{target}}$).
2. **Zero Offset Flaws**:
   - Never write arbitrary offsets like `x1="8"` or `x2="35"` when the gap between cards is $50\text{px}$. An arrow starting 8px inside the gap and ending 7px before the target card floats in mid-air and visually disconnects the pipeline.
3. **Elbow and Vertical Path Coordinates**:
   - When routing an elbow path (e.g., from step 3 bottom down and left to step 4 top):
     ```xml
     <path d="M 405 136 L 405 158 L 245 158 L 245 180" fill="none" stroke="var(--accent-flow)" stroke-width="2" marker-end="url(#arrow)" />
     ```
     - Start point `M 405 136` must exactly match the source card's bottom center border ($y = 48 + 88 = 136$).
     - End point `L 245 180` must exactly match the destination card's top center border ($y = 180$).
     - Leaving vertical gaps (e.g. starting at $y=140$ or ending at $y=175$) fails review.

#### Connector Annotation Pill Clearance Rule (Minimum 6px–8px Breathing Gap)

When placing a descriptive chip, badge, or annotation pill above (or below) a horizontal connector line (e.g., `push`, `pull`, `REST API`, `gRPC`):

1. **Minimum Vertical Breathing Room**:
   - Enforce at least **6px to 8px of clear vertical clearance** between the pill's container border and the outer edge of the stroke:
     $$\text{clearance} = |y_{\text{pill\_edge}} - y_{\text{stroke\_edge}}| \ge 6\text{px}$$
2. **Never Graze the Connector Stroke**:
   - Placing a pill at $y=-18$ with $h=15$ above a line at $y=0$ (stroke-width 2.5) leaves a bottom edge at $y=-3$ and a stroke top at $y=-1.25$—a minuscule gap of only $1.75\text{px}$. The pill visually sits on top of the stroke without breathing room.
   - Adjust the pill translation to $y=-24$ with $h=16$ (bottom at $-8$), providing a clean $6.75\text{px}$ gap from the stroke top.
3. **Centered Monospace / Uppercase Typography**:
   - Center text vertically within the pill: for a pill spanning $[-24, -8]$ (center at $-16$), place text baseline at $y=-13$.
- Every directed connector must have an obvious direction.
- Arrowheads must be clearly visible at normal display size.
- Arrowheads must remain visible after responsive scaling.
- Connector strokes must have sufficient contrast.
- Connector strokes must have sufficient visual weight.
- Keep connector styling consistent across comparable relationships.
- Keep sufficient empty space around the connector.
- Do not allow arrows to disappear into card borders.
- Do not allow connectors to run underneath cards.
- Do not allow connectors to run underneath text.
- Do not allow connectors to run through icons.
- Do not make arrows so short that only the arrowhead is visible.
- Do not let arrowheads become tiny purple or colored fragments between
  cards.
- Do not use weak or ambiguous connector geometry.

If cards are too close together for a clear arrow, move or resize the
cards. Do not squeeze the arrow into the remaining gap.

#### Flow Lines and Embedded Callout / Description Pills

When a flow line, connector, or data stream passes through or carries an
embedded callout pill, badge, or description box:

1. Exact vertical centering: The vertical center of the description box
   (box_y + box_height / 2) must exactly equal the line's y coordinate:
   box_y = line_y - (box_height / 2)
   For example, for a line at y=212 and a box of height 30, place the box
   at y=212-15=197.
2. Never place boxes tangentially to the line: Do not position the box so
   that the line grazes its top or bottom stroke.
3. Consistent alignment across paired tracks: In request/response or
   bidirectional flows, ensure both outbound and inbound callout boxes
   follow the identical vertical center calculation on their respective
   lines.
4. Clean layering: Ensure the callout box has a solid or surface fill and
   is ordered after the path in the SVG DOM so the line neatly enters the
   box's left side and exits its right side.

#### Separation of Connector Lines and Step Labels (Zero Text Collision)

Connector lines, dashed rails, and animated moving packet dots must NEVER run directly through, across, or behind text labels, step badges, or description pills:

1. **Clear vertical distance:** Place step badges and text blocks with comfortable vertical clearance ($\ge 8\text{px}$) above or below horizontal connector lines.
2. **Dedicated inter-node gaps:** In hierarchical or stepped node diagrams (e.g., Root → TLD → Authoritative), place referral badges in the clear horizontal gap between cards above the line rather than straddling the card borders or covering line corners.
3. **Line breaks around pills:** If a label pill must sit directly on a connector path, explicitly break the line before the pill and resume after it, or place an opaque solid background plate (`fill="var(--diagram-surface)"`) behind the text so neither dashed strokes nor animated packet dots cross through the typography.

#### SVG Marker Arrowhead Orientation (`orient="auto"` and Reverse Vectors)

When using `<marker id="..." orient="auto">` for line and path arrowheads:

1. **Standard $+X$ (0°) Local Definition:**
   The arrowhead path inside `<marker>` must ALWAYS be drawn pointing toward $+X$ (rightwards) in local coordinates:
   ```xml
   <marker id="arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto">
     <path d="M 1 2 L 8 5 L 1 8 Z" fill="var(--diagram-accent-blue)"/>
   </marker>
   ```
2. **Never pre-flip marker paths for reverse lines:**
   When a `<line>` or `<path>` is drawn from right to left (e.g. `x1="920" y1="274" x2="145" y2="274"`), the path's tangent vector at the endpoint points LEFT ($180^\circ$). The SVG renderer automatically applies a $180^\circ$ rotation to the marker. If the marker path is pre-drawn pointing left (e.g. `d="M 8 2 L 2 5 L 8 8 Z"`), the $180^\circ$ tangent rotation causes a double-inversion ($180^\circ + 180^\circ = 360^\circ$), resulting in an arrowhead that points backward (facing right instead of left)!
3. **Universal Marker Rule:**
   A single standard $+X$ marker definition works correctly for all directions (left, right, up, down, diagonal) when using `marker-end` and `orient="auto"`. Avoid creating separate "left-facing" marker definitions with pre-flipped paths.

#### Vertical Timeline and Step Sequence Spine Termination (Zero Retaining Lines Below Final Step)

In numbered vertical or horizontal step sequences (e.g. Steps 1 to 5, or Steps 1 to 7):

1. **Exact termination at final step center:**
   The connector spine line (`<line>`) and animated packet motion path (`<animateMotion>`) MUST terminate
   at the exact geometric center (`cx`, `cy`) of the final step indicator circle:
   `y2 = final_step_cy` (or `x2 = final_step_cx` for horizontal sequences).
2. **Zero retaining line or overshoot:**
   The spine line must NEVER extend, overshoot, dangle, or retain into whitespace below or past the final step.
   Terminate the line cleanly at the final circle's anchor so no orphan line segments hang into the bottom card padding.
3. **Synchronize line and animation endpoints:**
   Ensure the `path` attribute of `<animateMotion>` (`M start_x start_y L dest_x dest_y`) uses the identical
   termination coordinate as the visible `<line>` element.

#### Mandatory Node Face Midpoint Rule (Zero Corner or Arbitrary Edge Anchoring)

When connecting nodes, cards, or boxes via top, bottom, left, or right faces:

1. **Top and Bottom Connections (Vertical Face Midpoint)**:
   Any connector originating from or terminating at a top or bottom boundary of a
   card or node MUST anchor at the exact horizontal midpoint of that face:
   `anchor_x = node_x + (node_width / 2)`
   - **Never anchor to corners or arbitrary bounding coordinates:** Never grab
     `x = node_x` (the top-left corner) or `x = node_x + width` (the right edge)
     when drawing a vertical drop, bypass, or lifecycle return connector. This
     causes the connector to sprout awkwardly from a rounded corner or sidewall
     instead of the node's architectural anchor.
   - For example, if a View node is declared as `<rect x="660" y="260" width="215" .../>`,
     any return connector from its bottom face MUST start at `x = 660 + (215 / 2) = 767.5`,
     never at `x = 660`.
2. **Left and Right Connections (Horizontal Face Midpoint)**:
   Any connector originating from or terminating at a left or right boundary of a
   card or node MUST anchor at the exact vertical midpoint of that face:
   `anchor_y = node_y + (node_height / 2)`
   - Never anchor to top or bottom corners when drawing horizontal connectors.
3. **Multi-Port Symmetrical Distribution**:
   When multiple distinct connectors attach to the same node boundary (e.g. separate
   Read and Write channels, or multiple dependency arrows):
   - Space the connection ports symmetrically around the face midpoint.
   - Never bunch them into a corner or leave one centered while another is jammed
     against an edge.
4. **Multi-Segment Connector Label Centering**:
   When a connector runs orthogonally (e.g. View → down → horizontal → up → Browser):
   - Any accompanying explanatory text label along the horizontal return segment
     MUST be centered at the exact midpoint of that segment:
     `label_x = (source_x + dest_x) / 2`
   - Re-calculate and update this center whenever connector anchor coordinates change
     so labels never appear lopsided.

#### Strict Orthogonal (90° and 180°) Routing and Rounded Fillet Rule (Zero Diagonal Slants or Wavy Splines)

When connecting columns, stages, or cards across visual gutters or containers:

1. **Strict 90° and 180° geometric orientation:**
   Every connector path MUST consist solely of orthogonal segments:
   - Strictly horizontal segments ($0^\circ$ or $180^\circ$, along constant Y).
   - Strictly vertical segments ($90^\circ$ or $270^\circ$, along constant X).
   - **Zero diagonal slants:** Never draw direct diagonal lines that strike target card boundaries at arbitrary non-perpendicular angles.
   - **Zero wavy splines or S-curves:** Never use arbitrary continuous cubic Bezier curves (`C x1 y1, x2 y2, ...`) that create undulating, snake-like paths between cards.

2. **Rounded corner fillets (Zero sharp 90° miters, zero sharp corners to edges):**
   - Transitions between horizontal and vertical segments MUST use smooth rounded corner fillets (using quadratic Bezier `Q` or elliptical arc `A` commands with corner radius $r = 3\text{px}$–$6\text{px}$).
   - Never leave sharp $90^\circ$ miter corners.
   - **Perpendicular border entry:** Connectors must always exit the source boundary horizontally at $180^\circ$/$0^\circ$ and enter the target boundary horizontally at $0^\circ$/$180^\circ$. This guarantees that the arrowhead lands perfectly perpendicular against the card edge without any tilt or sharp collision angle against the container stroke.

3. **Standard quadratic fillet path construction:**
   For a horizontal-to-vertical-to-horizontal step from $(x_1, y_1)$ to $(x_2, y_2)$ with midpoint $x_{\text{mid}} = (x_1 + x_2) / 2$ and corner radius $r$:
   ```text
   M x1 y1
   L (x_mid - r) y1
   Q x_mid y1 x_mid (y1 + sign * r)
   L x_mid (y2 - sign * r)
   Q x_mid y2 (x_mid + r) y2
   L x2 y2
   ```

#### Direct Component-Level vs. Stage-Level Connector Scope (Inner Card vs. Outer Container Anchoring)

When building multi-column architectural diagrams where high-level stage containers group child sub-cards:

1. **Granular 1-to-1 component connectors (Direct inner card linking):**
   When individual sub-components or pipeline items map 1-to-1 to corresponding sub-components in the next column (e.g. Raw Text Ingestion $\rightarrow$ Text Transformer, Images $\rightarrow$ Vision Transformer, Audio $\rightarrow$ Audio Encoder):
   - The connector line MUST originate directly from the outer boundary of the specific **inner source card** (`node_x + width`) and terminate directly at the outer boundary of the specific **inner destination card** (`target_x`).
   - **Never terminate at the outer container shell:** Do not anchor the line to the outer column boundary, leaving it floating in the gutter without reaching the actual data processor.
   - **Full visual continuity:** The line and animated data packets must cross through the source container's right padding, across the column boundary stroke, across the inter-column gutter, across the target container's boundary stroke, and across the target container's left padding, landing cleanly on the target inner card.

2. **Stage-level / aggregation connectors (Outer container boundary linking):**
   When an entire container, pipeline phase, or multi-component stage feeds into the next stage as a unified whole (e.g. Stage 2 Deep Encoders $\rightarrow$ Stage 3 Dense Vector Space):
   - The connector line MUST bridge cleanly between the **outer container card boundaries** (`outer_source_x + width` $\rightarrow$ `outer_target_x`).
   - **Never penetrate into unrelated inner cards:** Do not let a stage-level arrow puncture through container padding into an arbitrary child component (such as an audio convolution block or code block). It must span the inter-stage gutter between outer card strokes.

3. **DOM layering for boundary-crossing connectors:**
   - When connectors bridge between inner cards across outer container boundaries, the connector group in the SVG DOM must be declared **after** the parent container background fills so that lines and moving packet streams remain 100% visible across internal container padding.
   - The connector path must terminate exactly at the outer boundary of the target inner card (`target_x`), never penetrating into the inner card fill or crossing over child text and badges.

#### Directed SVG Connectors

Prefer one SVG line or path with marker-end for each directed connection.

Do not construct a connector using a separately positioned polygon or
triangle for the arrowhead unless there is a compelling technical reason.

Keep connector, marker, endpoint, and target in compatible coordinate
systems.

Arrow markers should have:

- an explicit padded viewBox
- a centered refY
- a correctly positioned refX
- appropriate marker dimensions
- markerUnits="userSpaceOnUse" when consistent visible size is required
- markerUnits="strokeWidth" when the arrowhead should scale predictably
  with the connector stroke

Do not choose marker dimensions from source values alone. Render the
complete connector and confirm that the shaft remains visible, the
arrowhead is neither oversized nor a tiny fragment, and the marker
terminates at the target boundary.

Use line caps that do not visually protrude underneath the arrowhead.

Arrowheads must:

- meet the shaft cleanly
- share the shaft axis
- point directly toward the intended target
- remain outside target fills
- avoid covering target borders

Add an HTML comment above important connectors explaining what they
connect.

#### Paired Branch Connectors

When two or more connectors leave the same decision node as a matched
branch:

- Design the paths as a pair before finalizing either path.
- Use the same stroke, marker, cap, join, and general curvature treatment.
- Start the branches from visually balanced points on the source shape.
- Use mirrored or deliberately corresponding control points when the layout
  is symmetric.
- Keep the branch labels close to their own paths and clearly separated
  from the shafts and arrowheads.
- Check the full path, not only its endpoint.
- End each arrow at the actual target boundary.

Render both branches together at full and reduced sizes. Do not approve
one branch in isolation when the user asks for a matched pair.

---

### Horizontal Process-Flow Rules

For diagrams containing a sequence of horizontal process cards:

- Keep connectors horizontally centered relative to their cards.
- Keep arrows inside the clear gap between cards.
- Preserve enough gap to show both the shaft and arrowhead clearly.
- Use consistent arrow style across the entire sequence.
- Ensure the complete flow can be recognized immediately without reading
  every label.

The arrows should visually form a continuous sequence. They must not
appear as disconnected decorative marks.

---

### Curved and Dashed Connector Rules

Curved or dashed connectors may be used for:

- secondary relationships
- supporting data
- external inputs
- optional flows
- feedback paths

However:

- The path must remain easy to follow.
- The curve must not collide with cards.
- The curve must not collide with labels.
- The endpoint must be clear.
- The arrowhead must remain clearly visible.
- A secondary connector may be visually lighter than the main flow, but
  not ambiguous.
- The path should terminate at the receiving concept rather than at an
  arbitrary empty coordinate.

When a secondary source feeds a process step, the visual should make that
dependency obvious.

---

### Connector Problem Propagation Rule

Whenever an arrow, connector, marker, label, overflow, clipping, spacing,
alignment, or icon-consistency problem is discovered in one infographic:

1. Fix the reported infographic.

2. Search the repository for other infographics that use:
   - the same SVG pattern
   - the same connector implementation
   - the same marker definition
   - the same card layout
   - the same copied structure
   - the same design family

3. Render and inspect the related graphics.

4. Fix the same defect wherever it occurs.

5. Do not wait for the user to report every affected page individually.

This applies especially to:

- unclear arrowheads
- tiny connector gaps
- connectors hidden behind cards
- disconnected arrow shafts
- text overflow
- clipped text
- insufficient card padding
- repeated icon inconsistency
- bad label placement
- incorrect responsive behavior
- excessive empty canvas space

A problem discovered in one infographic should be treated as a possible
family-level regression.

---

### Icon Rules

Icons must have semantic purpose.

#### Existing Badge and Icon Treatment

Before creating or replacing an icon, inspect the other icons in the same
infographic and identify the established treatment:

- Badge shape and size.
- Badge fill and contrast behavior.
- Icon fill or stroke color.
- Icon scale, visual weight, and internal padding.
- Center point and alignment relative to the card or concept label.

Reuse the existing badge geometry and icon transform when the request asks
for consistency. Do not introduce an unbadged icon into a repeated badge
system or invent a new circle size when a matching example already exists.

For inverse-contrast treatments, preserve the symbol, dimensions, spacing,
and alignment, then swap only the badge and icon colors required for
legibility. Keep the icon fully inside its badge and keep the badge
comfortably inside its parent card, node, or diamond.

Use icons that:

- represent the concept clearly
- belong to the same visual family
- use compatible stroke or fill styles
- use consistent visual weight
- use consistent dimensions
- align consistently across repeated cards

Remove:

- stray strokes
- construction lines
- accidental shapes
- arbitrary internal symbols
- visually inconsistent icons

Do not mix noticeably different icon styles in one infographic.

---

### Typography Rules

Use a consistent professional sans-serif typography system unless the
project intentionally defines another family.

Maintain hierarchy between:

1. Category or eyebrow label
2. Infographic title
3. Section label
4. Card or concept title
5. Description
6. Footer or metadata

Do not introduce a visibly different display font merely for one title if
it conflicts with the established project typography.

For related graphics, keep typography visually consistent even when
compositions differ.

Ensure:

- headings remain readable
- body text has sufficient contrast
- descriptions are not excessively small
- multiline text has comfortable line-height
- font weights do not become unnecessarily heavy

The infographic should look like part of the documentation system, not a
disconnected poster.

---

### SVG Accessibility and Source Requirements

SVG files must be self-contained and accessible.

Required:

- Include a valid viewBox.
- Preserve responsive scaling.
- Include a useful title element.
- Include an accurate desc element.
- Use real text elements for labels whenever practical.
- Escape special XML characters.
- Avoid remote images.
- Avoid external fonts.
- Avoid scripts.
- Avoid hidden dependencies.
- Keep all text inside the viewBox.
- Keep all geometry inside the viewBox.
- Keep connectors readable in source.
- Keep unrelated structural elements on separate lines.
- Keep text elements and their nested tspan elements together when source
  line breaks could alter rendering.

Keep SVG title, SVG description, page alt text, and Sphinx figure caption
aligned with the final visual.

Do not duplicate nearby explanatory text inside the SVG footer unless the
footer contributes genuinely new information.

---

### Responsive SVG Rules

An SVG should remain understandable after scaling.

Check at approximately:

- 100% available width
- 75% available width
- 50% available width

Also inspect desktop-, tablet-, and mobile-equivalent rendered widths.

At every tested size verify:

- No text overflow
- No clipped text
- No element leaves the viewBox
- No card overlaps another card
- No connector disappears
- Arrowheads remain visible
- Flow direction remains obvious
- Icons remain recognizable
- Text remains readable
- Labels remain attached to the correct concept
- Padding remains visually sufficient

Do not assume an SVG is responsive merely because it has a viewBox.

---

### Purposeful Animation Standards

Add animation to infographics wherever dynamic motion materially clarifies
the topic.

#### When to Animate

Include animation when the graphic represents:

- Packet and data flow: Client-to-server requests, reverse proxy routing,
  CDN cache bypasses, API handshakes, and database query loops.
- Sequential or multi-step execution: Numbered steps where observing the
  order of operations prevents confusion.
- Hierarchical referrals and branching: Resolvers querying Root, TLD, and
  Authoritative servers, or decision trees evaluating branch conditions.
- State transitions and caching: Cache hits vs. cache misses, TTL
  expirations, buffer flushes, and background synchronization pulses.
- Live signals and status: Heartbeats, health checks, active polling, and
  worker queue processing.

#### When NOT to Animate

Avoid animation when:

- The graphic is a static classification, cheat sheet table, syntax map,
  or static architecture inventory without directional flow.
- The motion is merely decorative, continuous spinning, flashing, or
  distracting from text readability.

#### Animation Implementation Rules

Every animated SVG must follow these technical requirements:

1. Self-contained CSS and SVG primitives: Use embedded CSS @keyframes
   (such as stroke-dashoffset, opacity, and subtle transform), and
   standard animate / animateMotion elements. Never rely on external
   JavaScript so that graphics render smoothly inside Sphinx .. figure::
   and img tags.

2. Loop duration and rhythm: Keep flow animations smooth and measured
   (typically 1.5s to 3s per cycle). Do not use jarringly fast movements.

3. Accessibility (Mandatory): Always include a reduced-motion media query
   to completely disable animations for users with motion sensitivity.
   Because SMIL timing attributes (dur, repeatCount) cannot be overridden
   via CSS, animated packet dots and moving markers must be hidden using
   display: none, while CSS stroke/dash animations are stopped with
   animation: none:

     @media (prefers-reduced-motion: reduce) {
       .flow-stream, .pulse-beacon, .animated-element, .flow-path {
         animation: none !important;
       }
       .flow-packet, circle[class*="dot"], circle[class*="packet"] {
         display: none !important;
       }
     }

4. Theme compatibility: Animated strokes, packet dots, and glows must use
   the diagram's CSS custom properties (--diagram-accent,
   --diagram-success, etc.) so that they look crisp in both light and dark
   themes.

5. No CSS transforms on animateMotion targets: Never apply CSS
   transform: scale() or translations to elements animated via
   animateMotion. In SVG, CSS transforms compute relative to the canvas
   origin or center, not the moving element's path-interpolated position.
   Doing so causes moving dots to drift away from their path line. If a
   pulsing effect is desired, animate CSS opacity only (or animate the
   SVG r attribute via animate attributeName="r").

6. Standardized and path-anchored packet dots: Use a single, clean packet
   marker (circle, typically r="4" or r="5") whose coordinates are
   strictly bound to the motion path. Do not overlay secondary oversized
   beacon circles. Keep packet dot sizes consistent across parallel or
   related flow tracks.

7. Preventing initial (0, 0) packet dot flash and static corner artifacts: When using
   animateMotion (both with `begin="0s"` and `begin > 0s`), browsers before the
   first animation tick—and static SVG rasterizers such as `rsvg-convert`—render
   the circle at its base coordinates `(0, 0)` inside the parent `<g>` transform.
   Always set `opacity="0"` on every `<animateMotion>` target circle and reveal it
   with either a synchronized `<animate attributeName="opacity" values="0;1;1;0" .../>`
   or `<set attributeName="opacity" to="1" begin="X.Xs"/>` so no stray dot ever
   appears at a card corner.

8. Layer stacking order: packet streams travel behind nodes (DOM order):
   In SVG DOM order, flow paths and moving packet dots that travel through
   or underneath nodes, servers, databases, or key markers must be declared
   in the DOM before the node shapes, fills, and text labels. Node backgrounds
   (with solid fills) and labels must paint on top so that moving packets
   glide underneath nodes without crossing over or obscuring text.

9. Guided animation guarantee: packets must follow visible connectors only (zero stray packets):
   Every `<animateMotion>` element must correspond to an actual, visible stroke line (`<line>` or `<path>`)
   with matching start and end coordinates. Never add moving packet dots across chevrons, tabs, header bars,
   or decorative containers where no visible flow connector exists. Users must never see dots moving freely
   without following an underlying visible connector rail.

10. Chronological sequencing in protocol flow and handshake animations:
    In protocol handshakes, sequential request-response exchanges, and multi-step lifecycle diagrams (e.g., DHCP DORA, TCP 3-way handshake, TLS negotiation, DNS recursive resolution):
    - Packets do NOT travel simultaneously across all rows. Step 2 cannot occur before Step 1 arrives; Step 3 cannot occur before Step 2 arrives.
    - Never animate all packet dots concurrently on identical intervals.
    - Sequence the moving dots over a unified cycle duration (e.g., $T = 4.8\text{s}$ with 1.2s per step) using synchronized `keyTimes`, `keyPoints`, and opacity transitions:
      - **Step 1 (0.0s – 1.2s)**: moves from sender to receiver, then fades out.
      - **Step 2 (1.2s – 2.4s)**: emerges at receiver and moves back to sender, then fades out.
      - **Step 3 (2.4s – 3.6s)**: emerges at sender and moves to receiver.
      - **Step 4 (3.6s – 4.8s)**: emerges at receiver and returns to sender to complete the cycle.
    - Only one packet is in flight at any given moment, strictly illustrating the sequential exchange order of the protocol.

11. Exact collinearity between diagonal connectors and `<animateMotion>` paths:
    In diagonal or radial node graphs (such as parallel fan-out/join, router branches,
    hierarchical trees, or supervisor-worker diagrams), never draw a visible `<line>`
    using manually nudged perimeter coordinates (`x1, y1, x2, y2`) while giving
    `<animateMotion>` a center-to-center `path="M cx1 cy1 L cx2 cy2"`. Even a 2px–5px
    slope mismatch makes the moving dot visibly drift off the line.
    - Declare the `<line>` behind solid-filled node shapes in DOM order, starting at the
      exact source center `(cx1, cy1)` and ending at the mathematically collinear target
      perimeter point along the center-to-center unit vector:
      $$x_2 = cx_1 + t \cdot (cx_2 - cx_1), \quad y_2 = cy_1 + t \cdot (cy_2 - cy_1), \quad t = \frac{L - (r_{\text{target}} + 2)}{L}$$
      where $L = \sqrt{(cx_2 - cx_1)^2 + (cy_2 - cy_1)^2}$.
    - Use those exact same collinear endpoints (or `M cx1 cy1 L cx2 cy2`) in
      `<animateMotion>` so the animated dot stays centered on the stroke from start to finish.

---

### Component Proportions and Storage Icon Geometry

Storage icons, database cylinders, and composite component shapes must
maintain balanced, user-friendly proportions:

1. Balanced aspect ratio: A cylindrical database icon should have an aspect
   ratio around ~2:1 to 2.5:1 (e.g., width 170px by height 70px–85px). Never
   use a flat ~4:1 pancake shape (e.g., 170px by 44px).
2. Vertical clearance for text: When containing two text lines (entity title
   and engine subtitle), the cylinder body must have a minimum height of
   65px–85px to provide at least 10px to 14px of breathing room from top and
   bottom rims, and 10px–12px between text lines.
3. Mathematically matched curves: Use an exact SVG elliptical arc
   (A rx ry 0 0 0 width y) for the bottom cylinder rim that matches the
   rx and ry of the top cap ellipse (<ellipse cx="..." cy="..." rx="rx" ry="ry"/>).
4. Vertical card equilibrium: Center database cylinders inside parent cards
   with balanced top and bottom padding (18px–24px) to prevent empty voids.

---

### Surgical SVG Edit Scope

Treat explicit constraints such as "only", "inside", "preserve", and "do
not change" as hard scope boundaries.

Before editing a narrowly scoped SVG request, record:

- The exact element or group that may change.
- The surrounding elements that must remain unchanged.
- The existing visual treatment that the change must match.
- The invariants that must remain stable, including viewBox, card geometry,
  text positions, connector endpoints, colors, and layout.

For a surgical edit:

- Modify only the named element and the minimum local attributes required.
- Do not reflow, rename, restyle, or reposition neighboring elements.
- Do not redesign the composition because a local element is being edited.
- Inspect related SVGs when useful, but do not edit other files unless the
  user requests family-wide changes or the reported defect clearly blocks
  the requested result.
- Review the diff after editing and confirm that it contains only the
  intended file and element-level changes.

When a request says that an icon, connector, label, or badge is the only
target, the final visual review must verify that every other named element
remains in its original position and treatment.

---

### Editing Existing SVG Families

Edit SVG assets directly when practical.

When a correction applies to a shared technical family:

1. Identify every affected member.
2. Inspect all members.
3. Apply the technical correction consistently.
4. Preserve each graphic's subject-specific concept.
5. Preserve useful content.
6. Do not force unrelated SVGs into identical layouts.

Do not preserve a weak flowchart, poor box grid, repetitive card layout,
unclear arrow system, or broken template merely because it already exists.

Preserve useful information and relationships, not accidental geometry.

---

### Root Causes to Prevent

Treat visual problems as layout-system problems, not isolated pixel
mistakes.

Common failures include:

- Markers, headings, and descriptions being positioned independently.
- Marker positions being estimated instead of calculated from the actual
  path.
- Using CSS transform: scale() or translations on SVG elements driven by
  animateMotion, displacing moving packet dots away from their path line.
- Failing to vertically center callout pills, description badges, or tags
  on the flow lines that pass through them, causing lines to graze or run
  tangentially along the top or bottom edges instead of bisecting the
  middle.
- A fixed number of steps being assumed when fewer or more steps actually
  exist.
- Labels being placed wherever empty space happens to exist.
- Mechanical alternating label placement.
- Text width and line count not being considered before placing a
  container.
- Boxes being sized before their content is measured.
- Text blocks not having defined safe areas.
- Arrow space not being reserved between nodes.
- Arrowheads being hidden behind adjacent cards.
- Connectors being too short to communicate direction.
- Connector strokes being too thin at actual display size.
- Local coordinate nudges being used instead of fixing the underlying
  layout.
- SVGs being considered finished after source inspection without rendering.
- A successful design being reused as a template for unrelated subjects.
- Fixing a defect in one graphic while leaving the same defect in related
  graphics.
- Card borders being painted underneath child header fills or inner
  containers, causing obscured, broken, or clipped outer strokes.
- Connector endpoints estimated or misaligned, terminating into blank space
  instead of meeting target element boundaries.
- Curved connectors, feedback loops, or rollback paths cutting across text
  labels or status badges instead of routing through clear open space.
- Code blocks and monospace strings sized without calculating
  char_count × glyph_width, causing trailing characters, quotes, or closing
  braces (`}`, `]`) to touch or escape the container border.
- Fixed-width eyebrow tags, pills, or badges that fail to account for
  letter-spacing or uppercase font-weight, resulting in final letters
  overflowing the pill border.
- Failing to guarantee at least 12px to 16px of horizontal inner padding on
  both sides of any label, pill, or badge text.
- Header pills, badges, or chips placed flush against the right canvas border
  with 0px margin instead of maintaining symmetrical canvas boundary padding
  matching the left margin (e.g., at least 24px–30px).
- Isolated, floating note squares or acronym pills (e.g., detached "CA" or "WP"
  boxes) placed in whitespace without leader lines or visual hierarchy rails
  connecting them to their target components.
- Leader arrowheads that stop in mid-air short of target cards, or penetrate
  inside card fills instead of touching the exact outer boundary stroke.
- Long explanation or summary banner lines (140–200+ characters) rendered in a
  single SVG <text> tag without explicit dual-line splitting, spilling out of
  the box boundaries.
- Failing to run Sphinx build (`venv/bin/sphinx-build -b html -W source build/html`)
  after modifying SVG source files, leaving `build/html/` stale while the user
  inspects outdated assets in their browser.
- Rounding card header bottom corners with `<rect rx="...">`, creating unsightly
  notches and gaps against the card body instead of using `<path>` with square bottom
  corners (`radius = 0`).
- Allowing vertical sequence spine lines or animated packet tracks to extend,
  overshoot, or retain into whitespace past the final step indicator circle.
- Hardcoding `#FFFFFF` text on bright pastel or luminous fills (`var(--diagram-accent)`,
  `var(--diagram-success)`, `var(--diagram-warning)`), washing out text in dark mode.
- Adding animated packet dots (`<animateMotion>`) across chevrons or tabs without an
  underlying visible connector line.
- Drawing diagonal `<line>` shafts with manually estimated perimeter offsets that
  are not collinear with center-to-center `<animateMotion>` paths, causing moving
  dots to drift off the visible line.
- Omitting `opacity="0"` on `<animateMotion>` circles, leaving static `(0, 0)` stray
  dots at the top-left corner of `<g transform="...">` cards in static renderers or
  initial load frames.
- Placing multi-digit strings (`16-17`, `10-11`) into 9px radius single-character
  circles, causing text to overflow circle rims.
- Squishing database cylinders into 2D flat pancakes with tiny radii, colliding text
  into top rim ellipses.
- Leaving large empty voids in multi-tier container cards instead of using full-width
  header bands and balanced component cards.

Every new SVG and every update to an existing SVG must explicitly avoid
these problems.

---

### Mandatory Render and Validation Workflow

Before considering an SVG complete:

1. Review the source.

2. Identify:
   - visual concept
   - point count
   - text pairings
   - card contents
   - safe zones
   - connector relationships
   - final destination
   - neighboring infographic family members

3. Render every affected SVG.

4. Inspect the rendered output rather than only reading XML.

5. Inspect at full size.

6. Inspect at reduced sizes.

7. For every concept group, verify:
   - marker belongs to the correct point
   - heading belongs to the correct marker
   - description belongs to the correct heading
   - text does not overlap
   - measured text bounds remain inside their padded safe areas
   - no label and description collide across a shared row

8. For every connector, verify:
   - shaft is visible
   - arrowhead is visible
   - arrowhead is joined correctly
   - direction is obvious
   - connector does not pass behind cards
   - connector does not collide with text
   - connector terminates at the intended destination

9. Check:
   - point-to-point spacing
   - card-to-card spacing
   - illustration clearance
   - text padding
   - final-point-to-goal spacing
   - optical balance
   - reading order
   - accidental empty areas
   - clipping

10. If any relationship appears ambiguous or crowded, change the
    composition.

11. Rerender after every meaningful layout adjustment.

12. Continue until no obvious alignment, containment, connector, spacing,
    grouping, clipping, typography, or icon problem remains.

13. Run XML/accessibility checks.

14. Run: git diff --check

15. Run the repository's strict validation command: ./dev.sh validate

    This checks the documentation and SVG structure, but it does not detect
    text that extends beyond a drawn card. The rendered text-fit gate above
    remains mandatory even when validation succeeds.

16. Run Sphinx build and synchronize artifacts:
    Compile the documentation with:
    venv/bin/sphinx-build -b html -W source build/html
    and validate with:
    python3 scripts/validate_docs.py build/html
    Confirm that built assets in `build/html/_images/` have fresh modification timestamps
    matching `source/`. Never report completion without rebuilding `build/html/`.

17. If browser tooling is available, inspect at:
    - 80% zoom
    - 100% zoom
    - 125% zoom
    - 150% zoom
    - high device-pixel-ratio rendering where practical

18. If browser tooling is unavailable, render equivalent SVG scales and
    inspect them manually.

Do not claim browser coverage if browser testing was not performed.

---

### Final Infographic Review

The final infographic review must confirm:

- The composition represents the topic.
- The graphic is not merely decorative.
- The chosen diagram type is justified by the subject.
- The graphic is not an unjustified flowchart.
- The graphic is not an unjustified card grid.
- The graphic is not an unjustified node map.
- Related graphics share technical quality without unnecessarily repeating
  composition.
- Text is fully contained.
- Arrow direction is obvious.
- Arrowheads are clearly visible.
- Connector shafts are not hidden.
- Icons are consistent.
- Cards have sufficient padding.
- Visual hierarchy is clear.
- The title matches the final visual.
- The description matches the final visual.
- Alt text matches the final visual.
- Caption matches the final visual.
- Unnecessary empty canvas space has been removed.
- No content extends beyond the viewBox.
- The documentation build has no warnings caused by the change.

An SVG is not complete merely because its XML is valid.

It must also look correct when rendered.

---

### SVG Infographic Checklist

Before finalizing any SVG change, confirm:

- [ ] Created, updated, or intentionally omitted a graphic based on
      explanatory value
- [ ] Chose a subject-driven composition
- [ ] Defined the visual concept before constructing the layout
- [ ] Confirmed the SVG was not automatically built from generic cards or
      nodes
- [ ] Compared redesigned SVGs with nearby and related graphics
- [ ] Confirmed unrelated graphics do not unnecessarily reuse the same
      composition
- [ ] Preserved information rather than blindly preserving weak geometry
- [ ] Rendered every affected SVG
- [ ] Measured final text bounds against every affected container's padded
      safe area
- [ ] Checked internal padding
- [ ] Checked focal hierarchy
- [ ] Checked contrast
- [ ] Checked alignment
- [ ] Checked icon consistency
- [ ] Reused the established badge treatment for repeated icons
- [ ] Confirmed inverse-contrast badges preserve symbol size and alignment
- [ ] Confirmed paired branch connectors use corresponding geometry
- [ ] Confirmed an explicitly scoped edit did not alter unrelated elements
      or files
- [ ] Checked desktop rendering
- [ ] Checked tablet rendering
- [ ] Checked mobile-equivalent rendering
- [ ] Checked approximately 100%, 75%, and 50% display widths
- [ ] Checked 80%, 100%, 125%, and 150% zoom when browser tooling was
      available
- [ ] Confirmed no text is clipped
- [ ] Confirmed no text leaves its card or label area
- [ ] Confirmed no text touches container borders
- [ ] Confirmed canvas margins are balanced and symmetrical (e.g. top-right badges maintain at least 24px–30px margin from canvas right boundary)
- [ ] Confirmed every note, callout, level badge, and annotation is explicitly connected to its target node with leader lines or hierarchy rails (zero isolated, floating badges)
- [ ] Confirmed all leader arrowheads touch the exact outer boundary of target nodes without stopping short or penetrating into node fills
- [ ] Confirmed zero washed-out white text (#FFFFFF) on solid accent/success/warning fills in dark mode (used theme-aware --badge-*-text tokens or jewel-tone surfaces to ensure >= 4.5:1 WCAG AA and >= 7:1 WCAG AAA contrast)
- [ ] Confirmed explanation banners use dual-line formatting with explicit <tspan x="..."> column alignment rather than multiple whitespace characters, with zero text overflow beyond the box boundary
- [ ] Confirmed card and container borders are kept in front (topmost
      stroke overlay)
- [ ] Confirmed card headers have square bottom corners (radius 0) using `<path>` rather than `<rect rx="...">`
- [ ] Confirmed vertical sequence spine lines and animated packet tracks terminate exactly at the final step indicator center with zero retaining line lingering into bottom whitespace
- [ ] Confirmed no connector is hidden behind a card
- [ ] Confirmed every arrowhead is clearly visible
- [ ] Confirmed arrows communicate direction immediately
- [ ] Confirmed connector shafts and arrowheads remain joined
- [ ] Confirmed secondary connectors remain understandable
- [ ] Confirmed numbered badges are centered when used
- [ ] Confirmed multi-digit numbers and ranges (e.g. `16-17`, `10-11`, `P1`) use dynamic capsules/pills rather than single-digit 9px circles
- [ ] Confirmed database 3D cylinders maintain >= 2.5:1 aspect ratio with >= 12px vertical clearance below the top ellipse rim
- [ ] Confirmed multi-tier containers use full-width architectural header bands with balanced, void-free card layouts
- [ ] Confirmed alt text matches the final visual
- [ ] Confirmed caption matches the final visual
- [ ] Confirmed SVG title and description match the final visual
- [ ] Added purposeful animation where dynamic flow, sequential steps, or
      packet movement improves clarity
- [ ] Confirmed SVG marker arrowheads use standard $+X$ definitions with `orient="auto"` (never pre-flipped paths on reverse lines, which cause double-inversion backward arrows)
- [ ] Confirmed protocol handshakes and multi-step exchange flows sequence packet animations chronologically (never all dots moving simultaneously)
- [ ] Confirmed connector lines, dashed rails, and moving packet dots have $\ge 8\text{px}$ clearance from text labels (never cutting through or crossing behind text)
- [ ] Confirmed container cards with secondary UI badges have $\ge 95\text{px}$ height with badges in a dedicated row below title/description (zero text collision)
- [ ] Confirmed repeated chips/columns wrap both `<rect>` and `<text>` inside their own `<g transform="translate(x, y)">` (zero zero-offset text stacking in first box)
- [ ] Confirmed top title bar subtitles use `text-anchor="end" x="<canvas_width - margin>"` (e.g. `x="960"`) with $\le 65$ characters and $\ge 30\text{px}$ clearance from title (zero canvas right border overflow)
- [ ] Confirmed card/panel header bands budget title length against footprint pills so title text and pills never collide or overlap
- [ ] Confirmed multi-column matrix table rightmost header (e.g. `REPRESENTATIVE EXAMPLES`) and cell contents terminate with $\ge 35\text{px}$ safety margin before the table right border and rounded corner (`rx`)
- [ ] Confirmed timeline/Gantt row state blocks strictly bound label character counts (`char_count * 5px <= block_width - 24px`), preventing text from overflowing block borders
- [ ] Confirmed multi-pillar takeaway rails distribute column start coordinates evenly, with rightmost pillar capped at $\le 38$ characters/line to maintain $\ge 30\text{px}$ clearance from card border
- [ ] Confirmed negative coordinate marker labels (e.g. `y="-10"` inside translated groups) maintain $\ge 10\text{px}$ vertical clearance from adjacent section titles in absolute coordinates
- [ ] Confirmed cards with secondary bottom chips cap body text lines (e.g. max 2 lines) so bottom `<tspan>` maintains $\ge 10\text{px}$ clearance above the chip (zero text-chip collision)
- [ ] Confirmed moving packet dots strictly follow their motion path
      without detachment or scale displacement
- [ ] Confirmed diagonal `<line>` shafts and `<animateMotion>` paths are mathematically
      collinear (never manually nudged perimeter offsets paired with center-to-center motion paths)
- [ ] Confirmed all `<animateMotion>` circles include `opacity="0"` with SMIL opacity reveal
      so zero stray `(0, 0)` dots appear at `<g>` corners on load or in static renders
- [ ] Confirmed animated packet dots follow visible stroke lines only (zero stray dots moving freely over chevrons or tabs)
- [ ] Confirmed flow lines bisect embedded callout pills and badges through
      their exact vertical center
- [ ] Confirmed animation stops cleanly under
      @media (prefers-reduced-motion: reduce)
- [ ] Confirmed animation runs with zero external JS dependencies inside
      .. figure::
- [ ] Removed unnecessary empty canvas space
- [ ] Checked related SVGs for the same defect whenever one regression was
      found
- [ ] Ran git diff --check
- [ ] Ran ./dev.sh validate
- [ ] Compiled with `venv/bin/sphinx-build -b html -W source build/html` and validated with `python3 scripts/validate_docs.py build/html`
- [ ] Confirmed built assets in `build/html/_images/` have fresh timestamps matching `source/`
- [ ] Did not declare success based only on syntactically valid source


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

For the complete infographic readability checklist, see the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above.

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
- SVG rendering regressions (see the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above for the full list)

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
- [ ] Top title bar subtitles use `text-anchor="end" x="<canvas_width - margin>"` (e.g. `x="960"`) with $\le 65$ characters and $\ge 30\text{px}$ clearance from title (zero canvas right border overflow)
- [ ] Card/panel header bands budget title length against footprint pills so title text and pills never collide or overlap
- [ ] Multi-column matrix table rightmost header (e.g. `REPRESENTATIVE EXAMPLES`) and cell contents terminate with $\ge 35\text{px}$ safety margin before table right border and rounded corner (`rx`)
- [ ] Timeline/Gantt row state blocks strictly bound label character counts (`char_count * 5px <= block_width - 24px`), preventing text from overflowing block borders
- [ ] Multi-pillar takeaway rails distribute column start coordinates evenly, with rightmost pillar capped at $\le 38$ characters/line to maintain $\ge 30\text{px}$ clearance from card border
- [ ] Negative coordinate marker labels (e.g. `y="-10"` inside translated groups) maintain $\ge 10\text{px}$ vertical clearance from adjacent section titles in absolute coordinates
- [ ] Cards with secondary bottom chips cap body text lines (e.g. max 2 lines) so bottom `<tspan>` maintains $\ge 10\text{px}$ clearance above the chip (zero text-chip collision)
- [ ] See the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above for the complete SVG infographic checklist.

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
- Violate any SVG or infographic rule defined in the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above.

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

   Create or update one following the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above.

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
6. Any affected SVG has been rendered and visually inspected per the [SVG and Infographic Guidelines](#svg-and-infographic-guidelines) section above.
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
