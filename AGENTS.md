# AGENTS.md

## Project Overview

This repository contains my personal documentation website built with Sphinx.

Live website:

* https://docx.shahedpy.me

The documentation contains reusable guidance for recurring technical tasks, commands, troubleshooting, development workflows, and server administration.

The primary goal of this project is to maintain a clear, searchable, well-organized personal knowledge base.

---

## Core Principles

When adding or editing documentation, always prioritize:

1. Readability
2. Discoverability
3. Consistent structure
4. Avoiding duplicate content
5. Preserving useful existing information
6. Keeping related topics together

Do not create a new page or section before checking whether the topic already exists elsewhere in the documentation.

---

## Mandatory Workflow Before Adding Content

Before creating or adding any topic:

1. Search the entire repository for:

   * The proposed title
   * Important keywords
   * Alternative spellings
   * Related commands
   * Similar technical concepts

2. Inspect the existing table of contents and nearby related pages.

3. Determine whether the content should:

   * Update an existing section
   * Extend an existing page
   * Be merged with a similar topic
   * Become a new subsection
   * Become a completely new page

4. Only create a new page when no suitable existing location is available.

5. Determine whether a visual summary would materially improve the topic. Create or update one only when it adds explanatory value.

Example searches:

```bash
rg -i "django deployment"
rg -i "nginx"
rg -i "postgres.*backup"
rg -i "networkmanager|nmcli"
```

Do not rely only on exact title matches. Search using related terminology.

---

## Duplicate Content Prevention

Duplicate or near-duplicate topics must not be added in different locations.

Before adding content, compare it with existing documentation for:

* Similar titles
* Repeated explanations
* Identical commands
* Slightly reworded troubleshooting steps
* The same task documented under multiple categories

If duplicate content is found:

* Keep the most complete version.
* Merge useful details into one canonical section.
* Remove unnecessary repetition.
* Add a cross-reference from another relevant page when needed.
* Do not maintain two independent copies of the same instructions.

Use Sphinx references instead of copying the same content.

Example:

```rst
For the complete deployment process, see :ref:`django-deployment`.
```

---

## Canonical Topic Rule

Each topic should have one primary or canonical location.

Examples:

* Django deployment instructions belong in the Django or Deployment section.
* Nginx configuration belongs in the Server or Nginx section.
* PostgreSQL commands belong in the Database or PostgreSQL section.
* Flutter build issues belong in the Flutter section.
* Linux networking commands belong in the Networking section.
* Git commands belong in the Git section.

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

Do not add empty sections merely to follow the template. Include only sections that improve the page.

---

## Infographic Standards

Create or update an infographic only when it explains the topic better than structured text, code, or a simple table. Preserve the information and purpose of an existing graphic, but redesign its composition when the current layout is generic, repetitive, unreadable, or visually misleading.

The default is a subject-driven illustration or concept-led composition, not a flowchart. A process diagram is appropriate only when sequence, routing, branching, dependencies, hierarchy, lifecycle behavior, or another structural relationship is genuinely the subject.

### Concept, composition, and family review

Before drawing or editing an SVG, write down:

* The single idea the graphic should make memorable.
* The focal subject or visual metaphor.
* What the reader should notice first, second, and last.
* Which relationships need visual encoding and which labels can be omitted or shortened.
* Whether the composition is an illustration, an annotated object, a cutaway, a landscape, a comparison tableau, a relationship map, or a genuinely necessary process diagram.

Do not start with a fixed collection of cards, columns, nodes, numbered points, or connectors and then decorate it. Build the layout around the subject. Do not create one text card for every bullet in the documentation.

When several SVGs are updated together, inspect them as a collection. Share typography, accessibility, technical quality, and visual polish, but deliberately vary the visual concept, silhouette, focal object, scale, reading path, and composition. Changing only colors, labels, or icons does not make a repeated template specific to a new topic.

### Root causes to prevent

These failures are layout-system failures, not isolated pixel mistakes:

