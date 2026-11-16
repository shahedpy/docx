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
* Version control and workflows:
  :doc:`Git and Version Control <../git/index>`
* DevOps tools and infrastructure:
  :doc:`DevOps Tools <../devops/tools>`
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

Adopting Developer Tools
------------------------

.. figure:: assets/developer-tools-topic-map.svg
   :alt: A command-line tool trial begins with a repeated problem and platform fit. A sandboxed
         representative input, scoped permissions, and reproducible configuration produce an output
         to check. Verified tools become documented workflow steps; unsuitable tools are discarded.
   :align: center
   :width: 100%
   :class: topic-infographic

   Try one representative task before making a tool part of the workflow.

Before making a new tool part of regular development or team operations, run a
small trial with a representative input, scoped permissions, and reproducible
settings. Keep the command, configuration, and verification steps together for
tools worth retaining, and discard tools that do not solve a recurring problem.

Canonical tool guides across the documentation:

* :doc:`Git and Version Control <../git/index>`:
  Branching strategies, repository workflows, and command reference.
* :doc:`DevOps Tools <../devops/tools>`:
  Terminal multiplexing (``tmux``), containerization, orchestration, and infrastructure utilities.
* :doc:`Web Utilities and Productivity Tools <utilities>`:
  Code conversion, cron expressions, formatters, and browser-based developer utilities.
* :doc:`Development Resources <development>`:
  Public documentation, libraries, frameworks, and language references.
* :doc:`Software Testing and Quality Assurance <../software_testing/index>`:
  Browser debugging, test automation, and performance measurement tools.

.. _websites-that-will-level-up-your-ui-design:

UI Design Resources
-------------------

Curated UI design kits, inspiration galleries, component libraries, CSS animations, and layout
references have moved to their canonical home in
:doc:`Frontend Design and Practice Resources <../frontend/resources>`.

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
