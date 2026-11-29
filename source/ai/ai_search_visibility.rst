.. _ai-search-visibility:

AI Search Visibility: GEO and AEO
=================================

Search products may return ranked links, generated summaries, or conversational
answers. **Generative Engine Optimization (GEO)** and **Answer Engine
Optimization (AEO)** are overlapping terms for improving how useful source
material is discovered and represented in answer experiences. The terms do not
describe one shared ranking system, and no content change guarantees a mention
or citation.

.. figure:: assets/ai-search-visibility.svg
   :alt: Useful source content may be crawled and indexed, retrieved by a search or answer system, and then cited or represented in a generated answer; fixed prompt samples measure mentions, citations, and factual accuracy.
   :align: center
   :width: 100%
   :class: topic-infographic

   Source quality supports eligibility; retrieval and answer selection vary by query and platform.

Terms and scope
---------------

The labels are used inconsistently across industry sources. A practical
distinction is:

* **Search engine optimization (SEO)** supports discovery and eligibility in
  search systems through crawlable, useful, well-structured content and sound
  site engineering.
* **Answer Engine Optimization (AEO)** emphasizes content that can support a
  direct answer, including concise explanations and clear evidence.
* **Generative Engine Optimization (GEO)** emphasizes whether generative
  systems discover, cite, summarize, or otherwise represent a source in a
  generated response.

These are useful working descriptions, not separate technical standards. The
original `GEO research paper <https://arxiv.org/abs/2311.09735>`__ evaluates
content visibility strategies in a particular benchmark; its results do not
establish a universal tactic or guarantee visibility across current services.
For Google Search's AI features, the `official optimization guide
<https://developers.google.com/search/docs/fundamentals/ai-optimization-guide>`__
says established SEO practices remain relevant and that pages must be indexed
and eligible to appear with a Search snippet. Other answer systems have their
own retrieval and selection behavior.

Improve source quality
----------------------

Make a page useful and verifiable for the people who need it. These practices
also make its claims easier for retrieval and synthesis systems to interpret:

* **Keep it accessible:** Serve a stable page, allow intended crawlers, use
  descriptive internal links, and check that important content is available as
  text. Confirm indexing with the relevant search provider where possible.
* **Show evidence and ownership:** Attribute expertise, link to primary sources,
  distinguish measured results from opinion, and keep dates or changing facts
  current.
* **Explain one subject clearly:** Use descriptive headings, define important
  terms, state the answer in context, and support it with details, examples, or
  data. Avoid fragmenting a useful explanation into thin pages just to imitate
  snippets.
* **Use structured data when it fits:** Mark up content only with supported,
  accurate schema that reflects what readers see. Structured data can support
  eligible search features; it does not guarantee a generated citation.

Do not treat keyword stuffing, fabricated authority, or a special file or markup
as a reliable shortcut. Follow the current documentation for each platform, and
preserve clear attribution and factual accuracy.

Measure answer visibility
-------------------------

Use a repeatable sample rather than one screenshot or a single prompt:

1. Collect representative questions from the people the site serves. Keep a
   versioned prompt set with expected facts and relevant source pages.
2. Record the service, answer mode, date, region, prompt, and available model or
   search settings. Repeat samples because results may vary across runs.
3. Track whether an answer mentions the organization or topic, links to the
   page, and represents its claims accurately and in context.
4. Compare those observations with indexing data, referral traffic, and user
   outcomes. Investigate missing or incorrect information at the source.

Mention rate and citation rate can be useful local metrics when their
denominators are stated—for example, the share of sampled responses that name
or cite a page. There is no single standardized GEO score. Report the prompt
sample, platform, date range, and answer-quality review alongside any trend.

Related Topics
--------------

* :doc:`Practical AI Workflows <practical_ai_workflows>` covers reusable
  procedures, tool handoffs, and verification.
* :doc:`Production RAG <production_rag/index>` explains retrieval and grounding
  inside systems you build.
* :doc:`AI Engineering Terms <ai_engineering_terms>` links to core AI concepts.