* Markers, headings, and descriptions were positioned independently, so a valid coordinate did not guarantee a visible point-to-label relationship.
* Marker positions were estimated from fixed Y values instead of calculated from the actual path or curve.
* A fixed five-step skeleton reserved space for points that did not exist, stretching the last segment to the goal.
* Labels were placed in whichever empty region was available, or alternated mechanically, without considering the local curve, nearby labels, or the optical grouping of the step.
* Text areas, inner padding, line wrapping, and transformed dimensions were not defined before placing copy, allowing text to escape a card, illustration, connector, or canvas.
* Local nudges were applied after the composition had already become too dense, instead of changing the path, point positions, text blocks, illustration scale, or canvas.
* SVGs were treated as complete after source inspection or a single render, so visual regressions survived into similar assets.
* A successful composition was reused as a template for unrelated topics, producing generic and repetitive graphics.

Every new SVG and every update to an existing SVG must address these causes explicitly.

### Layout and alignment rules

Before placing any geometry, inventory the actual visual elements:

* Count the actual numbered points or concept anchors.
* Identify the corresponding heading and description for every point.
* Identify the start element, goal/end element, central illustration, icons, path segments, and connectors.
* Estimate the text width, line count, and safe area required by each block.
* Mark the minimum clearances from paths, markers, icons, other text, and canvas edges.

#### Point, path, and text grouping

For every numbered step or concept anchor:

1. Treat the point, heading, and description as one coordinated visual group.
2. Keep the heading and description together; do not let the heading visually attach to one point while the description appears to belong to another.
3. Position the marker on the actual path or intended visual anchor. For a curved path, calculate the marker center from the curve at the selected position; do not use an approximate fixed Y coordinate.
4. Keep the marker, its text group, and any leader line in the same coordinate system. A leader line is appropriate when text cannot sit beside the point without crowding.
5. Maintain intentional optical clearance between the marker, path, heading, description, and neighboring groups.
6. Keep the sequence readable along the actual path. The reader must be able to identify the next point and its text without tracing ambiguous or crossing relationships.

A marker that is mathematically near a path but visually detached fails this rule. A label that is technically close but optically associated with a different point also fails this rule.

#### Dynamic spacing and goal placement

Spacing must respond to the content that is actually present:

* Distribute points from the real number of points, not from a fixed five-point or template layout.
* Recalculate path curvature, point positions, and text positions together when a point is added or removed.
* Do not reserve a gap for a missing or nonexistent step.
* Let intervals vary when text length, curve direction, illustration scale, or local readability requires it; equal intervals are not mandatory.
* Keep the final point and goal/end element in an intentional relationship. The final segment must feel like completion, not an empty placeholder run.
* Move or resize the goal, path, marker group, or viewBox when the final gap is too long or the composition is cramped.
* Use content-aware spacing for central illustrations and radial anchors as well. Do not place an outer point so close to the central subject that its connector or label feels compressed.
* Check both point-to-point gaps and the final point-to-goal gap after every structural change.

#### Optical label placement and containment

Choose the placement of each complete text block—above, below, left, or right—by inspecting:

* The local path shape and slope.
* The available safe area and inner padding.
* The neighboring point groups and text blocks.
* The size and line count of the heading and description.
* The reading path and overall visual balance.

Do not place text only because an empty coordinate region exists. Do not force every label above the path, below the path, or into a mechanical alternating pattern.

* Prefer below the point or local path segment when side or upper placement is crowded, detached, or visually awkward.
* For a point on an upper arc, consider placing its text below it when that creates the stronger group.
* For a point on a lower arc, consider placing its text above it only when the heading and description remain clear and associated.
* Keep the heading and description in one block with consistent baseline spacing.
* Never place text directly on a road or path merely because the coordinates technically fit.
* Keep text away from connector strokes, anchor points, icons, decorative shapes, and the central illustration unless intentional overlap is part of the concept.

Every text block needs a defined safe zone. Its measured or conservatively estimated bounds must remain fully inside that zone with visible inner padding. Rewrap long text before shrinking it. Keep multiline tspans centered on the same intended center coordinate when centered alignment is required. Do not allow any line to run beyond its card, illustration area, path-side label zone, or canvas.

