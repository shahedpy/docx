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

All SVG and infographic creation, editing, and review tasks must follow:

`agent_guidelines/svg.md`

Read the complete guidelines before modifying SVG assets.

These standards cover composition, accessibility, responsive layouts,
connector geometry, typography, animation, theme compatibility, rendering,
and visual validation.

### Modular and Smaller Infographics vs. Large Monolithic Diagrams

When documenting broad, multi-component systems, protocol suites, or complex pipelines:

- **Prefer multiple smaller, focused infographics:** Rather than building a single massive, monolithic diagram that attempts to illustrate the entire system at once, break the subject into smaller, highly focused visuals.
- **Contextual placement:** Place each smaller infographic directly inside the section or subsection explaining that specific concept, phase, or protocol, rather than grouping everything into one giant visual at the top of the page.
- **Maintain a cohesive visual family:** While keeping individual canvases compact and focused, ensure shared typography, color palettes, border radii, and dark/light mode CSS custom properties across the set.
- **Include a high-level overview map when helpful:** Provide a compact boundary or landscape map at the top of the document if necessary, followed by modular deep-dive diagrams for each component.

For narrowly scoped changes, preserve unrelated elements and respect the
user's explicit constraints.

### Arrow and Connector Placement

For every infographic that contains arrows or connectors:

1. Mark the source and destination boundaries before drawing the path. The
   visible arrowhead must meet the intended boundary; it must not stop in a
   gap, point into a node, or disappear beneath a node fill.
2. Check the direction and arrowhead at every end. A bidirectional connector
   must visibly connect both intended elements, with enough shaft between the
   arrowheads to read as a two-way relationship.
3. Place each label in relation to the connector it describes. Center it over
   or beside that connector with clear separation from nodes and arrowheads.
   For labels such as ``read / write``, verify that the text is centered on the
   app-to-store connector rather than appearing attached to either node.
4. Render the complete infographic and inspect every connector and label at
   full and reduced widths, in both themes. Repeat the inspection for each
   responsive or alternate layout; checking only SVG coordinates is not
   sufficient.
5. Exact boundary contact (Zero floating gaps or mid-air terminations):
   The start coordinate and end coordinate of every line or arrow MUST
   mathematically coincide with the outer border of the source and target
   elements. Never estimate endpoints by eye; verify that line start/end
   coordinates match `node_x`, `node_x + width`, `node_y`, or `node_y + height`.

### Mandatory Node Face Midpoint Rule (Zero Corner or Arbitrary Edge Anchoring)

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

### Strict Orthogonal (90° and 180°) Routing and Rounded Fillet Rule (Zero Diagonal Slants or Wavy Splines)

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

### Direct Component-Level vs. Stage-Level Connector Scope (Inner Card vs. Outer Container Anchoring)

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

### Vertical Timeline and Step Sequence Spine Termination (Zero Retaining Lines Below Final Step)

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

### Explicit Connection Guarantee (Zero Disconnected Notes or Floating Badges)

Every note, callout, level badge, bracket, or explanatory pill must be explicitly connected:

1. **No orphaned or floating badges:** Never leave isolated abbreviations (e.g.,
   floating "CA" or "WP" squares), level badges, or annotation pills sitting alone
   in whitespace without a visible connector or hierarchy rail.
2. **Dedicated hierarchy rails:** When annotating architectural tiers, phases, or
   WBS levels, group the badges into a cohesive, connected rail with dashed vertical
   trunk lines and horizontal leader arrows pointing directly into each tier's node.
