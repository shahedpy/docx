# AGENTS.md

## Project Overview

This repository contains my personal documentation website built with Sphinx.

Live website:

- https://docx.shahedpy.me

The documentation contains notes about recurring technical tasks, commands, troubleshooting steps, development workflows, server administration, and topics collected from sources such as Instagram post images.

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
7. Improving comprehension with purposeful infographics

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

5. Plan an infographic that explains the new topic's main workflow, architecture,
   sequence, comparison, or decision path.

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

Visual Summary
--------------

Add an infographic that helps readers understand the topic at a glance.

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

## Infographics for New Topics

Every new documentation topic must include at least one purposeful infographic.
This applies to both new pages and substantial new sections added to existing
pages.

The infographic should make the topic easier to understand by showing the most
useful visual model, such as:

- A step-by-step workflow
- A system or component architecture
- A request, data, or deployment flow
- A decision tree
- A lifecycle or sequence
- A concise comparison of related options

Do not use a decorative image as the required infographic. The visual must
explain information from the topic, and it must not replace the written
instructions, commands, verification steps, or warnings.

When adding an infographic:

1. Verify every label, relationship, command, and technical claim.
2. Keep the layout focused, with minimal text and a clear reading order.
3. Make labels legible on both desktop and mobile screens.
4. Use sufficient color contrast and do not rely on color alone to communicate
   meaning.
5. Store the image in an ``assets`` directory close to the canonical topic,
   following the existing local structure.
6. Use a lowercase, descriptive filename such as
   ``nginx-health-check-flow.svg``.
7. Prefer SVG for diagrams and PNG or WebP for raster artwork.
8. Add meaningful alternative text and a short caption that describes what the
   visual explains.
9. Do not include secrets, private data, promotional text, watermarks, or
   copyrighted source artwork without permission.
10. Render the page and confirm that the infographic is sharp, correctly sized,
    not clipped, and understandable without relying on the caption alone.

### SVG Construction and Visual Quality

When creating or editing an SVG infographic, treat the rendered image as the
source of truth. A syntactically valid SVG is not complete until its layout has
been visually inspected.

1. Define an explicit ``viewBox`` and keep every shape, stroke, marker, and
   label inside it with visible outer padding. Account for stroke width and
   arrowhead size when calculating the bounds.
2. Use stable coordinates and dimensions for cards, nodes, rails, and text
   regions. Do not rely on text wrapping that may vary between SVG renderers.
3. Give each label enough horizontal and vertical space for its longest line.
   Keep text clear of borders, dashed lines, arrows, icons, and other labels.
4. Route connectors through intentional whitespace. Lines must not pass behind
   cards or through text unless that overlap is explicitly part of the design.
5. Place arrow tips at the target edge, point them in the direction of travel,
   and leave enough path length for the marker to render cleanly. Curved return
   arrows must approach their destination smoothly without a sharp final turn.
6. Control SVG drawing order deliberately. Draw background connectors before
   foreground nodes when the nodes should cover the lines, and draw visible
   return paths above panels when the entire path must remain visible.
7. When labels sit near a line, move them into a separate row or create a real
   gap in the line. Do not place text directly over a dashed or solid line and
   depend on the background color to hide the overlap.
8. Reuse CSS classes, markers, and a small, accessible color palette. Keep
   meaning understandable through labels and shape or position, not color
   alone.
9. Use common system font fallbacks and test that headings, labels, and body
   text remain inside their containers at the rendered size.
10. Render the SVG to a bitmap and inspect it at full size and at the size used
    by the documentation. Check every edge, arrowhead, connector, label, dashed
    line, and card for clipping, overlap, weak contrast, or awkward alignment.
11. After embedding the SVG, build the Sphinx page and inspect the rendered
    desktop and narrow/mobile layouts. Revise the SVG until both are legible.

Do not approve an SVG based only on its XML structure or browser preview at one
zoom level. The final rendered asset must have no clipped elements, hidden
lines, misdirected arrowheads, overlapping text, or accidental collisions.

For reStructuredText pages, use the ``figure`` directive:

```rst
.. figure:: assets/nginx-health-check-flow.svg
   :alt: Request flow through Nginx to the health check endpoint
   :align: center
   :width: 100%

   How an incoming health check request reaches the Nginx endpoint.
```

For MyST Markdown pages, use the equivalent figure or image syntax supported by
the project and include the same alternative text and caption.

If related pages reference the same canonical topic, reuse or reference the
canonical infographic instead of creating conflicting copies.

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
- Every new topic includes an accurate, readable infographic with alternative
  text and a caption.
- The documentation builds without warnings.

---

## Build and Validation

After changing documentation, run the available Sphinx build command.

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

Do not consider the task complete when the documentation build fails.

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
- [ ] Added a purposeful infographic for every new topic
- [ ] Verified infographic accuracy, legibility, alternative text, and caption
- [ ] Rendered each SVG and checked bounds, arrows, connectors, text clearance,
      alignment, and desktop/mobile legibility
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
- Add a new topic without a purposeful infographic.
- Use decorative, inaccurate, unreadable, or inaccessible visuals as
  infographics.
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