If a clean placement cannot be achieved with the current arrangement, change the composition: rewrap or shorten the copy, widen or move the block, adjust the path or marker, scale or move the illustration, add a leader, or resize the viewBox. Do not solve a structural collision with a series of arbitrary small nudges.

#### Icons and decorative marks

Icons must have semantic purpose and clean silhouettes. Remove stray strokes, construction lines, or interior shapes that resemble letters or arbitrary symbols. For example, a cloud should be a clean cloud silhouette unless an internal symbol clearly communicates a related concept.

### Visual structure and styling

Use illustration as the default:

* Use a scene, metaphor, annotated object, cutaway, symbolic composition, or technical object in context for concepts and overviews.
* Use layers or an exploded view when boundaries or parts are the important relationship.
* Use a comparison tableau for alternatives and trade-offs.
* Use a relationship map only when ownership, dependency, hierarchy, or parent-child structure is the idea.
* Use a timeline, flow, decision tree, or branch only when order or conditional logic is the idea.

Keep visuals responsible for as much meaning as possible. Use concise labels, short descriptions, meaningful shapes, and deliberate depth, scale, texture, lighting, and color. Do not add effects or decoration that compete with the subject.

### SVG accessibility and source requirements

SVG files must be self-contained and accessible:

* Include a viewBox and preserve responsive scaling.
* Include a useful title and an accurate desc element.
* Use real text elements for labels whenever practical.
* Escape special characters in XML text.
* Avoid remote images, external fonts, scripts, and hidden dependencies.
* Keep all text and geometry inside the viewBox at every supported size.
* Keep structural SVG elements, connectors, shapes, and text blocks readable in source, with unrelated elements on separate lines.
* Keep each text element and its nested tspans together when source line breaks could change rendered whitespace or positioning.
* Keep alt text and the Sphinx figure caption aligned with the final visual. Do not duplicate a nearby takeaway as footer text inside the SVG unless it adds new information.

### Connector rules

Use connectors only when they communicate a real relationship.

* Use one SVG line or path with marker-end for each directed connector.
* Do not build a connector shaft and arrow triangle as separately positioned elements.
* Keep the connector, marker, endpoint, and target in the same coordinate system.
* Give arrow markers an explicit padded viewBox, a centered refY, a correctly positioned refX, and markerUnits="userSpaceOnUse" when consistent size is required.
* Use a line cap that does not protrude underneath an arrowhead.
* Ensure arrowheads meet the shaft, share its axis, remain outside target fills, and do not cover target borders.
* Add an HTML comment above each connector explaining what it connects.
* In a branch diagram, route every outgoing connector clearly to its receiving element.

### Editing existing SVG families

Edit SVG assets directly. When a correction applies to a shared technical family, identify every affected member and inspect all of them. Apply the rule consistently while preserving each graphic's subject-specific concept and composition.

Do not force unrelated SVGs into identical layouts. Do not preserve a weak flowchart, box grid, or repeated composition merely because it already exists. Preserve useful information and relationships, not accidental geometry.

### Mandatory render and validation workflow

Before considering an SVG complete:

1. Review the source and identify its concept, actual point count, point-to-text pairings, safe zones, path/goal relationship, and neighboring family members.
2. Render every affected SVG at desktop, tablet, and mobile-equivalent widths.
3. Inspect the rendered output, not only the coordinates. Inspect every numbered point or concept anchor at full size and in a collection view.
4. For every group, confirm that the marker is on its actual path or anchor, the heading and description belong to it, and no text overlaps a marker, path, icon, connector, neighboring group, or canvas boundary.
5. Confirm that text is wrapped and fully contained within its intended zone with visible inner padding.
6. Check point-to-point spacing, central-illustration clearance, final-point-to-goal spacing, optical balance, reading order, and empty space caused by missing steps.
7. If any relationship is ambiguous or crowded, change the composition and rerender. Do not declare completion because the coordinates are technically valid.
8. Rerender after every adjustment and continue until no obvious visual alignment, containment, spacing, or grouping issue remains.
9. Run XML/accessibility checks, git diff --check, and the repository's strict Sphinx validation command: ./dev.sh validate.
10. If browser tooling is available, test 80%, 100%, 125%, and 150% zoom plus high device-pixel-ratio rendering. If browser tooling is unavailable, render equivalent SVG scales, inspect them explicitly, and report that limitation rather than claiming browser coverage.

