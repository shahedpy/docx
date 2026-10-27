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

# Infographic and SVG Standards

## Purpose

Create or update an infographic only when it explains a topic better than structured text, code, or a simple table.

Preserve the information and purpose of an existing graphic, but redesign its composition when the current layout is:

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

A process diagram is appropriate only when sequence, routing, branching, dependency, lifecycle behavior, hierarchy, or another structural relationship is genuinely part of the subject.

---

## Concept and Composition Review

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

Do not start from a fixed collection of cards, columns, nodes, numbered points, or connectors and then decorate it.

Build the layout around the subject.

Do not create one text card for every bullet in the documentation.

---

## Infographic Family Review

When several SVGs are created or updated together, inspect them as a collection.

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

Changing only colors, labels, or icons does not make a repeated template specific to a new topic.

Visual consistency does not mean identical layouts.

---

## Purposeful Animation Standards

Add animation to infographics wherever dynamic motion materially clarifies the topic.

### When to Animate

Include animation when the graphic represents:

- **Packet and data flow**: Client-to-server requests, reverse proxy routing, CDN cache bypasses, API handshakes, and database query loops.
- **Sequential or multi-step execution**: Numbered steps (e.g., 1 → 2 → 3) where observing the order of operations prevents confusion.
- **Hierarchical referrals and branching**: Resolvers querying Root, TLD, and Authoritative servers, or decision trees evaluating branch conditions.
- **State transitions and caching**: Cache hits vs. cache misses, TTL expirations, buffer flushes, and background synchronization pulses.
- **Live signals and status**: Heartbeats, health checks, active polling, and worker queue processing.

### When NOT to Animate

Avoid animation when:

- The graphic is a static classification, cheat sheet table, syntax map, or static architecture inventory without directional flow.
- The motion is merely decorative, continuous spinning, flashing, or distracting from text readability.

### Animation Implementation Rules

Every animated SVG must follow these technical requirements:

1. **Self-contained CSS and SVG primitives**: Use embedded CSS `@keyframes` (such as `stroke-dashoffset`, `opacity`, and subtle `transform`), and standard `<animate>` / `<animateMotion>`. Never rely on external JavaScript so that graphics render smoothly inside Sphinx `.. figure::` and `<img>` tags.
2. **Loop duration and rhythm**: Keep flow animations smooth and measured (typically 1.5s to 3s per cycle). Do not use jarringly fast movements.
3. **Accessibility (Mandatory)**: Always include a reduced-motion media query to completely disable animations for users with motion sensitivity:
   ```css
   @media (prefers-reduced-motion: reduce) {
     .flow-stream, .pulse-beacon, .animated-element {
       animation: none !important;
     }
     animate, animateMotion {
       dur: 0s !important;
       repeatCount: 0 !important;
     }
   }
   ```
4. **Theme compatibility**: Animated strokes, packet dots, and glows must use the diagram's CSS custom properties (`--diagram-accent`, `--diagram-success`, etc.) so that they look crisp in both light and dark themes.
5. **No CSS transforms on `<animateMotion>` targets**: Never apply CSS `transform: scale()` or translations to elements animated via `<animateMotion>`. In SVG, CSS transforms compute relative to the canvas origin or center, not the moving element's path-interpolated position. Doing so causes moving dots to drift vertically or horizontally away from their path line. If a pulsing effect is desired, animate CSS `opacity` only (or animate the SVG `r` attribute via `<animate attributeName="r">`).
6. **Standardized and path-anchored packet dots**: Use a single, clean packet marker (`<circle>` typically `r="4"` or `r="5"`) whose coordinates are strictly bound to the motion path. Do not overlay secondary oversized beacon circles that can visually detach or create confusing, multi-sized moving dots. Keep packet dot sizes consistent across parallel or related flow tracks.

---

## Root Causes to Prevent

Treat visual problems as layout-system problems, not isolated pixel mistakes.

Common failures include:

