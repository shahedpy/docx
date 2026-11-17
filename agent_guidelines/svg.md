# SVG and Infographic Guidelines

This file contains the complete SVG and infographic standards for this
repository. Read it in full before creating, modifying, or reviewing any
SVG asset.

These rules apply to:

- New SVGs
- Modifications to existing SVGs
- SVG family reviews
- SVG-related validation and completion checks

Explicit user constraints (such as "only", "inside", "preserve", and "do
not change") always take priority over default preferences described here.

---

## Purpose and When to Create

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

### Smaller, Modular Infographics vs. Monolithic Canvases

When explaining complex, multi-part architectures, protocol stacks, or workflows:

- **Deconstruct into focused visuals:** Instead of creating a single massive, monolithic canvas that tries to illustrate every concept at once, prefer creating multiple smaller, topic-specific infographics.
- **Contextual proximity:** Place each smaller visual directly within the specific section that discusses that mechanism. This keeps visual reference and textual explanation side by side.
- **Compact aspect ratios:** Keep canvas heights compact (e.g., aspect ratios around 960x380 to 960x420) so diagrams enhance readability rather than pushing textual content off the screen.
- **Visual family consistency:** Maintain unified color tokens, typography, border styling, and animation speed across the group of smaller graphics while letting each individual composition focus purely on its subject.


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

Do not start from a fixed collection of cards, columns, nodes, numbered
points, or connectors and then decorate it.

Build the layout around the subject.

Do not create one text card for every bullet in the documentation.

---

## Infographic Family Review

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

## Visual Structure and Styling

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

## Pre-Layout Inventory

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

## Point, Path, and Text Grouping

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

## Dynamic Spacing

Spacing must respond to the content that actually exists.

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

## Text Containment Rules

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

### Required Behavior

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

### Mathematical Container Sizing for Pills, Capsules, and Badges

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

### Final Text-Fit Gate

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

### Text Overflow and Containment Prevention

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

### Container Card Height for Secondary UI Badges and Port Chips

When a container card (e.g., an Ethernet Switch, Server, or Gateway card) contains secondary port chips, role badges, or action tags:

1. **Vertical Row Separation:** Badges must never share horizontal or vertical space with the card title or subtitle text.
2. **Adequate Card Height:** Ensure the container card has sufficient height ($\ge 95\text{px}$) to accommodate:
   - Header band: `y=0..24`
   - Card Title: `y=46`
   - Card Description: `y=64`
   - Dedicated Badge Row: `y=72..92` (bottom margin $\ge 6\text{px}$ before card border).
3. **Zero Collision:** Verify visually and programmatically that no badge rectangle overlaps or intersects title/description text baselines.

### Independent Translation Groups for Repeated Elements

When rendering repeated summary chips, parameter badges, or multi-column data cards:

1. **Wrap in Dedicated `<g transform="translate(x, y)">`:** Every repeated item—including its background `<rect>` and all accompanying `<text>` and `<tspan>` elements—must be enclosed inside its own translation group.
2. **Prevent Zero-Offset Text Collapses:** Never specify `x="..."` on `<rect>` while leaving `<text>` untranslated with `x="0"` or `x="8"`. Omitting individual translation groups causes all text labels across all columns to collapse and stack illegibly in the first box.

---

## Card and Node Rules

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

### Keep Borders in Front (Mandatory)

MANDATORY: Always keep card borders in front.

In SVG, painting order follows document order. A path header or inner fill
drawn after a bordered rect will paint over the card's outer border stroke,
causing clipped, dimmed, or missing top borders. Always render the border
as an unfilled stroke overlay (fill="none") as the topmost element in the
card's DOM group.

#### Card Header Corners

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

## Color Contrast and Dark Mode Legibility

### 1. Dual-Sided Contrast Rule (Zero Dark-on-Dark and Zero Light-on-Light)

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

### 2. Standard Contrast Solutions for Badges and Pills

Always implement one of the three verified patterns below:

#### Pattern A: Theme-Aware Badge Text Tokens (Default for Solid Pills)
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

#### Pattern B: Jewel-Tone Surface with Luminous Border (When White Text Must Be Preserved)
When white text is required for branding, swap the badge background in dark mode from bright pastel to deep jewel-tone solid fill, accented by a 1px glowing border:
```xml
<rect width="84" height="24" rx="4" fill="var(--diagram-accent-solid, #1E40AF)" stroke="var(--diagram-accent, #60A5FA)" stroke-width="1"/>
<text x="42" y="16" font-family="Inter,Arial,sans-serif" font-size="11" font-weight="750" text-anchor="middle" fill="#FFFFFF">8080</text>
```

#### Pattern C: Tinted Surface + Border + Accent Text (For Secondary Chips & Tags)
For secondary status chips, HTTP method tags, or category tags:
```xml
<rect width="128" height="22" rx="4" fill="var(--diagram-accent-surface, #EFF6FF)" stroke="var(--diagram-accent-border, #BFDBFE)" stroke-width="1"/>
<text x="64" y="15" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--diagram-accent, #2563EB)">NAT TRANSLATION</text>
```

### 3. Takeaway and Principle Banner Standards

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
3. **Safe right margin:** Ensure `column_offset + description_width <= banner_width - 24px` to guarantee breathing room before the right border.

---

## Arrow and Connector Rules

Connectors are functional visual elements. They must clearly communicate
relationships and direction.

### General Connector Requirements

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
- Do not let arrowheads become tiny purple or colored fragments between
  cards.
- Do not use weak or ambiguous connector geometry.

If cards are too close together for a clear arrow, move or resize the
cards. Do not squeeze the arrow into the remaining gap.

### Flow Lines and Embedded Callout / Description Pills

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

### Separation of Connector Lines and Step Labels (Zero Text Collision)

Connector lines, dashed rails, and animated moving packet dots must NEVER run directly through, across, or behind text labels, step badges, or description pills:

1. **Clear vertical distance:** Place step badges and text blocks with comfortable vertical clearance ($\ge 8\text{px}$) above or below horizontal connector lines.
2. **Dedicated inter-node gaps:** In hierarchical or stepped node diagrams (e.g., Root → TLD → Authoritative), place referral badges in the clear horizontal gap between cards above the line rather than straddling the card borders or covering line corners.
3. **Line breaks around pills:** If a label pill must sit directly on a connector path, explicitly break the line before the pill and resume after it, or place an opaque solid background plate (`fill="var(--diagram-surface)"`) behind the text so neither dashed strokes nor animated packet dots cross through the typography.

### SVG Marker Arrowhead Orientation (`orient="auto"` and Reverse Vectors)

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

### Directed SVG Connectors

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

### Paired Branch Connectors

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

## Horizontal Process-Flow Rules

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

## Curved and Dashed Connector Rules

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

## Connector Problem Propagation Rule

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

## Icon Rules

Icons must have semantic purpose.

### Existing Badge and Icon Treatment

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

## Typography Rules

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

## SVG Accessibility and Source Requirements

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

## Responsive SVG Rules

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

## Purposeful Animation Standards

Add animation to infographics wherever dynamic motion materially clarifies
the topic.

### When to Animate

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

### When NOT to Animate

Avoid animation when:

- The graphic is a static classification, cheat sheet table, syntax map,
  or static architecture inventory without directional flow.
- The motion is merely decorative, continuous spinning, flashing, or
  distracting from text readability.

### Animation Implementation Rules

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

7. Preventing initial (0, 0) packet dot flash on load: When using
   animateMotion with a start delay (begin > 0s), browsers render the
   circle at its base coordinates (cx=0, cy=0) during the pre-start delay.
   Always set opacity="0" on delayed circles and pair with a synchronized
   SMIL trigger (<set attributeName="opacity" to="1" begin="X.Xs"/>) matching
   the exact begin time of animateMotion so the dot is 100% invisible before
   motion starts.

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

---

## Component Proportions and Storage Icon Geometry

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

## Surgical SVG Edit Scope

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

## Editing Existing SVG Families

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

## Root Causes to Prevent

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
- Placing multi-digit strings (`16-17`, `10-11`) into 9px radius single-character
  circles, causing text to overflow circle rims.
- Squishing database cylinders into 2D flat pancakes with tiny radii, colliding text
  into top rim ellipses.
- Leaving large empty voids in multi-tier container cards instead of using full-width
  header bands and balanced component cards.

Every new SVG and every update to an existing SVG must explicitly avoid
these problems.

---

## Mandatory Render and Validation Workflow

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

## Final Infographic Review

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

## SVG Infographic Checklist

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
- [ ] Confirmed moving packet dots strictly follow their motion path
      without detachment or scale displacement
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