The final review must also confirm:

* The composition represents the topic and is not merely decorative.
* The graphic is not an unjustified flowchart, box grid, card layout, node map, or text-filled template.
* Related graphics share quality and technical conventions without repeating an unrelated composition.
* The title, desc, alt text, and caption match the final visual.
* No unnecessary canvas space remains after deleted or moved content.
* The documentation build has no warnings caused by the change.

## Title Guidelines

Titles must be:

* Specific
* Searchable
* Descriptive
* Consistent with existing naming conventions

Prefer:

```text
Restart a Network Interface with nmcli
Configure an Nginx Health Check Endpoint
Delete a PostgreSQL Record with Foreign Key Dependencies
Deploy a Django Application with uWSGI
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

Do not create multiple titles that describe the same task differently.

---

## Writing Style

Write documentation in clear, direct English.

Use:

* Short paragraphs
* Descriptive headings
* Numbered steps for procedures
* Bullet lists for related items
* Code blocks for commands
* Notes and warnings only when useful

Prefer direct instructions:

```text
Restart the Nginx service.
```

Avoid unnecessarily conversational wording:

```text
Now we are going to restart the Nginx service.
```

Avoid repeating the same explanation before and after a command.

---

## Command Documentation

Commands must be presented in executable code blocks.

Example:

```bash
sudo systemctl restart nginx
sudo systemctl status nginx
```

For destructive or high-risk commands:

* Explain what the command changes.
* Include a warning.
* Provide a verification command.
* Avoid unsafe placeholders that could cause accidental deletion.

Example:

```rst
.. warning::

   This command deletes the selected record permanently. Verify the record ID
   before running it.