- Markers, headings, and descriptions being positioned independently.
- Marker positions being estimated instead of calculated from the actual path.
- Using CSS `transform: scale()` or translations on SVG elements driven by `<animateMotion>`, displacing moving packet dots away from their path line.
- Failing to vertically center callout pills, description badges, or tags on the flow lines that pass through them, causing lines to graze or run tangentially along the top or bottom edges instead of bisecting the middle.
- A fixed number of steps being assumed when fewer or more steps actually exist.
- Labels being placed wherever empty space happens to exist.
- Mechanical alternating label placement.
- Text width and line count not being considered before placing a container.
- Boxes being sized before their content is measured.
- Text blocks not having defined safe areas.
- Arrow space not being reserved between nodes.
- Arrowheads being hidden behind adjacent cards.
- Connectors being too short to communicate direction.
- Connector strokes being too thin at actual display size.
- Local coordinate nudges being used instead of fixing the underlying layout.
- SVGs being considered finished after source inspection without rendering.
- A successful design being reused as a template for unrelated subjects.
- Fixing a defect in one graphic while leaving the same defect in related graphics.
- Card borders being painted underneath child header fills or inner containers, causing obscured, broken, or clipped outer strokes.

Every new SVG and every update to an existing SVG must explicitly avoid these problems.

## Surgical SVG Edit Scope

Treat explicit constraints such as "only", "inside", "preserve", and "do not
change" as hard scope boundaries.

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
- Inspect related SVGs when useful, but do not edit other files unless the user
  requests family-wide changes or the reported defect clearly blocks the
  requested result.
- Review the diff after editing and confirm that it contains only the intended
  file and element-level changes.

When a request says that an icon, connector, label, or badge is the only target,
the final visual review must verify that every other named element remains in
its original position and treatment.

---

# Pre-Layout Inventory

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

Do not begin final coordinate placement until these requirements are understood.

---

# Point, Path, and Text Grouping

For every numbered step or concept anchor:

1. Treat the point, heading, and description as one coordinated visual group.

2. Keep the heading and description together.

3. Do not let a heading appear associated with one point while its description visually belongs to another.

4. Position markers on their actual intended path or visual anchor.

5. For curved paths, calculate or deliberately place the marker relative to the curve rather than using unrelated fixed coordinates.

6. Keep markers, labels, leaders, and connectors in compatible coordinate systems.

7. Use a leader line when the label cannot sit near the point without creating crowding.

8. Maintain intentional clearance between:

   - marker
   - path
   - heading
   - description
   - icon
   - neighboring groups

9. Preserve a readable sequence.

The reader must be able to identify the next point without tracing ambiguous relationships.

A marker that is mathematically near a path but visually detached fails this rule.

A label that is technically close but appears associated with another element also fails.

---

# Dynamic Spacing

Spacing must respond to the content that actually exists.

- Distribute points based on the real number of points.
- Do not reserve space for nonexistent steps.
- Recalculate positions when steps are added or removed.
- Equal spacing is not mandatory when content lengths differ.
- Longer labels may require larger intervals.
- Large illustrations may require asymmetric spacing.
- The final step and destination must form an intentional visual relationship.
- Avoid excessively long empty connector segments.
- Avoid compressed final segments.
- Adjust the path, target, markers, illustration, or viewBox when necessary.

Check both:

- Point-to-point spacing
- Final-point-to-goal spacing

after every structural change.

---

# Text Containment Rules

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

## Required behavior

- Estimate text width while drafting; measure the rendered text before finalizing.
- Estimate expected line count.
- Reserve visible inner padding.
- Wrap text intentionally.
- Rewrap long text before reducing font size.
- Increase or rebalance the container before making text excessively small.
- Keep headings and descriptions visually grouped.
- Use consistent line-height.
- Keep centered multiline `tspan` elements aligned to the same intended center.
- Keep text fully inside cards, illustration regions, or label zones.

## Final text-fit gate

SVG `<text>` does not wrap automatically. Before accepting a new or edited SVG:

1. Identify the actual container and safe area for every title, description,
   table cell, badge, code sample, and long token. Include the intended inner
   padding on all sides.
2. Measure each rendered text line, including its `<tspan>` children, in the
   same coordinate space as its container. In a browser, use `getBBox()` and
   account for parent transforms; when browser measurement is unavailable,
   inspect a rendered image at full size and at reduced display widths.
3. Confirm the complete text bounds fit inside that safe area. Check the right
   edge and the bottom edge explicitly; a valid XML file or successful Sphinx
   build does not prove that text fits.
4. For side-by-side labels and descriptions, reserve enough width for the
   longest label **and** its description. If either crosses the other or the
   card edge, stack each label above its description and increase row spacing
   or card height. Do not keep fixed column positions that only fit short rows.
5. Reflow long prose. For token strings, URLs, or commands that cannot wrap
   naturally, split them into meaningful parts or show an explicitly shortened
   example with an ellipsis. Never hide overflow with clipping or shrink text
   until it becomes difficult to read.