3. **Exact boundary contact:** The tip of every leader arrow must meet the target
   component's outer border with zero gap and zero penetration into the node fill
   (i.e. arrow tip `x` must match the target node's `x` or `x + width`).
4. **Bracket cusps:** When using grouping brackets (e.g., curly brackets for legs
   or modules), ensure pointer arrows connect seamlessly to the bracket cusp
   without floating gaps or severed lines.

### Canvas Boundary Clearance and Header Badge Margins

All SVG infographics must maintain balanced, symmetrical outer margins:

1. **Symmetrical canvas padding:** If the left content margin is 30px (e.g.,
   `translate(30, ...)` on a 960px canvas), the right content boundary must terminate
   at canvas `X=930` (local `X=900`), maintaining a matching 30px right margin.
2. **No canvas-edge collisions:** Top-right header badges, pills, or status chips
   must never extend to canvas `X=960` with 0px margin. When placed inside a
   `translate(30, ...)` header group, ensure `x + width <= 900` so the badge
   maintains at least 30px of breathing room from the outer canvas stroke.

### Card Header Borders and Layering (Borders in Front)

In all cards, mini-cards, and containers featuring colored header bands or title strips:

1. **Outer border rendered on top:** The outer border rectangle
   (`<rect width="..." height="..." rx="..." fill="none" stroke="..." stroke-width="..." />`)
   must be declared as the **last child element** inside the card's `<g>` group in
   the SVG DOM.
2. **Never hide card borders under header fills:** Header background paths
   (`<path ... fill="header-bg" />`) and divider lines paint before the outer
   border. This guarantees that the top edge and rounded top corners of the card
   have clean, crisp, visible borders that are not clipped, dimmed, or buried
   behind header fills.
3. **Card header bottom corners must have radius 0 (Square bottom corners):**
   A card header band or title strip must NEVER round its bottom-left and bottom-right corners.
   An SVG `<rect rx="r">` rounds all four corners, which leaves awkward gaps and notches
   between the header and the card side borders.
   Always use a `<path>` with top corner radius matching the parent card (`r`) and square bottom corners (`radius = 0`):
   `<path d="M 0 r Q 0 0 r 0 L (w-r) 0 Q w 0 w r L w h L 0 h Z" fill="var(--diagram-*-surface)" />`
   Pair it with a crisp horizontal divider line `<line x1="0" y1="h" x2="w" y2="h" stroke="var(--diagram-*-border)" stroke-width="1" />`.

### Layer Stacking Order and Packet Routing (DOM Z-Index)

SVG renders elements strictly in document order (DOM order):

1. **Packet streams must travel behind nodes and cards:** Flow paths, connectors,
   and moving packet dots (`<circle ...><animateMotion .../></circle>`) that
   travel between, through, or underneath nodes, servers, databases, or key
   markers must be declared in the SVG DOM **before** the node shapes,
   container fills, and text labels.
2. **Nodes and cards must paint on top:** Node backgrounds (using solid theme
   fills like `var(--diagram-surface)`) and labels must paint on top of flow
   streams so that moving packet dots glide seamlessly underneath or behind node
   shapes without crossing over node text, icons, or badges.
3. **Bring outer borders and callout badges to the front:** Callout pills, badges,
   and top-most card borders should be declared after paths and background fills
   so borders remain 100% crisp and unbroken.

### Preventing Initial Packet Dot Flash (The (0, 0) Corner Artifact)

When using delayed `<animateMotion>` animations in SVG:

1. **The pre-start delay trap:** In SVG SMIL, when `<animateMotion>` has a
   positive start delay (`begin="0.3s"`, `begin="1.2s"`, etc.), browsers render
   the target `<circle>` at its default un-animated base coordinates
   `(cx=0, cy=0)` (the top-left corner of the parent coordinate space or SVG
   canvas) during the delay window before `begin` fires. Users see stray dots
   sitting in the top-left corner on page load for a few seconds before they
   jump onto their paths.
2. **Mandatory opacity hiding:** Every animated packet dot with a start delay
   (`begin > 0s`) must include `opacity="0"` as its base attribute on the
   `<circle>`, paired with a synchronized SMIL opacity trigger
   (`<set attributeName="opacity" to="1" begin="X.Xs"/>` or
   `<animate attributeName="opacity" from="1" to="1" dur="..." begin="X.Xs" repeatCount="indefinite" fill="freeze"/>`
   matching the exact `begin` time of the `<animateMotion>`).
3. **Zero opacity at load:** This guarantees that before the animation timer
   starts, the packet circle is 100% invisible, completely eliminating the
   stray top-left corner dot bug.
4. **Reduced motion fallback:** Under `@media (prefers-reduced-motion: reduce)`,
   include `.flow-packet { display: none; }` so that static motionless dots do
   not linger on the canvas.

### Guided Animation Guarantee (Zero Stray or Unbound Packet Dots)

Every animated packet dot MUST track an existing, visible connector path:

1. **Explicit visual path required:**
   Every `<animateMotion>` element must correspond to a visible stroke line (`<line>` or `<path>`) with
   matching start and end coordinates.
2. **Zero unguided or floating dots:**
   Never add moving packet dots across chevrons, tabs, header bars, or decorative containers where no visible
   flow connector exists. Users must never see dots moving without following a visible guide line.
3. **Verified start and end boundaries:**
   Verify that the packet starts at the edge of the source node and terminates at the outer boundary or center of the destination node.

### Component Proportions and Visual Balance (Storage & Database Shapes)

1. **Avoid flat, squished entity icons:** Storage icons, database cylinders, and
   composite component shapes must maintain balanced, user-friendly
   proportions. A database cylinder should have an aspect ratio around ~2:1 to
   2.5:1 (e.g. width 170px by height 70px–85px, never a flat ~4:1 ratio like
   170px by 44px).
2. **Adequate internal vertical clearance:** When a database cylinder contains
   both an entity title (e.g., `User Database`) and an engine subtitle (e.g.,
   `PostgreSQL (Relational)`), the cylinder body must have a minimum height of
   65px–85px to provide at least 10px to 14px of breathing room from top and
   bottom rims and 10px–12px between text lines.
3. **Mathematically matched elliptical curves:** For 3D cylinder icons, use an
   exact SVG elliptical arc (`A rx ry 0 0 0 width y`) for the bottom rim that
   matches the `rx` and `ry` of the top cap ellipse (`<ellipse cx="..." cy="..." rx="rx" ry="ry"/>`),
   ensuring visual consistency and perspective fidelity.
4. **Card vertical equilibrium:** Center database icons and child components
   inside parent cards with balanced top and bottom margins (e.g., 18px–24px
   above and below) to avoid large empty voids.

### Text Containment and Safe Horizontal Padding (Zero "Content Goes Out of the Box")

1. **Calculate string length vs container width before coding**:
   Never size flow pills, step capsules, badges, or card boxes using an arbitrary
   fixed width (e.g. standardizing on 280px) without calculating the actual text length:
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

4. **Never allow text to overflow or touch borders in cards**:
   If a bullet description exceeds container width, either widen the container symmetrically
   across related columns, break the text into two lines, or tighten the wording.

5. **Dual-line explanation banner standard**:
   In SVG, text does NOT auto-wrap. Bottom takeaway, principle, or summary banners
   (e.g., 900px wide boxes) must never contain a single long paragraph (140–200+ characters).
   Instead, split the text into two balanced lines using separate `<text>` blocks or
   `<tspan>` tags with explicit `y` baselines (e.g., `y="22"` and `y="40"` in a 52px–56px
   tall box), keeping each line under ~115–125 characters so text never spills out of the
   bounding box.

6. **Multi-Digit and Range Badges (Capsules vs. Single-Digit Circles)**:
   - Standard circles ($r=9\text{px}-10\text{px}$) are reserved strictly for single characters or single digits (`0`–`9`, `1`, `2`, `P`).
   - Any multi-digit string, milestone range, or multi-character token (e.g., `4-5`, `10-11`, `16-17`, `P1`, `DLQ`)
     MUST use a dynamic rounded capsule/pill (`<rect rx="9">` with width $\ge 26\text{px}-34\text{px}$, height $18\text{px}$) with at least
     $6\text{px}-8\text{px}$ of horizontal inner clearance beyond the text length.
   - Multi-digit text must never touch or overflow circle boundaries.

7. **Mandatory Multi-Line `<tspan>` Wrapping for Card Descriptions**:
   - In SVG, text does NOT auto-wrap. In multi-column grids or process cards (typically 280px–320px wide), never place a descriptive sentence on a single `<text>` line.
   - Always break body descriptions into structured `<tspan x="..." dy="...">` lines (e.g., `dy="0"`, `dy="11"`, `dy="11"` for 8px–9px text).
   - Enforce a strict line budget of **34 to 42 characters per line** for 8px–9.5px font inside 280px–310px containers.
   - Never let any tspan line approach closer than 14px to the right card border.

8. **Metric Range and Formula Pill Sizing**:
   - Status pills containing mathematical intervals, metrics, or formulas (e.g., `Range: [-1.0, +1.0]`, `Range: [0, +∞)`, `d(u, v) <= τ`) must calculate container width: `pill_width >= (character_count × glyph_width) + 24px`.
   - Never squeeze long descriptive parentheticals (such as `(Lower = Closer)`) into a fixed 100px pill. Either allocate a wider container ($\ge 140\text{px}$) or shorten the pill label to the mathematical range and move the explanation to the subtitle.

9. **Symmetrical Horizontal Rail Distribution**:
   - When placing 5 or 6 capability pillars across a bottom summary rail (e.g., 980px wide on a 1040px canvas), space items evenly: `spacing = (available_width - 2 × padding) / count`.
   - Ensure the rightmost item (e.g., Pillar 5 or 6) maintains at least **20px to 30px of clearance from the right container border** (`x + width <= container_width - padding`), preventing text from colliding with the container stroke.

### Multi-Tier Cloud and Subnet Container Architecture (Zero Voids)

When organizing multi-tier cloud architectures, VPC subnets, or stacked system tiers:

1. **Full-width architectural header bands:**
   Each tier container must feature a full-width header band (`width=parent_width`, `height=24px`) with top corner radii
   and square bottom corners, displaying the tier title on the left and metadata/specifications right-aligned.
2. **Symmetrical component distribution:**
   Evenly space component cards (ALBs, worker pools, cache clusters, databases) across the tier's width to eliminate
   unbalanced whitespace or large empty voids on the left or right sides.

### Badge, Pill, and Step Indicator Text Contrast (Zero Washed-Out White Text in Dark Mode)

1. **The Dark Mode Low-Contrast Trap (MANDATORY PREVENTION)**:
   In dark mode, brand and status variables switch to bright, luminous pastel tones
   (e.g., `--diagram-accent: #60A5FA` sky blue, `--diagram-success: #34D399` mint green,
   `--diagram-warning: #FBBF24` amber).
   Never hardcode `fill="#FFFFFF"` on shapes, pills, or circular step indicators filled
   with `fill="var(--diagram-accent)"`, `fill="var(--diagram-success)"`, or
   `fill="var(--diagram-warning)"`.
   - White (`#FFFFFF`) on `#60A5FA` has a contrast ratio of only **2.54:1** (fails WCAG AA 4.5:1).
   - White (`#FFFFFF`) on `#34D399` has a contrast ratio of only **1.92:1** (fails WCAG AA 4.5:1).
   - White (`#FFFFFF`) on `#FBBF24` has a contrast ratio of only **1.42:1** (fails WCAG AA 4.5:1).
   This creates washed-out, blurry, unreadable text on dark screens and is a repeated defect.

2. **Approved Solution 1: Theme-Aware Badge Text Tokens (Recommended for standard solid pills)**:
   Declare dedicated contrast tokens in all four theme blocks (`:root`,
   `@media (prefers-color-scheme: dark)`, `[data-theme="dark"]`, `[data-theme="light"]`):
   - In light mode (`:root`, `[data-theme="light"]`):
     `--badge-accent-text: #FFFFFF;`
     `--badge-success-text: #FFFFFF;`
     `--badge-warning-text: #FFFFFF;`
   - In dark mode (`@media (prefers-color-scheme: dark)`, `[data-theme="dark"]`):
     `--badge-accent-text: #0F172A;` (achieves **7.24:1** contrast — WCAG AAA)
     `--badge-success-text: #022C22;` (achieves **7.88:1** contrast — WCAG AAA)
     `--badge-warning-text: #451A03;` (achieves **8.50:1** contrast — WCAG AAA)
   Bind all badge text and step indicator numbers to these tokens:
   `<text ... fill="var(--badge-accent-text, #FFFFFF)" font-weight="750">...</text>`

3. **Approved Solution 2: Jewel-Tone Dark Fill with Luminous Border (When white text must be preserved)**:
   If white text (`#FFFFFF`) is required, the badge surface must NEVER be a bright
   pastel fill in dark mode. Instead, use a deep jewel-tone solid surface with a
   luminous 1px stroke:
   - Accent/Blue: `fill="var(--diagram-accent-solid, #1E40AF)" stroke="var(--diagram-accent, #60A5FA)" stroke-width="1"`
   - Success/Green: `fill="var(--diagram-success-solid, #065F46)" stroke="var(--diagram-success, #34D399)" stroke-width="1"`
   - Warning/Amber: `fill="var(--diagram-warning-solid, #78350F)" stroke="var(--diagram-warning, #FBBF24)" stroke-width="1"`
   With `fill="#FFFFFF"`, this achieves $\ge 5:1$ contrast against the deep jewel surface.

4. **Approved Solution 3: Soft Surface + Border + Accent Text (For secondary chips & tags)**:
   For secondary labels, method badges, or status chips:
   `<rect ... fill="var(--diagram-accent-surface, #EFF6FF)" stroke="var(--diagram-accent-border, #BFDBFE)" stroke-width="1" />`
   `<text ... fill="var(--diagram-accent, #2563EB)">...</text>`

5. **Modern Typography for Badges vs Monospace for Code (Zero Slab Courier Badges)**:
   - **UI Action Badges, Status Codes, and Step Pills** (e.g. `GET`, `POST`, `PUT`, `DELETE`, `200`, `404`, `500`):
     Use modern sans-serif `font-family="Inter,system-ui,-apple-system,sans-serif"` with `font-weight="700"` or `800`
     and `letter-spacing="0.04em"`. NEVER use typewriter slab-serif `Courier,monospace,sans-serif` on action badges
     or status indicators.
   - **Endpoint Paths, Tokens, and Code Payloads** (e.g. `/listings`, `Bearer <token>`):
     Use modern clean monospace `font-family="ui-monospace,SFMono-Regular,Consolas,monospace"` with `font-size="11.5"`
     or `12` and `font-weight="600"` or `700`.

### Takeaway and Principle Banner Column Alignment Standards

1. **Explicit Column Alignment (Zero Ragged Whitespace Spacers)**:
   In bottom takeaway, principle, or diagnostic summary banners:
   Never use multiple consecutive space characters (e.g. `xml:space="preserve"` with
   `"IP Addressing:   "`) to push descriptions across.
   Instead, use explicit column offsets on `<tspan x="...">` (e.g. bold label at
   `x="62"` or `x="70"`, and description at `x="175"` or `x="215"`):
   ```xml
   <text x="70" y="691" font-size="12">
     <tspan font-weight="700" fill="var(--diagram-title, #0F172A)">IP Addressing:</tspan>
     <tspan x="215" fill="var(--diagram-text, #1E293B)">Uniquely identifies interfaces; private blocks (RFC 1918) cannot traverse backbones without NAT.</tspan>
   </text>
   ```
   This guarantees that both rows align into a razor-sharp vertical reading rail
   across all operating systems and browsers.

2. **Safe Right Boundary Clearance**:
   Always verify `char_count × glyph_width + column_offset <= container_width - 24px`.
   Ensure descriptions maintain at least 24px of breathing room from the banner right border.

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
- Each infographic has accurate alt text.
- Each infographic has a useful caption.
- Infographic text is readable.
- Infographic compositions are subject-driven.
- Unrelated SVGs do not unnecessarily repeat the same composition.
- Arrows and connectors are clearly visible.
- Every arrowhead meets the intended source or target boundary, points in the
  correct direction, and remains visible after rendering.
- Connector labels are visually attached to the connector they describe and
  do not collide with nodes, arrowheads, or other labels.
- No infographic text escapes its intended container.
- No delayed packet dots appear at `(0, 0)` in the top-left corner on page load (always use `opacity="0"` with `<set attributeName="opacity" to="1" begin="..."/>`).
- Database cylinders and storage icons maintain balanced aspect ratios (minimum 65px–85px height when holding two text lines) with matched elliptical curves.
- Minimum 16px to 24px of horizontal inner padding between text lines and container boundaries on all cards.
- Point numbers, step badges, and icon circles maintain adequate vertical breathing room (at least 12px to 16px) from card headers.
- Card header banners at the top of cards have square bottom corners (0 border radius on bottom-left and bottom-right) so they cleanly meet the card body without corner gaps or notches.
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
- SVG connector regressions
- Marker regressions
- Missing numbered badges
- Duplicated numbered badges
- Off-center numbered badges
- Insufficient vertical clearance between point number badges and card headers or titles (badges touching or cramped against headings)
- Card header banners with rounded bottom corners (bottom-left and bottom-right must have 0 border radius, matching card curvature only at top-left and top-right)
- Text touching diagram boundaries
- Text crossing illustration boundaries
- Text crossing connectors
- Text outside cards
- Disconnected or floating connectors pointing into blank space instead of terminating at target boundaries
- Monospace tokens, code strings, or closing braces/punctuation touching or overflowing container boundaries
- Badges, pills, or category eyebrow tags where letter-spacing or text length causes characters to poke outside
- Connector paths, feedback loops, or rollback curves crossing over text badges or labels
- Insufficient horizontal padding (less than 16px) between text and enclosing shapes
- Packet dots passing in front of or obscuring node text
- Delayed `<animateMotion>` packet dots rendering at `(0, 0)` in the top-left corner on page load
- Flat, squished database cylinders (under 60px height) with cramped internal text
- Text lines or bullet points overflowing container borders or touching right edges
- SVG content outside the `viewBox`
- Unreadable text at smaller viewport sizes
- Hidden arrowheads
- Tiny or ambiguous arrows
- Connectors passing underneath nodes
- Unintentionally repeated infographic compositions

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
- [ ] Added or updated the correct `toctree`
- [ ] Used cross-references where appropriate
- [ ] Verified commands and code examples
- [ ] Removed secrets and private information

## Infographics

See `agent_guidelines/svg.md` for the complete SVG infographic checklist.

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
- Generate an infographic solely because content changed.
- Default to a flowchart for every topic.
- Default to card grids.
- Default to node maps.
- Create one text box for every bullet.
- Reuse one SVG composition as a template for unrelated topics.
- Treat changing colors, labels, or icons as sufficient visual differentiation.
- Preserve a poor SVG layout merely because it exists.
- Interpret consistency as identical layouts.
- Allow text to overflow its box.
- Allow text to touch a card border.
- Position point number badges, step indicators, or icon circles too close to card headers or titles (always maintain at least 12px to 16px of vertical breathing room).
- Use `<rect rx="...">` or round the bottom-left and bottom-right corners of card headers (always use a `<path>` with square bottom corners so the header cleanly joins the card body).
- Paint borders behind headers, inner fills, or content, leaving strokes covered or uneven.
- Hide arrows behind cards.
- Use tiny arrows that are difficult to recognize.
- Use arrowheads without enough visible shaft.
- Replace a repeated icon with a different badge treatment without checking the
  neighboring icons first.
- Expand a surgical icon, label, connector, or badge request into an unrelated
  layout or family-wide redesign.
- Place connectors through text.
- Place connectors through icons.
- Leave connectors floating, misaligned, or terminating into blank space instead of cleanly meeting their target element boundary.
- Draw connector lines, feedback paths, or rollback curves across or through text, badges, or labels.
- Size code containers, document boxes, or monospace blocks too tightly, allowing closing brackets (`}`, `]`), quotes, or characters to touch or overflow borders.
- Size category eyebrow tags, pills, or status badges with fixed widths that ignore `letter-spacing`, uppercase weights, or label lengths, causing trailing letters to poke outside.
- Size badges or summary tags without maintaining at least 12px to 16px of horizontal inner padding between text and borders on both sides.
- Apply CSS `transform: scale()` or translations to elements animated with `<animateMotion>`, which displaces markers from their flow lines.
- Declare moving packet dots after node shapes in the DOM, allowing packets to cross over or obscure node text or labels.
- Use delayed `<animateMotion>` (`begin > 0s`) without `opacity="0"` and a matching opacity trigger, causing dots to sit at `(0, 0)` on page load.
- Draw flat, squished database cylinders (under 60px height) that cram internal text against rims while leaving large empty voids in parent cards.
- Size service or process cards without calculating text width, allowing bullet lines to bleed through or touch card borders.
- Place flow callout pills or description boxes tangentially along flow lines instead of vertically centering them on the line.
- Create oversized or duplicate moving dots along flow paths that visually detach or distract from uniform packet flow.
- Consider an SVG finished without rendering it.
- Fix only one SVG when the same defect clearly exists across a shared SVG family.
- Claim responsive or browser verification that was not actually performed.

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

## Git Commit Guidelines

When creating Git commits, follow the atomic commit guidelines defined in:

[Atomic Commit Guidelines](agent_guidelines/atomic_commit.md)

### Requirements

- Read `agent_guidelines/atomic_commit.md` before staging or committing changes.
- Treat the guidelines as mandatory for all AI-generated commits.
- Keep commits atomic, logically grouped, and independently reviewable.
- Follow the commit message conventions defined in the referenced file.
- Preserve all existing Git workflow instructions in this `AGENTS.md`.
- If instructions conflict, follow the more specific rule unless it contradicts a higher-priority instruction.

### Branch and Pull Request Workflow

Never commit directly to `main`. Follow the branch and PR workflow defined in:

[Branch and PR Workflow](agent_guidelines/git_branch_workflow.md)

- Read `agent_guidelines/git_branch_workflow.md` before pushing any changes.
- Always create a new branch from `main`, push it, and open a pull request.
- Do not merge the pull request unless the user explicitly instructs you to.
