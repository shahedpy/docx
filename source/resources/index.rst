Tools & Resources
=================

.. figure:: assets/tools-resources-topic-map.svg
   :alt: A browser directory lists development, learning, AI, utilities, and public data as distinct
         destinations. An evaluation sheet checks need, maintenance, licensing, privacy, quality,
         and fit before a small trial. Useful resources stay in one canonical category; unsuitable
         ones are discarded.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep a small set of vetted resources organized by the work they support.

This section is the canonical directory for public development resources,
learning references, AI tools, web utilities, and public datasets. The
frontend section keeps the related design and practice directory; see
:doc:`Frontend Design and Practice Resources <../frontend/resources>`.

.. toctree::
   :maxdepth: 1
   :caption: Resource Directories

   development
   learning
   utilities
   public_data
   linkedin_profile_optimization

Coding Websites
---------------

- `QuickRef <https://quickref.me/>`__  -A quick reference for various programming languages and tools.
- `Gaozih Git <https://git.gaozih.com/>`__ - A personal Git repository hosting various projects and resources.
- `Learn Anything <https://learn-anything.xyz/>`__ - A platform for learning various topics through curated resources and guides.
- `Learn X in Y Minutes <https://learnxinyminutes.com/>`__ - A collection of concise programming language tutorials.
- `DevHints <https://devhints.io/>`__ - A collection of cheat sheets for various programming languages and tools.
- `StackShare <https://stackshare.io/>`__ - A platform for discovering and sharing software tools and services used by companies.
- `OverAPI <https://overapi.com/>`__ - A comprehensive collection of cheat sheets for various programming languages and tools.
- `Tech Interview Handbook <https://www.techinterviewhandbook.org/>`__ - A resource for preparing for technical interviews with coding problems and solutions.
- `DevDocs <https://devdocs.io/>`__ - An extensive collection of API documentation for various programming languages and frameworks.
- `Public APIs <https://publicapis.io/>`__ - A directory of free and open APIs for various purposes.
- `SitePoint <https://www.sitepoint.com/>`__ - A resource for web developers with articles, tutorials, and courses on various web technologies.
- `Web.dev <https://web.dev/>`__ - A resource for learning about modern web development practices and tools.
- `30 Seconds of Code <https://www.30secondsofcode.org/>`__ - A collection of short code snippets for various programming languages and tools.
- For frontend projects, layout challenges, JavaScript exercises, and guided
  curricula, see :ref:`Frontend Practice Platforms <frontend-practice-platforms>`.

.. _websites-that-will-level-up-your-ui-design:

UI Design Resources
-------------------

- `Craftwork <https://craftwork.design/>`__ **Craftwork** - A collection of high-quality design resources, including UI kits, icons, and illustrations.
- `Landing Love <https://www.landing.love/>`__ **Landing Love** - A showcase of beautifully designed landing pages for inspiration.
- `SaaSpo <https://saaspo.com/>`__ **SaaSpo** - A collection of SaaS product design inspiration and resources.
- `Navbar Gallery <https://www.navbar.gallery/>`__ **Navbar Gallery** - A gallery of creative and unique navigation bar designs for web applications.
- `CTA Gallery <https://www.cta.gallery/>`__ **CTA Gallery** - A collection of well-designed call-to-action (CTA) buttons and elements for web design inspiration.

Underrated Websites
-------------------

- `Staying Fun <https://staying.fun/en>`__
- `IT Tools <https://it-tools.tech/>`__
- `Free for Dev <https://free-for.dev/>`__
- `Git Diagram <https://gitdiagram.com/>`__
- `Uiverse <https://uiverse.io/>`__
- `Goal Kicker <https://goalkicker.com/>`__
- `Easing Wizard <https://easingwizard.com/>`__
- `CSS Loaders <https://css-loaders.com/>`__
- `Smol CSS <https://smolcss.dev/>`__
- `HTML Rev <https://htmlrev.com/>`__
- `Lamp <https://kamran.fyi/lamp>`__

Underrated GitHub Repos for Developers
--------------------------------------

- Coolify: Self-hosted PaaS, like Railway/Vercel.
- Papercups: Open-source customer support platform.
- Trigger.dev: Dev-first workflow automation for developers.
- Hoppscotch: Open-source API development suite.
- PocketBase: Open-source backend for web and mobile apps.
- n8n: Open-source workflow automation tool for everyone.
- S3 Browser: GUI tool for Amazon S3.

Hidden Developer Websites
-------------------------

- `Ray.so <https://ray.so/>`__ - Create beautiful images of your code snippets for sharing on social media or documentation.
- `Whimsical <https://whimsical.com/>`__ - A collaborative platform for creating diagrams, flowcharts, and wireframes.
- `Hoppscotch <https://hoppscotch.io/>`__ - An open-source API development suite.
- `Mockaroo <https://www.mockaroo.com/>`__ - Generate realistic test data for your applications.
- `Diffchecker <https://www.diffchecker.com/>`__ - Compare text and find differences between files.

.. _developer-hosting-platforms:

Hosting Platforms for Developer Projects
----------------------------------------

Choose a platform based on the artifact you need to deploy. Static sites can
run on static hosting; applications that require server-side code need a
functions runtime or an application service. No-cost plans have different
usage limits and eligibility rules, so check the linked terms before relying
on them for production or commercial workloads.

- `Vercel <https://vercel.com/>`__: A strong fit for Next.js and other frontend
  framework projects, with Git-based builds and preview deployments. Its free
  Hobby plan is for personal, non-commercial use; deployments can pause when
  included usage limits are reached. See the `Hobby plan details
  <https://vercel.com/docs/plans/hobby>`__ and `Git deployment guide
  <https://vercel.com/docs/git>`__.
- `Netlify <https://www.netlify.com/>`__: Hosts static sites and frontend apps
  with Git-based deployments, deploy previews, custom domains, and SSL. The
  current Free plan includes 300 credits per month with a hard limit; projects
  pause when the allowance is exhausted. See `credit-based plan details
  <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/>`__.
- `Cloudflare Pages <https://developers.cloudflare.com/pages/>`__: Serves
  static sites from Cloudflare's network. Pages Functions can add server-side
  routes using the Workers runtime. Review the current `Pages limits
  <https://developers.cloudflare.com/pages/platform/limits/>`__ and
  `Functions documentation
  <https://developers.cloudflare.com/pages/functions/>`__ before choosing
  it for a dynamic application.
- `Render <https://render.com/>`__: Can host static sites and web services
  such as APIs. Free web services spin down after 15 minutes without traffic,
  take about a minute to start again, and have an ephemeral filesystem. Render
  recommends free instances for testing and hobby projects, not production.
  See the `free instance limitations <https://render.com/docs/free>`__.
- `GitHub Pages <https://pages.github.com/>`__: Publishes static websites from
  a GitHub repository, making it suitable for documentation and portfolios.
  On GitHub Free, Pages is available from public repositories; it does not run
  an application backend and is not intended for online businesses, e-commerce,
  or SaaS. See the `GitHub Pages limits and terms
  <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>`__.

Other hosting and application platforms include Fly.io, Google Cloud, Koyeb,
AwardSpace, Heroku, Freehostia, Surge, InfinityFree, GoogieHost, and Firebase.
Their products and pricing models differ; check each provider's current
pricing and service limits before choosing one.