Repeat the measurement after changing copy, font, font size, padding, card
geometry, or transforms. Inspect both light and dark renders because theme
styles can change the visible result.

For repeated process cards:

- Headings should normally remain around one or two lines.
- Descriptions should normally remain around two or three concise lines.
- If content requires more room, adjust the card instead of allowing overflow.

Never solve a structural text problem by repeatedly moving individual text elements by a few pixels.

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

---

# Card and Node Rules

When a diagram uses repeated cards or nodes, related cards should be intentionally consistent.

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

Small content-aware differences are acceptable when they improve readability.

Do not force every card to identical dimensions if doing so causes overflow or excessive empty space.

Keep repeated-card gaps visually consistent.

Most importantly, reserve enough horizontal or vertical space for connectors.

Do not make cards so wide that the arrows between them become tiny fragments.

### Keep Borders in Front
Always keep container and card borders in front. In SVG, painting order follows document order. If an outer border is drawn on the background `<rect>`, any subsequent child elements (such as headers, nested containers, colored fills, and badges) will paint over it, cutting off or obscuring the border stroke. Always render the border as an un-filled stroke overlay (`fill="none"`) at the top of the card's DOM group.

## Keep Borders in Front and Card Header Corners

When a colored header sits directly above a card body:

- Preserve the existing top-left and top-right corner radii.
- Make the header's bottom-left and bottom-right corners square (border-radius 0).
- Keep the overall card's rounded bottom corners unchanged.
- Align the header with the card's inner edges so it meets the body without a gap, overlap, or doubled border.

An SVG `<rect rx>` rounds all four corners. Never use `<rect rx>` for a card header that needs square bottom corners. Instead, always use a `<path>` with top arcs and square bottom corners:

```xml
<!-- Example: Card at (X, Y) with width W, header height H, and radius R -->
<path d="M X Y+R A R R 0 0 1 X+R Y H X+W-R A R R 0 0 1 X+W Y+R V Y+H H X Z" fill="var(--header-bg)" />
```

### Keep Borders in Front (Mandatory)

**MANDATORY: Always keep card borders in front.**
Because SVG renders strictly according to painter's order (subsequent elements paint over earlier ones), a `<path>` header or inner fill drawn after a bordered `<rect>` will paint over the card's outer border stroke, causing clipped, dimmed, or missing top borders.

Never draw a card's border on the underlying background shape when child fills exist. Instead, every card with a colored header or inner fill must be constructed using this exact layering order:

```xml
<!-- 1. Card background fill (with drop shadow) -->
<rect x="X" y="Y" width="W" height="H" rx="R" fill="var(--diagram-surface)" filter="url(#shadow)"/>

<!-- 2. Header background fill (rounded top corners, square bottom corners) -->
<path d="M X Y+R A R R 0 0 1 X+R Y H X+W-R A R R 0 0 1 X+W Y+R V Y+H H X Z" fill="var(--header-bg)"/>

<!-- 3. Optional header separator line -->
<line x1="X" y1="Y+H" x2="X+W" y2="Y+H" stroke="var(--diagram-border)" stroke-width="1"/>

<!-- 4. Inner content: text, badges, icons, pills -->
...

<!-- 5. CRITICAL: Outer card border brought to the front as the top-most layer -->
<rect x="X" y="Y" width="W" height="H" rx="R" fill="none" stroke="var(--diagram-border)" stroke-width="1.5"/>
```

This guarantees that the outer border is 100% visible, crisp, unbroken, and never obscured by child elements or header fills.



## Color Contrast and Dark Mode Legibility

Never hardcode dark text colors (such as `#047857`, `#1D4ED8`, `#92400E`, `#1E293B`) on surfaces that become dark in dark mode:

- Always bind text colors, borders, and fills to CSS variables (`var(--diagram-...)`).
- Provide distinct values in `:root` (light mode) and `@media (prefers-color-scheme: dark)` / `[data-theme="dark"]` (dark mode).
- Ensure all text passes minimum WCAG AA contrast (at least 4.5:1 against its immediate background) in BOTH light and dark modes.
- Header texts on colored banner surfaces must switch to luminous, high-contrast tints in dark mode (e.g., `#A7F3D0` on dark green, `#BFDBFE` on dark blue, `#FDE68A` on dark amber).
- Never allow dark text on a dark surface or light text on a light surface in either mode.