```

Do not include shell prompts unless they are needed to explain the environment.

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

* Be complete enough to understand
* Use consistent indentation
* Include the correct language identifier
* Avoid unrelated code
* Preserve important context
* Use placeholders for secrets and environment-specific values

Example:

```nginx
location = /health {
    access_log off;
    default_type text/plain;
    return 200 "OK\n";
}
```

Never include real passwords, tokens, private keys, or confidential credentials.

Use placeholders:

```text
YOUR_DATABASE_PASSWORD
YOUR_SERVER_IP
YOUR_DOMAIN
```

---

## Image-Based Topic Workflow

Some topics may be created from Instagram posts, screenshots, or other images.

When documenting content from an image:

1. Extract the underlying concept, not only the visible caption.
2. Correct spelling, formatting, and technical inaccuracies.
3. Verify commands and code before adding them.
4. Rewrite the content in the documentation's established style.
5. Search for an existing related topic before creating a new section.
6. Do not mention Instagram unless the source itself is relevant.
7. Do not copy promotional, decorative, or engagement-focused text.
8. Add only information that is useful for future reference.

An image may contain incomplete or misleading information.

Treat it as source material, not as authoritative documentation.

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
2. Keep the navigation order logical.
3. Place related topics next to each other.
4. Avoid adding the same page to multiple unrelated `toctree` sections.
5. Check that the page is reachable from the main navigation.
6. Do not create deeply nested navigation without a clear need.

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

* Preserve correct and useful information.
* Improve unclear wording.
* Fix outdated commands when verified.
* Merge repeated sections.
* Remove obsolete duplication.
* Keep the page focused on its primary topic.
* Avoid rewriting unrelated sections without a reason.
* Preserve existing Sphinx labels unless they are incorrect.

If moving a section to another page:

1. Move the complete relevant content.
2. Add an appropriate Sphinx label at the destination.
3. Replace the old duplicated content with a reference when useful.
4. Confirm that no internal references are broken.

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

Before completing any documentation change, verify that:

* The title clearly describes the topic.
* The topic is in the correct category.
* No equivalent section already exists.
* Steps are in the correct order.
* Commands are separated from explanations.
* Long paragraphs are divided where appropriate.
* Repeated text has been removed.
* Related pages use references instead of duplicate content.
* Terminology is consistent.
* The page is understandable without the original image or conversation.
* Each infographic has accurate alt text, a useful caption, and readable text.
* Infographic compositions are subject-driven rather than template-driven.
* Unrelated SVGs do not unnecessarily repeat the same visual composition.
* The documentation builds without warnings caused by the change.

---

## Build and Validation

After changing documentation, run the available Sphinx build command.

For this repository, prefer the strict Sphinx validation command:

```bash
./dev.sh validate
```

Common commands include:

```bash
make html
```

Or:

```bash
sphinx-build -b html source build/html
```

Use the command supported by this repository.

Check for:

* Build errors
* Sphinx warnings
* Missing references
* Duplicate labels
* Invalid directives
* Pages missing from a `toctree`
* Broken formatting
* Incorrect code-block indentation
* SVG connector or marker regressions when connectors are used
* Missing, duplicated, or off-center numbered badges when numbered nodes are used
* Text touching or crossing illustration, label, or diagram boundaries
* SVG content extending outside the `viewBox`
* Unreadable text at smaller viewport sizes
* Unintentionally repeated infographic compositions

Do not report the task as successfully completed while the documentation build has errors caused by the change.

Report unrelated pre-existing failures separately.

---

## Final Review Checklist

Before finalizing a change:

* [ ] Searched for existing related content
* [ ] Confirmed the canonical topic location
* [ ] Avoided creating duplicate documentation
* [ ] Used a clear and searchable title
* [ ] Followed the existing Sphinx format
* [ ] Added or updated the correct `toctree`
* [ ] Used cross-references where appropriate
* [ ] Verified commands and code examples
* [ ] Created, updated, or intentionally omitted a graphic based on the topic's meaning
* [ ] Chose an illustrative or concept-led composition by default
* [ ] Defined the SVG's visual concept before constructing its layout
* [ ] Confirmed that the SVG was not built by default from cards, boxes, nodes, or repeated panels
* [ ] Compared redesigned SVGs with nearby and related infographics
* [ ] Confirmed that unrelated graphics do not unnecessarily reuse the same composition
* [ ] Preserved information rather than blindly preserving weak existing layouts
* [ ] Rendered each affected SVG
* [ ] Checked bounds, focal hierarchy, text clearance, composition, contrast, and alignment
* [ ] Checked desktop, tablet, and mobile legibility
* [ ] Checked affected infographic families at 80%, 100%, 125%, and 150% zoom when browser tooling was available
* [ ] If numbered nodes or badges are used, confirmed they are necessary and centered with visible inner padding
* [ ] If connectors are used, confirmed arrowheads remain joined, centered, visible, and clearly aimed at their receiving elements
* [ ] Confirmed infographic alt text, caption, title, and description match the final visual
* [ ] Removed duplicated text already explained by the page or figure caption
* [ ] Removed unnecessary empty canvas space
* [ ] Removed secrets and private information
* [ ] Ran the Sphinx build
* [ ] Resolved relevant build warnings
* [ ] Reviewed the rendered page for readability

---

## Prohibited Behaviors

Do not:

* Add the same topic to multiple pages.
* Create a new page without searching the repository.
* Copy image text without reviewing or rewriting it.
* Invent commands, configuration options, or technical facts.
* Add unverified solutions as confirmed fixes.
* Place unrelated tasks on the same page.
* Use vague page titles.
* Include credentials or sensitive information.
* Break existing Sphinx labels or references.
* Add pages that are not included in navigation.
* Rewrite the entire documentation structure unnecessarily.
* Create files such as `notes.rst`, `misc.rst`, or `random.rst` as dumping grounds.
* Generate an infographic solely because content was updated.
* Default to flowcharts, card grids, node maps, or text-filled boxes for visual summaries.
* Use one SVG composition as a template for unrelated topics.
* Treat changing colors, labels, or icons as sufficient differentiation when the underlying composition remains the same.
* Preserve a poor existing SVG layout merely because it already exists.
* Interpret visual consistency as a requirement for identical layouts.

---

## Decision Rule for New Content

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

When uncertain, prefer improving an existing page over creating a new one.
