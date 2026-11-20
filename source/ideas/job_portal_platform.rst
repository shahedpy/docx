.. _job-portal-platform:

Job Portal and Talent Recruitment Platform
==========================================

.. figure:: assets/job-portal-platform-architecture.svg
   :alt: Architectural diagram of a two-sided job portal and talent recruitment platform illustrating faceted job search, candidate profile builder, employer job postings, recruiter ATS pipeline, automated skill matching, and email alerts.
   :align: center
   :width: 100%
   :class: topic-infographic

   A scalable recruitment architecture unifies candidate faceted search, employer job lifecycle management, recruiter ATS pipelines, automated skill matching, and notification digests.

Overview
--------

A Job Portal and Talent Recruitment Platform operates as a high-volume two-sided marketplace
connecting job seekers (candidates) with hiring organizations (employers, staffing agencies,
and executive recruiters). Modern recruitment platforms must balance two divergent user
experiences:

1. **For Job Seekers**: Frictionless job discovery powered by high-speed full-text search,
   granular faceted filtering (by industry, location, workplace type, and salary range),
   structured CV profiles, and one-click "Easy Apply" workflows with transparent application
   status tracking.
2. **For Employers and Recruiters**: Corporate employer branding, job posting lifecycle
   governance, sponsored listing promotions, and a built-in Applicant Tracking System (ATS)
   with Kanban screening pipelines, team interview scorecards, and automated candidate
   communication.

Behind the interface, the platform coordinates complex distributed engineering concerns:
indexing hundreds of thousands of job listings for sub-100ms faceted queries, parsing
unstructured PDF resumes into normalized skill taxonomies, calculating candidate-to-job match
scores, and dispatching millions of personalized job digest emails on scheduled crons.

Core System Architecture
------------------------

A production job portal coordinates six primary functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Candidate Portal & Search**
     - Full-text keyword search, multi-faceted filtering (industry, workplace mode, salary),
       popular search auto-complete, and geographic radius discovery.
     - ``JobPosting``, ``JobCategory``, ``SearchFacet``, ``SavedSearchQuery``
   * - **Candidate CV & Easy Apply**
     - Structured profile builder (experience, education, skills, portfolio), PDF resume
       storage, one-click application submission, and live status tracking.
     - ``CandidateProfile``, ``WorkExperience``, ``ResumeDocument``, ``JobApplication``
   * - **Employer Hub & Postings**
     - Company branding profile, job posting authoring and review lifecycle, sponsored
       tier boosts, and recruiter seat management with role permissions.
     - ``CompanyProfile``, ``RecruiterSeat``, ``JobPostingTier``, ``SponsorshipInvoice``
   * - **Recruiter ATS Pipeline**
     - Visual Kanban candidate stages (Applied, Screening, Interview, Offer, Hired),
       evaluator star ratings, private interview notes, and calendar sync.
     - ``AtsStage``, ``CandidateReview``, ``InterviewSchedule``, ``RejectionReason``
   * - **Matching Engine & Alerts**
     - Match percentage scoring (required vs. preferred skills), automated daily/weekly
       email digests, and instant push notifications for matching vacancies.
     - ``SkillMatchScore``, ``JobAlertSubscription``, ``EmailDigestQueue``
   * - **Search & Persistence Core**
     - Inverted index for fast search queries, asynchronous PDF text extraction workers,
       and relational database with object vault storage.
     - ``FullTextIndex``, ``AsyncWorkerJob``, ``S3ResumeVault``, ``AuditLog``

Faceted Search, Inverted Indexes, and Relevance Ranking
-------------------------------------------------------

The foundation of candidate engagement is high-performance discovery:

- **Inverted Full-Text Indexing**: Standard relational ``LIKE '%keyword%'`` queries fail
  under millions of rows. The search engine builds inverted text indexes (using PostgreSQL
  ``tsvector`` / ``ts_rank`` or dedicated search engines like Elasticsearch/Meilisearch),
  normalizing text with linguistic stemming, stop-word removal, and synonym expansion
  (e.g., matching *Frontend Engineer* with *React Developer*).