## Text Overflow and Containment Prevention

Every label, pill, badge, and description must fit entirely within its bounding shape:

- Use character counts only for rough drafting; proportional fonts, bold text,
  monospace text, emoji, and mixed `<tspan>` styles need rendered measurement.
- If text exceeds container width, wrap it into multiple `<tspan>` elements with appropriate `dy` spacing, or widen the container.
- Never let text touch or overflow the right or bottom border of its enclosing box.
- Maintain at least 12px to 16px of horizontal inner padding between text and container boundaries.


---

# Arrow and Connector Rules

Connectors are functional visual elements.

They must clearly communicate relationships and direction.

## General connector requirements

- Use connectors only when they communicate a real relationship.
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
- Do not let arrowheads become tiny purple or colored fragments between cards.
- Do not use weak or ambiguous connector geometry.

If cards are too close together for a clear arrow, move or resize the cards.

Do not squeeze the arrow into the remaining gap.

## Flow Lines and Embedded Callout / Description Pills

When a flow line, connector, or data stream passes through or carries an embedded callout pill, badge, or description box:

1. **Exact vertical centering**: The vertical center of the description box (`box_y + box_height / 2`) must exactly equal the line's `y` coordinate:
   `box_y = line_y - (box_height / 2)`
   For example, for a line at `y = 212` and a box of height `30`, place the box at `y = 212 - 15 = 197`.
2. **Never place boxes tangentially to the line**: Do not position the box so that the line grazes its top or bottom stroke (e.g., line at `y = 212` with box top at `y = 184` and bottom at `y = 214`, which awkwardly runs the line through the bottom 2px of the container).
3. **Consistent alignment across paired tracks**: In request/response or bidirectional flows, ensure that both outbound and inbound callout boxes follow the identical vertical center calculation on their respective lines.
4. **Clean layering**: Ensure the callout box has a solid or surface fill (`fill="var(--diagram-surface)"` or accent surface) and is ordered after the path in the SVG DOM so the line neatly enters the box's left side and exits its right side.

## Directed SVG connectors

Prefer one SVG `line` or `path` with `marker-end` for each directed connection.

Do not construct a connector using:

- one independently positioned line for the shaft
- plus a separately positioned polygon or triangle for the arrowhead

unless there is a compelling technical reason.

Keep:

- connector
- marker
- endpoint
- target

in compatible coordinate systems.

Arrow markers should have:

- an explicit padded `viewBox`
- a centered `refY`
- a correctly positioned `refX`
- appropriate marker dimensions
- `markerUnits="userSpaceOnUse"` when consistent visible size is required
- `markerUnits="strokeWidth"` when the arrowhead should scale predictably with
  the connector stroke

Do not choose marker dimensions from source values alone. Render the complete
connector and confirm that the shaft remains visible, the arrowhead is neither
oversized nor a tiny fragment, and the marker terminates at the target boundary.

Use line caps that do not visually protrude underneath the arrowhead.

Arrowheads must:

- meet the shaft cleanly
- share the shaft axis
- point directly toward the intended target
- remain outside target fills
- avoid covering target borders

## Paired Branch Connectors

When two or more connectors leave the same decision node as a matched branch:

- Design the paths as a pair before finalizing either path.
- Use the same stroke, marker, cap, join, and general curvature treatment.
- Start the branches from visually balanced points on the source shape.
- Use mirrored or deliberately corresponding control points when the layout is
  symmetric.
- Keep the branch labels close to their own paths and clearly separated from
  the shafts and arrowheads.
- Check the full path, not only its endpoint: a branch that is technically
  valid can still look tighter, flatter, or more awkward than its counterpart.
- End each arrow at the actual target boundary, choosing an entry point that
  does not crowd target text or icons.

Render both branches together at full and reduced sizes. Do not approve one
branch in isolation when the user asks for a matched pair.

Add an HTML comment above important connectors explaining what they connect.

Example:

```xml
<!-- Query embedding -> Vector search -->
<path
  d="..."
  marker-end="url(#arrow)"
/>
```

---

# Horizontal Process-Flow Rules

For diagrams containing a sequence of horizontal process cards:

- Keep connectors horizontally centered relative to their cards.
- Keep arrows inside the clear gap between cards.
- Preserve enough gap to show both the shaft and arrowhead clearly.
- Use consistent arrow style across the entire sequence.
- Ensure the complete flow can be recognized immediately without reading every label.

