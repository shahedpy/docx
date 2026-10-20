HTML
======

**HTML** stands for **HyperText Markup Language**. It uses elements to describe
the structure and meaning of web content.

.. figure:: assets/html-topic-map.svg
   :alt: The html root branches to head and body. Head contains metadata and linked resources. Body
         contains a nested browser layout with header, navigation, main/section/article, and footer.
         Interactive content such as forms, tables, links, and media belongs in the appropriate
         region.
   :align: center
   :width: 100%
   :class: topic-infographic

   Document structure is a hierarchy; semantic regions live inside body.

Start with a document
---------------------

An HTML document has a head for metadata and a body for content. Use semantic
elements to describe the role of each region instead of choosing elements
only for their default appearance:

.. code-block:: html

   <!doctype html>
   <html lang="en">
     <head>
       <meta charset="utf-8">
       <title>Orders</title>
     </head>
     <body>
       <header><h1>Orders</h1></header>
       <main>
         <p>Review recent orders.</p>
         <a href="/orders/new">Create an order</a>
       </main>
     </body>
   </html>

The ``lang`` attribute identifies the document language. The link's ``href``
identifies its destination. Use a real ``button`` for an action and a labeled
form control for input. After the structure is clear, continue with
:doc:`CSS <css>` for presentation and :doc:`JavaScript <javascript>` for
behavior. The element lists below are a reference rather than a required
memorization sequence.

Document Structure
-------------------

* ``<!DOCTYPE>`` - Document type declaration
* ``<html>`` - Root element
* ``<head>`` - Document head
* ``<body>`` - Document body
* ``<title>`` - Page title
* ``<meta>`` - Metadata

Text Formatting
----------------

* ``<h1>`` to ``<h6>`` - Headings
* ``<p>`` - Paragraph
* ``<b>`` - Bold text
* ``<strong>`` - Strong emphasis
* ``<i>`` - Italic text
* ``<em>`` - Emphasized text
* ``<mark>`` - Marked/highlighted text
* ``<small>`` - Small text
* ``<del>`` - Deleted text
* ``<ins>`` - Inserted text
* ``<sub>`` - Subscript
* ``<sup>`` - Superscript
* ``<s>`` - Strikethrough text

Links and Navigation
---------------------

* ``<a>`` - Hyperlink
* ``<nav>`` - Navigation section
* ``<link>`` - Link to external resources

Lists
------

* ``<ul>`` - Unordered list
* ``<ol>`` - Ordered list
* ``<li>`` - List item
* ``<dl>`` - Definition list
* ``<dt>`` - Definition term
* ``<dd>`` - Definition description

Sections and Layout
--------------------

* ``<div>`` - Generic container
* ``<section>`` - Thematic section
* ``<article>`` - Independent content
* ``<aside>`` - Sidebar content
* ``<header>`` - Header section
* ``<footer>`` - Footer section
* ``<main>`` - Main content
* ``<hr>`` - Horizontal rule

Tables
-------

* ``<table>`` - Table container
* ``<thead>`` - Table header
* ``<tbody>`` - Table body
* ``<tfoot>`` - Table footer
* ``<tr>`` - Table row
* ``<th>`` - Table header cell
* ``<td>`` - Table data cell
* ``<caption>`` - Table caption
* ``<col>`` - Column properties
* ``<colgroup>`` - Column group

Forms
------

* ``<form>`` - Form container
* ``<fieldset>`` - Form field group
* ``<legend>`` - Fieldset legend
* ``<label>`` - Form label
* ``<input>`` - Input field
* ``<textarea>`` - Multi-line text input
* ``<select>`` - Dropdown list
* ``<option>`` - Dropdown option
* ``<optgroup>`` - Option group
* ``<button>`` - Button element
* ``<datalist>`` - Data list

Media
------

* ``<img>`` - Image
* ``<picture>`` - Responsive image container
* ``<source>`` - Media source
* ``<audio>`` - Audio content
* ``<video>`` - Video content
* ``<canvas>`` - Graphics container
* ``<svg>`` - Scalable vector graphics
* ``<embed>`` - Embedded content
* ``<object>`` - Embedded object
* ``<iframe>`` - Inline frame

Text Content
-------------

* ``<blockquote>`` - Block quotation
* ``<q>`` - Inline quotation
* ``<cite>`` - Citation
* ``<code>`` - Code snippet
* ``<pre>`` - Preformatted text
* ``<kbd>`` - Keyboard input
* ``<samp>`` - Sample output
* ``<var>`` - Variable
* ``<abbr>`` - Abbreviation
* ``<address>`` - Contact address
* ``<dfn>`` - Definition
* ``<time>`` - Date/time
* ``<data>`` - Machine-readable data

Interactive Elements
---------------------

* ``<details>`` - Disclosure widget
* ``<summary>`` - Summary for details element
* ``<dialog>`` - Dialog box
* ``<menu>`` - Menu list

Scripting
----------

* ``<script>`` - JavaScript code
* ``<noscript>`` - Fallback for disabled scripts
* ``<template>`` - Template for dynamic content

.. _deprecated-tags:

Obsolete Elements
-----------------

* ``<param>`` - Obsolete object parameters
* ``<acronym>`` - Deprecated, use ``<abbr>`` instead
* ``<applet>`` - Deprecated, use ``<object>`` or ``<embed>`` instead
* ``<basefont>`` - Deprecated
* ``<big>`` - Deprecated, use CSS instead
* ``<center>`` - Deprecated, use CSS instead
* ``<dir>`` - Deprecated, use ``<ul>`` instead
* ``<font>`` - Deprecated, use CSS instead
* ``<frame>`` - Deprecated
* ``<frameset>`` - Deprecated
* ``<noframes>`` - Deprecated
* ``<strike>`` - Deprecated, use ``<del>`` or CSS instead
* ``<tt>`` - Deprecated, use CSS instead

Additional Standard Elements
----------------------------

* ``<bdi>`` - Bidirectional isolation
* ``<bdo>`` - Bidirectional override
* ``<rp>`` - Ruby parenthesis
* ``<rt>`` - Ruby text
* ``<ruby>`` - Ruby annotation
* ``<base>`` - Base URL
* ``<br>`` - Line break
* ``<figure>`` - Figure with optional caption
* ``<figcaption>`` - Figure caption
* ``<meter>`` - Scalar gauge
* ``<progress>`` - Progress indicator
* ``<output>`` - Output of a calculation
* ``<u>`` - Non-textual annotation; avoid making it look like a hyperlink
* ``<wbr>`` - Word break opportunity

See the `HTML Living Standard element index
<https://html.spec.whatwg.org/multipage/indices.html#elements-3>`__ for status and semantics.