- **Faceted Aggregations**: Alongside search results, the engine returns dynamic facet
  counts showing available jobs across dimensions:

  - *Industry*: Technology (420), Finance (180), Healthcare (95), Marketing (64);
  - *Workplace Type*: Remote (310), Hybrid (240), On-site (185);
  - *Experience Level*: Entry Level (90), Mid-Level (350), Senior / Lead (295);
  - *Employment Type*: Full-Time, Contract, Part-Time, Internship.

- **Salary Normalization**: Job postings specify compensation in varied formats (hourly,
  monthly, annual). The search index normalizes all compensation figures into an annualized
  standard range, enabling candidates to filter by minimum desired annual salary.

Candidate Profile, Resume Vault, and Easy Apply
-----------------------------------------------

Reducing friction in the job application flow directly increases candidate conversion:

- **Structured Profiles vs. PDF Resumes**: Candidates maintain a structured profile
  capturing chronological employment history, degrees, certifications, and verified
  technical skills. They can also upload raw PDF/DOCX resumes stored securely in an
  S3-compatible object vault.
- **Asynchronous Resume Parsing**: When a resume is uploaded, background worker queues
  (Celery / BullMQ) extract raw text, identify key headings, and extract skill keywords
  mapped against a standardized global skills taxonomy.
- **One-Click "Easy Apply" Workflow**: When a candidate clicks *Easy Apply*, the backend
  creates an immutable snapshot of their current profile and selected resume version.
  This ensures that future edits to the candidate's general profile do not alter the
  historical record of what was submitted to the employer.
- **Transparent Status Tracking**: Candidates monitor their application through a dedicated
  dashboard displaying real-time state changes (*Submitted* &rarr; *Viewed by Employer* &rarr;
  *Shortlisted* &rarr; *Interview Scheduled*).

Employer Hub, Job Sponsorship, and Recruiter ATS Pipeline
---------------------------------------------------------

Employers manage candidate review through a specialized Applicant Tracking System (ATS):

- **Job Posting State Machine**:

  1. ``DRAFT``: Recruiter is authoring job description, requirements, and salary range.
  2. ``PENDING_REVIEW``: Automated fraud/spam check validating employer domain email.
  3. ``ACTIVE``: Publicly listed and searchable for a standard 30-day window.
  4. ``EXPIRED``: Automatically removed from search index when 30-day window elapses.
  5. ``ARCHIVED`` / ``FILLED``: Position closed by recruiter after successful hire.

- **Recruiter ATS Kanban Pipeline**: Recruiters review applicants in a drag-and-drop
  Kanban board organized into customizable hiring stages:

  .. code-block:: text

     [Applied (45)] ──> [Screening (12)] ──> [Interview (4)] ──> [Offer (1)] ──> [Hired]
                                │
                                └───> [Rejected (With Feedback Email)]

- **Collaborative Candidate Scorecards**: Multiple team interviewers submit independent
  evaluations (1 to 5 stars), culture fit assessments, and private technical feedback
  before a consolidated hiring decision is made.
- **Blind Resume Screening Mode**: To support fair hiring and mitigate unconscious bias,
  the ATS provides a blind screening toggle that masks candidate names, photos, gender
  indicators, and graduation years during initial resume review.

Skill Match Score and Automated Notification Digests
----------------------------------------------------

The platform continuously bridges candidate qualifications with active employer criteria:

- **Weighted Skill Overlap Scoring**: The matching engine evaluates a candidate's profile
  against a job posting's skill matrix:

  .. code-block:: text

     Match Score = (Required Skills Matched * 0.7) + (Preferred Skills Matched * 0.3)

  Candidates receive visual match badges (e.g., *85% Match - Missing: GraphQL, Docker*),
  encouraging them to upskill or highlight relevant coursework.
- **Scheduled Email Alerts and Daily Digests**: Candidates save customized search filters
  (e.g., *"Senior Python Developer in New York or Remote"*). Nightly batch cron workers
  query the search index for new jobs matching the saved criteria published within the
  last 24 hours, compiling and dispatching personalized HTML digest emails.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the job portal domain:

.. code-block:: sql

   -- Companies and Verified Employer Profiles
   CREATE TABLE companies (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL UNIQUE,
       slug VARCHAR(180) NOT NULL UNIQUE,
       website_url TEXT,
       logo_url TEXT,
       industry VARCHAR(100) NOT NULL,
       company_size VARCHAR(50), -- e.g., 50-200 employees
       headquarters_city VARCHAR(100),
       description TEXT,
       is_verified BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Job Categories and Skills Taxonomy
   CREATE TABLE job_categories (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Software Development, Marketing
       slug VARCHAR(120) NOT NULL UNIQUE,
       display_order INT NOT NULL DEFAULT 0
   );

   CREATE TABLE skills (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Python, PostgreSQL, Docker
       category_id UUID REFERENCES job_categories(id)
   );

   -- Job Postings and Sponsorship
   CREATE TABLE job_postings (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_id UUID NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
       category_id UUID NOT NULL REFERENCES job_categories(id),
       title VARCHAR(150) NOT NULL,
       slug VARCHAR(200) NOT NULL UNIQUE,
       workplace_type VARCHAR(20) NOT NULL CHECK (workplace_type IN ('REMOTE', 'HYBRID', 'ON_SITE')),
       employment_type VARCHAR(30) NOT NULL CHECK (employment_type IN ('FULL_TIME', 'PART_TIME', 'CONTRACT', 'INTERNSHIP')),
       location_city VARCHAR(100),
       location_country VARCHAR(100),
       min_salary_annual NUMERIC(12, 2),
       max_salary_annual NUMERIC(12, 2),
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       description TEXT NOT NULL,
       requirements TEXT NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('DRAFT', 'ACTIVE', 'EXPIRED', 'FILLED')),
       is_featured BOOLEAN NOT NULL DEFAULT FALSE,
       published_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       expires_at TIMESTAMPTZ NOT NULL DEFAULT (CURRENT_TIMESTAMP + INTERVAL '30 days'),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE job_posting_skills (
       job_id UUID NOT NULL REFERENCES job_postings(id) ON DELETE CASCADE,
       skill_id UUID NOT NULL REFERENCES skills(id) ON DELETE CASCADE,
       is_mandatory BOOLEAN NOT NULL DEFAULT TRUE,
       PRIMARY KEY (job_id, skill_id)
   );

   -- Candidate Profiles and Resumes
   CREATE TABLE candidate_profiles (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL UNIQUE REFERENCES auth_users(id) ON DELETE CASCADE,
       headline VARCHAR(150),
       summary TEXT,
       city VARCHAR(100),
       country VARCHAR(100),
       desired_salary_annual NUMERIC(12, 2),
       is_open_to_work BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE candidate_resumes (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       candidate_id UUID NOT NULL REFERENCES candidate_profiles(id) ON DELETE CASCADE,
       file_name VARCHAR(255) NOT NULL,
       s3_storage_url TEXT NOT NULL,
       is_primary BOOLEAN NOT NULL DEFAULT FALSE,
       uploaded_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE candidate_skills (
       candidate_id UUID NOT NULL REFERENCES candidate_profiles(id) ON DELETE CASCADE,
       skill_id UUID NOT NULL REFERENCES skills(id) ON DELETE CASCADE,
       years_experience INT DEFAULT 1,
       PRIMARY KEY (candidate_id, skill_id)
   );

   -- Job Applications and Recruiter ATS Pipeline
   CREATE TABLE job_applications (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       job_id UUID NOT NULL REFERENCES job_postings(id) ON DELETE CASCADE,
       candidate_id UUID NOT NULL REFERENCES candidate_profiles(id) ON DELETE CASCADE,
       resume_id UUID NOT NULL REFERENCES candidate_resumes(id),
       cover_note TEXT,
       ats_stage VARCHAR(30) NOT NULL DEFAULT 'APPLIED'
           CHECK (ats_stage IN ('APPLIED', 'SCREENING', 'INTERVIEW', 'OFFER', 'HIRED', 'REJECTED')),
       match_percentage INT NOT NULL DEFAULT 0,
       rejection_reason TEXT,
       applied_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_candidate_job UNIQUE (job_id, candidate_id)
   );

   CREATE TABLE application_evaluations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       application_id UUID NOT NULL REFERENCES job_applications(id) ON DELETE CASCADE,
       recruiter_user_id UUID NOT NULL REFERENCES auth_users(id),
       score_stars INT NOT NULL CHECK (score_stars BETWEEN 1 AND 5),
       private_feedback TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Candidate Saved Search Alerts
   CREATE TABLE saved_job_alerts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       candidate_id UUID NOT NULL REFERENCES candidate_profiles(id) ON DELETE CASCADE,
       search_query VARCHAR(200),
       category_id UUID REFERENCES job_categories(id),
       location VARCHAR(100),
       workplace_type VARCHAR(20),
       frequency VARCHAR(20) NOT NULL DEFAULT 'DAILY' CHECK (frequency IN ('INSTANT', 'DAILY', 'WEEKLY')),
       last_sent_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A job portal backend exposes the following primary endpoints:

.. list-table:: Primary Job Portal REST Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/jobs``
     - Faceted search query supporting keyword, category, location, and salary filters.
   * - ``GET``
     - ``/api/v1/jobs/{id}``
     - Retrieve job details, company profile, and required skills checklist.
   * - ``POST``
     - ``/api/v1/jobs/{id}/apply``
     - Candidate submits one-click application with selected resume snapshot.
   * - ``POST``
     - ``/api/v1/employer/jobs``
     - Recruiter drafts and publishes a new job opening.
   * - ``GET``
     - ``/api/v1/employer/jobs/{id}/applications``
     - Retrieve ATS Kanban pipeline list with candidate match scores.
   * - ``PATCH``
     - ``/api/v1/employer/applications/{id}/stage``
     - Move applicant to a new ATS stage (e.g., Screening &rarr; Interview).
   * - ``POST``
     - ``/api/v1/employer/applications/{id}/evaluate``
     - Submit recruiter 5-star evaluation and private internal notes.
   * - ``POST``
     - ``/api/v1/candidates/alerts``
     - Create a saved search subscription for automated job alert digests.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Job Postings, Faceted Search, and Application Intake
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Company profiles and employer job authoring with category assignments.
2. Inverted index search engine supporting keyword, category, and location filtering.
3. Candidate account registration, structured profile builder, and PDF resume upload.
4. Basic application submission and candidate dashboard tracking applied roles.
5. Automated prevention of duplicate applications for the same opening.

Stage 2: Recruiter ATS Kanban, Resume Screening, and Evaluations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Interactive drag-and-drop ATS Kanban board for hiring teams.
2. Recruiter evaluation scorecards with 5-star ratings and private notes.
3. Blind screening toggle masking identifying candidate demographic information.
4. Interview scheduling coordinator with automated candidate calendar notifications.
5. Batch rejection email dispatcher with customizable feedback templates.

Stage 3: Automated Skill Matcher, Search Aggregations, and Alert Crons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Skills taxonomy normalization and automated candidate-to-job match scoring.
2. Dynamic faceted search aggregations displaying real-time job counts by filter.
3. Candidate saved search alert subscriptions (daily/weekly frequency).
4. Asynchronous batch cron workers compiling and dispatching personalized job digests.
5. Employer sponsorship checkout for pinned featured listings and corporate recruiter seats.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a job portal implementation, verify these mission-critical operational behaviors:

1. **Duplicate Application Prevention**:
   Simulate a candidate clicking the *Submit Application* button multiple times in rapid
   succession. The database uniqueness constraint (``uq_candidate_job``) must guarantee
   that only one application record is inserted, returning an idempotent response.
2. **Expired Job Application Guard**:
   Verify that an application cannot be submitted to a job posting whose ``expires_at``
   timestamp has passed or whose status is set to ``EXPIRED``. The API must reject the
   submission with ``410 Gone`` or ``400 Bad Request``.
3. **Stale Search Index Synchronization**:
   Ensure that when an employer archives a job posting or toggles it to expired, the
   search index immediately de-indexes the record or filters it out, preventing dead
   links from appearing in candidate search results.
4. **Anti-Scraping Rate Limits on Candidate Resumes**:
   Audit the resume download endpoint (``GET /api/v1/employer/resumes/{id}``). Confirm that
   unverified accounts or rapid automated crawlers are intercepted by IP and token-bucket
   rate limiters to protect candidate contact information from bulk scraping.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`freelance_marketplace_portal`: Escrow contracts, proposals, and freelance talent.
- :doc:`project_management_system`: Project delivery boards, timesheets, and resource allocation.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency, and status codes.
- :doc:`../devops/security`: Role-based access control, rate limiting, and data privacy.
- :doc:`../software_testing/api_testing/index`: Functional and contract test suites for recruitment APIs.