For a flow such as:

```text
Step A
→ Step B
→ Step C
→ Step D
```

the arrows should visually form a continuous sequence.

They must not appear as disconnected decorative marks.

---

# Curved and Dashed Connector Rules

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
- A secondary connector may be visually lighter than the main flow, but not ambiguous.
- The path should terminate at the receiving concept rather than at an arbitrary empty coordinate.

When a secondary source feeds a process step, the visual should make that dependency obvious.

---

# Connector Problem Propagation Rule

Whenever an arrow, connector, marker, label, overflow, clipping, spacing, alignment, or icon-consistency problem is discovered in one infographic:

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

A problem discovered in one infographic should be treated as a possible family-level regression.

---

# Icon Rules

Icons must have semantic purpose.

## Existing Badge and Icon Treatment

Before creating or replacing an icon, inspect the other icons in the same
infographic and identify the established treatment:

- Badge shape and size.
- Badge fill and contrast behavior.
- Icon fill or stroke color.
- Icon scale, visual weight, and internal padding.
- Center point and alignment relative to the card or concept label.

Reuse the existing badge geometry and icon transform when the request asks for
consistency. Do not introduce an unbadged icon into a repeated badge system or
invent a new circle size when a matching example already exists.

For inverse-contrast treatments, preserve the symbol, dimensions, spacing, and
alignment, then swap only the badge and icon colors required for legibility.
Keep the icon fully inside its badge and keep the badge comfortably inside its
parent card, node, or diamond.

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

For example, a cloud should remain a clean cloud silhouette unless an internal symbol communicates a meaningful related concept.

Do not mix noticeably different icon styles in one infographic.

---

# Visual Structure and Styling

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
- relationship maps for ownership, hierarchy, dependency, or parent-child relationships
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

# Typography Rules for Infographics

Use a consistent professional sans-serif typography system unless the project intentionally defines another family.

Maintain hierarchy between:

1. Category or eyebrow label
2. Infographic title
3. Section label
4. Card or concept title
5. Description
6. Footer or metadata

Do not introduce a visibly different display font merely for one title if it conflicts with the established project typography.

For related graphics, keep typography visually consistent even when compositions differ.

Ensure:

- headings remain readable
- body text has sufficient contrast
- descriptions are not excessively small
- multiline text has comfortable line-height
- font weights do not become unnecessarily heavy

The infographic should look like part of the documentation system, not a disconnected poster.

---

# SVG Accessibility and Source Requirements

SVG files must be self-contained and accessible.

Required:

- Include a valid `viewBox`.
- Preserve responsive scaling.
- Include a useful `<title>`.
- Include an accurate `<desc>`.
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
- Keep text elements and their nested `tspan` elements together when source line breaks could alter rendering.

Keep:

- SVG title
- SVG description
- page alt text
- Sphinx figure caption

aligned with the final visual.

Do not duplicate nearby explanatory text inside the SVG footer unless the footer contributes genuinely new information.

---

# Responsive SVG Rules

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

Do not assume an SVG is responsive merely because it has a `viewBox`.

---

# Editing Existing SVG Families

Edit SVG assets directly when practical.

When a correction applies to a shared technical family:

1. Identify every affected member.
2. Inspect all members.
3. Apply the technical correction consistently.
4. Preserve each graphic's subject-specific concept.
5. Preserve useful content.
6. Do not force unrelated SVGs into identical layouts.

Do not preserve:

- a weak flowchart
- a poor box grid
- a repetitive card layout
- an unclear arrow system
- a broken template

merely because it already exists.

Preserve useful information and relationships, not accidental geometry.

---

# Mandatory Render and Validation Workflow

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

10. If any relationship appears ambiguous or crowded, change the composition.

11. Rerender after every meaningful layout adjustment.

12. Continue until no obvious:
   - alignment
   - containment
   - connector
   - spacing
   - grouping
   - clipping
   - typography
   - icon
   problem remains.

13. Run XML/accessibility checks.

14. Run:

```bash
git diff --check
```

15. Run the repository's strict validation command:

```bash
./dev.sh validate
```

This checks the documentation and SVG structure, but it does not detect text
that extends beyond a drawn card. The rendered text-fit gate above remains
mandatory even when validation succeeds.

16. If browser tooling is available, inspect at:

   - 80% zoom
   - 100% zoom
   - 125% zoom
   - 150% zoom
   - high device-pixel-ratio rendering where practical

