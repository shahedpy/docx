Tools & Resources
=================

.. figure:: assets/tools-resources-topic-map.svg
   :alt: A developer resource directory groups references by task, including frontend design, APIs,
         open-source collaboration, AI, testing, learning, deployment, and utilities. An evaluation
         sheet checks the need, maintenance, license, privacy, quality, and fit before a small trial.
   :align: center
   :width: 100%
   :class: topic-infographic

   Find resources by task, then check their fit before adopting them.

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

Developer Websites by Task
--------------------------

Use these canonical directories to find the sites from this collection without
maintaining a second copy of each resource.

* Frontend tools, CSS design, and UI references:
  :doc:`Frontend Design and Practice Resources <../frontend/resources>`
* API clients and catalogs:
  :doc:`API Fundamentals and Integration <../backend/api>`
* Backend service choices:
  :doc:`Backend Shipping Checklist <../backend/shipping_checklist>`
* Open-source hosting, project discovery, and contribution:
  :doc:`GitHub and Open-Source Workflows <../git/github>`
* AI research and coding assistants:
  :doc:`AI Resources <../ai/resources>`
* Test automation, browser debugging, and performance checks:
  :doc:`Software Testing and Quality Assurance <../software_testing/index>`
* Courses, roadmaps, and practice:
  :doc:`Learning and Career Resources <learning>`
* Application and static-site hosting:
  :ref:`developer-hosting-platforms`
* General development references:
  :doc:`Development Resources <development>`
* Browser-based utilities and productivity tools:
  :doc:`Web Utilities and Productivity Tools <utilities>`
* Public datasets and geospatial data:
  :doc:`Public Data Resources <public_data>`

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
- For API catalogs, clients, and test services, see
  :doc:`API Fundamentals and Integration <../backend/api>`.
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
- For curated SaaS landing page and section references, see
  :ref:`Website and Product UI References <website-design-inspiration-galleries>`
  in the frontend design resources.
- `Navbar Gallery <https://www.navbar.gallery/>`__ **Navbar Gallery** - A gallery of creative and unique navigation bar designs for web applications.
- `CTA Gallery <https://www.cta.gallery/>`__ **CTA Gallery** - A collection of well-designed call-to-action (CTA) buttons and elements for web design inspiration.

Underrated Websites
-------------------

- `Staying Fun <https://staying.fun/en>`__
- `IT Tools <https://it-tools.tech/>`__
- `Free for Dev <https://free-for.dev/>`__
- `Git Diagram <https://gitdiagram.com/>`__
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
- PocketBase: Open-source backend for web and mobile apps.
- n8n: Open-source workflow automation tool for everyone.
- S3 Browser: GUI tool for Amazon S3.

Hidden Developer Websites
-------------------------

- `Ray.so <https://ray.so/>`__ - Create beautiful images of your code snippets for sharing on social media or documentation.
- `Whimsical <https://whimsical.com/>`__ - A collaborative platform for creating diagrams, flowcharts, and wireframes.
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

Other application platforms include `Railway <https://railway.com/>`__,
`Fly.io <https://fly.io/>`__, and `DigitalOcean
<https://www.digitalocean.com/>`__. `Docker Hub
<https://hub.docker.com/>`__ hosts container images, while `Namecheap
<https://www.namecheap.com/>`__ provides domain registration and related
services. Compare current product limits and pricing before choosing a
provider.

Other hosting providers include Google Cloud, Koyeb, AwardSpace, Heroku,
Freehostia, Surge, InfinityFree, and GoogieHost.
