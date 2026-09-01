# AGENTS.md

## Project Overview

This repository contains my personal documentation website built with Sphinx.

Live website:

- https://docx.shahedpy.me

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
   - The proposed title
   - Important keywords
   - Alternative spellings
   - Related commands
   - Similar technical concepts

2. Inspect the existing table of contents and nearby related pages.

3. Determine whether the content should:
   - Update an existing section
   - Extend an existing page
   - Be merged with a similar topic
   - Become a new subsection
   - Become a completely new page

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

- Similar titles
- Repeated explanations
- Identical commands
- Slightly reworded troubleshooting steps
- The same task documented under multiple categories

If duplicate content is found:

- Keep the most complete version.
- Merge useful details into one canonical section.
- Remove unnecessary repetition.
- Add a cross-reference from another relevant page when needed.
- Do not maintain two independent copies of the same instructions.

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

Do not add empty sections merely to follow the template. Include only sections that improve the page.

---

## Infographic Standards

Create or update an infographic only when it communicates the topic more
clearly than structured text, a code example, or a simple table.

Do not add a visual solely because a topic was substantially updated.
For small changes, preserve the existing visual unless the underlying concept,
workflow, or relationships changed.

The default visual language is a creative illustration or concept-led
infographic, not a flowchart. Each graphic should make the meaning of the topic
visible through a focal subject, visual metaphor, symbolic composition, objects,
an environment, or a small visual story. It must not merely arrange the page's
text inside boxes.

Before creating a graphic, identify the single idea it should make memorable:

- What object, scene, metaphor, or visual relationship best represents the idea?
- What should the reader notice first, second, and last?
- Which details can be shown visually instead of written as labels?
- Is a structured diagram genuinely necessary, or would an illustration,
  annotated object, editorial composition, or conceptual scene explain it
  better?

Creative SVG generation brief:

- Favor distinctive compositions such as an annotated illustration, exploded
  view, layered landscape, cutaway, ecosystem, dashboard-like editorial panel,
  comparison tableau, symbolic collage, technical object in context, or a
  metaphorical scene.
- Use varied scale, depth, framing, silhouettes, icons, patterns, textures,
  lighting, and visual accents where they clarify the concept. Combine these
  deliberately rather than decorating an otherwise empty layout.
- Let visuals carry the explanation. Use text sparingly for titles, essential
  labels, and short callouts; never create one text card for every bullet point.
- Vary composition, color balance, focal point, and illustration style between
  topics. The result should feel modern, polished, purposeful, and specific to
  the subject rather than like a repeated template.
- Use a cohesive, accessible palette with strong contrast. A restrained palette
  is useful, but do not force every graphic into the same number of colors or
  card geometry. Gradients, shadows, texture, and depth are allowed when they
  support the concept and remain readable.
- Avoid flowcharts, process diagrams, node-and-arrow layouts, box grids, and
  card-heavy compositions by default. Use them only when sequence, branching,
  routing, dependencies, or another explicit structure is the subject itself.
- When a process diagram is genuinely required, keep it subordinate to the
  concept: add meaningful objects or context, use the fewest necessary nodes,
  and consider a hybrid illustrated composition before using a plain chain of
  boxes and arrows.

Choose a visual structure that fits the subject, with illustration as the
default:

- Use a scene, metaphor, annotated object, cutaway, or symbolic composition for
  concepts, technologies, principles, and explanatory overviews.
- Use layers, an exploded view, or a visual stack when boundaries or parts are
  the important relationship.
- Use a comparison tableau or visual juxtaposition for alternatives and
  trade-offs.
- Use a relationship map only when ownership, dependencies, hierarchy, or
  parent-child links are the idea being taught.
- Use a timeline, flow, decision tree, or branch only when order, routing,
  conditional logic, or lifecycle behavior is the idea being taught.
- Use a topic map only when navigation or conceptual grouping is genuinely the
  purpose; do not treat it as the default format for every overview page.

Design the graphic for scanning without making it schematic:

- Establish a clear focal point and reading path through composition, contrast,
  scale, and whitespace. The reading path does not have to be left-to-right or
  top-to-bottom.