17. If browser tooling is unavailable, render equivalent SVG scales and inspect them manually.

Do not claim browser coverage if browser testing was not performed.

---

# Final Infographic Review

The final infographic review must confirm:

- The composition represents the topic.
- The graphic is not merely decorative.
- The chosen diagram type is justified by the subject.
- The graphic is not an unjustified flowchart.
- The graphic is not an unjustified card grid.
- The graphic is not an unjustified node map.
- Related graphics share technical quality without unnecessarily repeating composition.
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

Use lowercase, descriptive file names.

Prefer:

```text
configure-nginx-health-check.rst
restart-network-interface.rst
postgresql-delete-dependent-records.rst
retrieval-augmented-generation.rst
```

Avoid:

```text
new-topic.rst
notes2.rst
fix.rst
important.rst
test-page.rst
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
- No infographic text escapes its intended container.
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
- Text touching diagram boundaries
- Text crossing illustration boundaries
- Text crossing connectors
- Text outside cards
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

- [ ] Created, updated, or intentionally omitted a graphic based on explanatory value
- [ ] Chose a subject-driven composition
- [ ] Defined the visual concept before constructing the layout
- [ ] Confirmed the SVG was not automatically built from generic cards or nodes
- [ ] Compared redesigned SVGs with nearby and related graphics
- [ ] Confirmed unrelated graphics do not unnecessarily reuse the same composition
- [ ] Preserved information rather than blindly preserving weak geometry
- [ ] Rendered every affected SVG
- [ ] Measured final text bounds against every affected container's padded safe area
- [ ] Checked internal padding
- [ ] Checked focal hierarchy
- [ ] Checked contrast
- [ ] Checked alignment
- [ ] Checked icon consistency
- [ ] Reused the established badge treatment for repeated icons
- [ ] Confirmed inverse-contrast badges preserve symbol size and alignment
- [ ] Confirmed paired branch connectors use corresponding geometry
- [ ] Confirmed an explicitly scoped edit did not alter unrelated elements or files
- [ ] Checked desktop rendering
- [ ] Checked tablet rendering
- [ ] Checked mobile-equivalent rendering
- [ ] Checked approximately 100%, 75%, and 50% display widths
- [ ] Checked 80%, 100%, 125%, and 150% zoom when browser tooling was available
- [ ] Confirmed no text is clipped
- [ ] Confirmed no text leaves its card or label area
- [ ] Confirmed no text touches container borders
- [ ] Confirmed card and container borders are kept in front (topmost stroke overlay)
- [ ] Confirmed no connector is hidden behind a card
- [ ] Confirmed every arrowhead is clearly visible
- [ ] Confirmed arrows communicate direction immediately
- [ ] Confirmed connector shafts and arrowheads remain joined
- [ ] Confirmed secondary connectors remain understandable
- [ ] Confirmed numbered badges are centered when used
- [ ] Confirmed alt text matches the final visual
- [ ] Confirmed caption matches the final visual
- [ ] Confirmed SVG title and description match the final visual
- [ ] Added purposeful animation where dynamic flow, sequential steps, or packet movement improves clarity
- [ ] Confirmed moving packet dots strictly follow their motion path without detachment or scale displacement
- [ ] Confirmed flow lines bisect embedded callout pills and badges through their exact vertical center
- [ ] Confirmed animation stops cleanly under `@media (prefers-reduced-motion: reduce)`
- [ ] Confirmed animation runs with zero external JS dependencies inside `.. figure::`
- [ ] Removed unnecessary empty canvas space
- [ ] Checked related SVGs for the same defect whenever one regression was found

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
- Apply CSS `transform: scale()` or translations to elements animated with `<animateMotion>`, which displaces markers from their flow lines.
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

   Create or update one using the infographic standards above.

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
6. Any affected SVG has been rendered and visually inspected.
7. Text remains contained at supported sizes.
8. Arrows and connectors remain clearly visible and understandable.
9. Related infographics have been checked when a reusable visual defect was discovered.
10. Relevant validation commands pass or unrelated pre-existing failures are clearly identified.

Source correctness alone is not sufficient.

Rendered quality is part of correctness.


## Audit Regression Conventions

- Preserve stable page paths and existing fragment IDs when changing titles.
  Add an explicit target for a renamed heading when the old fragment is useful.
- Keep normal pages reachable from the root toctree. Use ``:orphan:`` only for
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