- Keep copy concise and readable. Rewrite or rewrap text before reducing it to
  an unreadable size, and never let text carry an idea that could be shown.
- Use shapes, icons, objects, and connectors as meaningful visual language, not
  as interchangeable containers. Do not add ornamental elements that compete
  with the subject.
- Keep labels centered within their visual context, with visible inner padding.
- Keep all text fully inside its shape with visible inner padding on every side.
  Do not place the final text baseline on the bottom border. Center every
  multiline group as a unit, and ensure nested `<tspan>` elements use the same
  center coordinate as their parent text element. Rewrite or rewrap copy before
  reducing it to an unreadable font size.
- Include a useful title, and use the Sphinx figure caption for the takeaway
  when the page already has one. Do not duplicate the same takeaway or summary
  as footer text inside the SVG; embedded takeaway text is only appropriate
  when it adds information that is not already in the nearby caption or page
  text.

```rst
Visual Summary
--------------

.. figure:: assets/example-illustration.svg
   :alt: Short description of the subject, visual concept, and outcome
   :align: center
   :width: 100%

   One sentence explaining what the reader should learn from the graphic.
```

SVG files must be self-contained and accessible:

- Include a `viewBox` so the graphic scales cleanly.
- Include `<title>` and `<desc>` elements that describe the visual.
- Use real text elements for labels whenever practical.
- Escape special characters in text.
- Avoid external fonts, remote images, scripts, and hidden dependencies.
- Keep text within the canvas bounds at desktop and mobile widths.

SVG source formatting:

- Keep each structural SVG element, including connectors, groups, shapes, and
  text blocks, on its own source line. Do not pack multiple elements onto one
  line.
- Wrap long attribute lists and text content across multiple indented lines
  when a source line becomes unwieldy. Preserve the existing geometry, text,
  and accessibility semantics during formatting-only changes.
- Keep a `<text>` element and its nested `<tspan>` run together when inserting
  line breaks would add whitespace text nodes or change rendered positioning.
- Apply this formatting consistently to every SVG asset and to every member of
  a matching infographic layout family.

If the subject genuinely requires connectors, implement them as reusable SVG
geometry. Do not add arrows merely to make an illustration look organized:

- Use one SVG `<line>` or `<path>` with `marker-end` for each directed
  connector. Do not construct a shaft and triangle as separately positioned
  elements; independent coordinates drift at browser zoom levels and on
  high-DPI displays.
- Give each marker an explicit padded `viewBox`, centered `refY`, and a `refX`
  at the arrow tip. Use `markerUnits="userSpaceOnUse"` when a consistent visual
  size is required across connector stroke widths.
- Use a line cap that does not protrude beneath the marker. Keep the marker path,
  connector stroke, and endpoint in the same coordinate system instead of
  compensating with diagram-specific pixel offsets.
- Draw connector routes consistently on both sides of symmetric layouts. For
  branch diagrams, each outgoing route must leave the decision node clearly and
  terminate at the receiving element with a fully visible arrowhead.
- Add HTML comments above connector paths and lines explaining what they connect
  (e.g., `<!-- Arrow 1 to 2 -->`).

Edit SVG assets directly. When a correction applies to a shared layout family,
inspect and update every matching infographic so the family remains
consistent.

Before finalizing an infographic:

1. Render every affected SVG in the layout family, not only the reported
   example, and inspect the rendered result rather than only the source code.
2. Check desktop, tablet, and mobile widths. Test browser zoom at 80%, 100%,
   125%, and 150%, and inspect at high device-pixel ratios when browser tooling
   is available. If a live browser is unavailable, render equivalent SVG scales
   and explicitly report that limitation instead of claiming a browser test.
3. Check bounds, text wrapping, focal hierarchy, visual clarity, contrast,
   inner padding, and mobile legibility.
4. Confirm that the composition represents the topic itself, uses visual
   storytelling or metaphor where appropriate, and is not a generic flowchart,
   box grid, or text-filled template.
5. If the graphic uses numbered steps, badges, decision nodes, or connectors,
   confirm that each is necessary, aligned, readable, and visually integrated.
   Arrowheads must share the shaft axis, meet the shaft without a gap or excess
   overlap, remain outside target fills, and avoid covering borders.
6. Confirm the caption and alt text still match the final graphic.
7. Remove duplicated information if the graphic merely repeats nearby headings,
   captions, or page text.
8. Confirm the SVG canvas is sized to the final content and does not preserve
   unused space for removed footer or takeaway text.

Do not create an infographic that is only decoration. If the visual does not
make the page easier to understand, improve the concept or omit the graphic.

---

## Title Guidelines

Titles must be:

- Specific
- Searchable
- Descriptive
- Consistent with existing naming conventions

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

- Be complete enough to understand
- Use consistent indentation
- Include the correct language identifier
- Avoid unrelated code
- Preserve important context
- Use placeholders for secrets and environment-specific values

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

An image may contain incomplete or misleading information. Treat it as source material, not as authoritative documentation.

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

- Preserve correct and useful information.
- Improve unclear wording.
- Fix outdated commands when verified.
- Merge repeated sections.
- Remove obsolete duplication.
- Keep the page focused on its primary topic.
- Avoid rewriting unrelated sections without a reason.
- Preserve existing Sphinx labels unless they are incorrect.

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

Do not add a related-topic link merely because two pages mention the same technology. The relationship should help the reader complete or understand the task.

---

## Readability Checks

Before completing any documentation change, verify that:

- The title clearly describes the topic.
- The topic is in the correct category.
- No equivalent section already exists.
- Steps are in the correct order.
- Commands are separated from explanations.
- Long paragraphs are divided where appropriate.
- Repeated text has been removed.
- Related pages use references instead of duplicate content.
- Terminology is consistent.
- The page is understandable without the original image or conversation.
- Each infographic has accurate alt text, a useful caption, and readable text.
- The documentation builds without warnings.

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

- Build errors
- Sphinx warnings
- Missing references
- Duplicate labels
- Invalid directives
- Pages missing from a `toctree`
- Broken formatting
- Incorrect code-block indentation
- SVG connector or marker regressions when connectors are used
- Missing, duplicated, or off-center numbered badges when numbered nodes are used
- Text touching or crossing illustration, label, or diagram boundaries

Do not report the task as successfully completed while the documentation build has errors caused by the change. Report unrelated pre-existing failures separately.

---

## Final Review Checklist

Before finalizing a change:

- [ ] Searched for existing related content
- [ ] Confirmed the canonical topic location
- [ ] Avoided creating duplicate documentation
- [ ] Used a clear and searchable title
- [ ] Followed the existing Sphinx format
- [ ] Added or updated the correct `toctree`
- [ ] Used cross-references where appropriate
- [ ] Verified commands and code examples
- [ ] Created, updated, or intentionally omitted a graphic based on the
      topic's meaning, choosing an illustrative composition by default
- [ ] Rendered each SVG and checked bounds, focal hierarchy, text clearance,
      composition, contrast, alignment, and desktop/tablet/mobile legibility
- [ ] Checked affected infographic families at 80%, 100%, 125%, and 150% zoom
      when browser tooling was available
- [ ] If numbered nodes or badges are used, confirmed they are necessary and
      centered with visible inner padding
- [ ] If connectors are used, confirmed arrowheads remain joined, centered,
      visible, and clearly aimed at their receiving elements
- [ ] Confirmed infographic alt text, caption, title, and description match the
      final visual
- [ ] Removed secrets and private information
- [ ] Ran the Sphinx build
- [ ] Resolved relevant build warnings
- [ ] Reviewed the rendered page for readability

---

## Prohibited Behaviors

Do not:

- Add the same topic to multiple pages.
- Create a new page without searching the repository.
- Copy image text without reviewing or rewriting it.
- Invent commands, configuration options, or technical facts.
- Add unverified solutions as confirmed fixes.
- Place unrelated tasks on the same page.
- Use vague page titles.
- Include credentials or sensitive information.
- Break existing Sphinx labels or references.
- Add pages that are not included in navigation.
- Rewrite the entire documentation structure unnecessarily.
- Create files such as `notes.rst`, `misc.rst`, or `random.rst` as dumping grounds.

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
