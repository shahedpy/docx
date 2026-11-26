.. _ai-data-versioning:

=================================
Data Versioning for AI Systems
=================================

In traditional software engineering, source code alone determines system behavior. In AI
and machine learning systems, behavior is determined by the coupled state of **code**,
**training data**, **configuration**, **evaluation sets**, and **model artifacts**.
Tracking only source code in Git leaves datasets and weights unrecorded, making past
evaluation scores impossible to reproduce or audit.

.. figure:: assets/ai-data-versioning-coupled-pillars.svg
   :alt: Diagram showing how reproducible AI systems couple five artifacts—Code, Data, Config, Eval Set, and Model—into versioned snapshots over time, paired with a five-step versioning loop.
   :align: center
   :width: 100%
   :class: topic-infographic

   Reproducible AI systems require coupling code, data, configuration, evaluation sets, and model artifacts at every release.

Overview
--------

A result is reproducible only when every input that produced it can be restored to the
exact same point in time. Data Version Control (**DVC**) solves this by pairing Git with
content-addressed remote storage:

* **Git tracks lightweight metadata:** Source code, ``params.yaml``, ``dvc.yaml``,
  ``dvc.lock``, and tiny ``.dvc`` pointer files live in Git.
* **DVC tracks large binary bytes:** Raw corpora, cleaned datasets, evaluation sets,
  vector indices, and model weights live in S3, GCS, Azure Blob, SSH, or shared local
  storage, indexed by MD5 content hashes.

Why Git Alone Breaks for Data
-----------------------------

Git was engineered for line-based text diffs. Binary datasets, Parquet files, PDFs,
and model checkpoints violate every assumption Git makes:

* **Full Binary Copies:** Git stores a complete copy of a binary file on every change.
  A 2 GB dataset edited five times adds 10 GB to repository history that every teammate
  must clone forever.
* **Hard Host Limits:** Platforms such as GitHub reject pushes containing files over
  100 MB outright.
* **Permanent History Bloat:** Deleting a large file in a later commit does not shrink
  the repository; the blob remains in Git history unless history is rewritten.
* **Unreadable Diffs:** Running ``git diff`` on a Parquet file, archive, or model
  checkpoint provides no meaningful insight into what changed.

Common Failure Scenarios Without Data Versioning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When datasets and evaluation sets mutate outside version control, engineering teams
routinely hit five recurring failure modes:

.. list-table:: Failure modes when data is untracked
   :header-rows: 1
   :widths: 22 78

   * - Failure Mode
     - Root Cause and Operational Impact
   * - **Unexplained Score Drops**
     - Evaluation recall drops (for example, from 0.91 to 0.84) with zero code changes
       because rows were appended to a training CSV weeks earlier without a record.
   * - **Unreproducible Benchmarks**
     - The evaluation set was edited after a report was published, rendering the reported
       metric both unreproducible and unfalsifiable.
   * - **Ambiguous Model Artifacts**
     - Directories accumulate files such as ``model_final.pkl``, ``model_final_v2.pkl``,
       and ``model_final_USE_THIS.pkl`` with no link to any Git commit or dataset hash.
   * - **Incomplete Rollbacks**
     - ``git revert`` restores the old code, but the code crashes or misbehaves because
       the dataset it was written against cannot be restored.
   * - **Environment Drift ("Works for Me")**
     - Two engineers run the exact same script on different local data snapshots and
       observe different results, even though both runs are technically valid for their
       respective inputs.

Pointer Architecture and Content-Addressed Storage
--------------------------------------------------

Instead of committing large files into Git, DVC replaces them in the Git tree with a
tiny YAML pointer file (around 130 bytes) containing the file's MD5 hash and byte size.
Git versions the pointer; DVC stores and fetches the actual bytes from a local cache
and remote object store.

.. figure:: assets/ai-dvc-pointer-architecture.svg
   :alt: Comparison of storing raw datasets in Git versus using DVC pointer files. Without DVC, Git history bloats with binary copies; with DVC, Git tracks a 130-byte MD5 pointer while DVC stores deduplicated data in local cache and remote object storage.
   :align: center
   :width: 100%
   :class: topic-infographic

   DVC keeps Git fast by storing 130-byte MD5 pointers in Git and deduplicated binary payloads in remote storage.

Inside a ``.dvc`` Pointer File
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When DVC tracks ``data/training_set.csv``, it generates ``data/training_set.csv.dvc``
and automatically adds ``data/training_set.csv`` to ``data/.gitignore``:

.. code-block:: yaml

   # data/training_set.csv.dvc (committed to Git)
   outs:
     - md5: a3f91e2b8c4d5e6f7890abcdef123456
       size: 838860800
       path: training_set.csv

Initialising DVC and Versioning a Dataset
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Run these five steps inside an existing Git repository:

.. code-block:: bash

   # 1. Initialise DVC metadata directory (.dvc/)
   dvc init
   git commit -m "chore: initialise DVC"

   # 2. Configure default remote storage where dataset bytes will live
   dvc remote add -d storage s3://my-bucket/dvc-store
   git add .dvc/config
   git commit -m "chore: configure dvc remote"

   # 3. Track a dataset (creates .dvc pointer and updates .gitignore)
   dvc add data/training_set.csv

   # 4. Commit the pointer and ignore rule to Git (never the raw CSV)
   git add data/training_set.csv.dvc data/.gitignore
   git commit -m "data: add training set v1"

   # 5. Upload the actual dataset bytes to remote storage
   dvc push

Synchronizing Code and Data Checkouts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Moving between branches or historical tags requires moving both Git pointers and DVC
data files:

* ``git checkout <ref>`` moves source code, configuration, and ``.dvc`` pointers to
  that commit.
* ``dvc checkout`` swaps the working-tree data files to match those ``.dvc`` pointers.

Forgetting ``dvc checkout`` silently runs old code against today's data. To eliminate
this mistake, install DVC's Git hooks once per clone so ``dvc checkout`` runs
automatically after every ``git checkout``:

.. code-block:: bash

   # Install Git post-checkout hooks once
   dvc install

   # Reproduce an exact historical state manually
   git checkout v1.2
   dvc checkout
   python train.py

   # Return to main
   git checkout main && dvc checkout

   # Inspect data changes between commits or check working-tree sync
   dvc diff HEAD~10 HEAD
   dvc data status

DVC vs. Git LFS
---------------

Both DVC and Git LFS keep large files out of Git history, but they target different
engineering workflows:

.. list-table:: Comparison of Git LFS and DVC
   :header-rows: 1
   :widths: 16 42 42

   * - Aspect
     - Git LFS
     - DVC
   * - **Storage Backend**
     - LFS server, typically coupled to your Git host
     - Any backend: S3, GCS, Azure, SSH, NFS, or local disk
   * - **Quotas and Cost**
     - Subject to Git host bandwidth and storage limits
     - Your own object storage bucket and lifecycle rules
   * - **Pipelines**
     - None
     - Built in via ``dvc.yaml`` DAGs
   * - **Experiments**
     - None
     - Built in via ``dvc exp``
   * - **Metrics & Plots**
     - None
     - Built in with diffing and visualization
   * - **Setup Overhead**
     - Minimal
     - Moderate
   * - **Best Fit**
     - A few static binary assets (fonts, images, installers) that rarely change
     - Datasets, RAG corpora, model weights, and reproducible ML/AI pipelines

Declarative Pipelines and Incremental Execution
-----------------------------------------------

Tracking raw files is only the first layer. For full end-to-end reproducibility, define
processing stages in ``dvc.yaml`` and tunable knobs in ``params.yaml``. DVC builds a
Directed Acyclic Graph (DAG) of dependencies and reruns only the stages whose inputs,
code, or parameters changed.

.. figure:: assets/ai-dvc-pipeline-dag.svg
   :alt: Diagram of a four-stage DVC pipeline (ingest, chunk, embed, evaluate) defined in dvc.yaml with parameters in params.yaml and hashes pinned in dvc.lock, showing how dvc repro skips cached stages when only downstream inputs or parameters change.
   :align: center
   :width: 100%
   :class: topic-infographic

   DVC computes the pipeline DAG from ``dvc.yaml`` and skips upstream stages whose code, inputs, and parameters remain unchanged.

Defining ``dvc.yaml`` and ``params.yaml``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: yaml

   # params.yaml (versioned in Git)
   chunking:
     size: 500
     overlap: 50
   embedding:
     model: bge-small-en-v1.5

.. code-block:: yaml

   # dvc.yaml (versioned in Git)
   stages:
     ingest:
       cmd: python src/ingest.py
       deps: [src/ingest.py, data/raw/]
       outs: [data/parsed/]

     chunk:
       cmd: python src/chunk.py
       deps: [src/chunk.py, data/parsed/]
       params: [chunking.size, chunking.overlap]
       outs: [data/chunks.jsonl]

     embed:
       cmd: python src/embed.py
       deps: [src/embed.py, data/chunks.jsonl]
       params: [embedding.model]
       outs: [data/index/]

     evaluate:
       cmd: python src/evaluate.py
       deps: [src/evaluate.py, data/index/, data/eval_set.jsonl]
       metrics: [metrics/retrieval.json]
       plots: [plots/score_by_category.csv]

Running the DAG with ``dvc repro``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   # Run only stages whose dependencies or parameters changed
   dvc repro

   # Reproduce up to a specific target stage
   dvc repro evaluate

   # Force a full rerun ignoring cache
   dvc repro --force

   # Print the dependency graph
   dvc dag

Pinning Lineage with ``dvc.lock``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Running ``dvc repro`` generates ``dvc.lock``, which must always be committed to Git.
It records the exact MD5 hash of every code dependency, input dataset, parameter value,
and output artifact for each stage:

.. code-block:: yaml

   # dvc.lock (generated by dvc repro; always committed to Git)
   schema: '2.0'
   stages:
     chunk:
       cmd: python src/chunk.py
       deps:
         - path: src/chunk.py
           md5: 8c4d5e6f7890abcdef1234567890abcd
         - path: data/parsed/
           md5: a3f91e2b8c4d5e6f7890abcdef123456.dir
           nfiles: 1247
       params:
         params.yaml:
           chunking.size: 500
           chunking.overlap: 50
       outs:
         - path: data/chunks.jsonl
           md5: f7890abcdef1234567890abcdef12345
           size: 184920576

This lockfile provides bidirectional traceability:

* **Forward traceability:** Given any Git commit, determine the exact dataset,
  parameters, and code that produced a metric.
* **Backward root-cause analysis:** Given an unexpected metric regression, identify
  which specific input, parameter, or script hash changed.

Experiment Tracking Without Polluting Git History
-------------------------------------------------

Parameter sweeps and prompt iterations should not clutter Git branches with dozens of
temporary commits. DVC experiments run in an isolated workspace state outside Git
branches until you explicitly promote the winning run.

.. code-block:: bash

   # Run an experiment with a parameter override (no Git commit needed)
   dvc exp run --set-param chunking.size=300

   # Queue multiple parameter sweeps and execute them sequentially
   dvc exp run --queue --set-param chunking.size=800
   dvc exp run --queue --set-param embedding.model=e5-base
   dvc exp run --run-all

   # Compare metrics across all runs
   dvc exp show

   # Promote the winning experiment into the working tree and commit
   dvc exp apply exp-a1b2c
   git commit -am "exp: chunk 300 lifts Recall@5 to 0.891"

   # Clean up queued experiments
   dvc exp remove --queue

.. list-table:: Example experiment comparison output (``dvc exp show``)
   :header-rows: 1
   :widths: 22 28 25 25

   * - Experiment
     - ``chunking.size`` / Model
     - ``Recall@5``
     - ``MRR``
   * - ``main``
     - ``500``
     - ``0.842``
     - ``0.711``
   * - ``exp-a1b2c`` (winner)
     - ``300``
     - **0.891**
     - **0.764**
   * - ``exp-d3e4f``
     - ``800``
     - ``0.798``
     - ``0.688``
   * - ``exp-g5h6i``
     - ``500``, ``e5-base``
     - ``0.856``
     - ``0.729``

What to Version in an AI or RAG Project
---------------------------------------

Not every artifact belongs in DVC or Git. Use this decision matrix to separate tracked
data, configuration, rebuildable indices, and secrets:

.. list-table:: Artifact versioning strategy for AI and RAG projects
   :header-rows: 1
   :widths: 24 14 62

   * - Artifact
     - Where
     - Rationale
   * - **Raw Source Docs**
     - **DVC**
     - Ground truth for everything downstream (PDFs, transcripts, exports).
   * - **Cleaned Data**
     - **DVC**
     - Cleaning logic evolves; you need before/after snapshots for audits.
   * - **Chunked Corpus**
     - **DVC**
     - Chunking parameters change frequently during retrieval tuning.
   * - **Eval / Golden Set**
     - **DVC**
     - A moving evaluation set invalidates every historical comparison.
   * - **Fine-Tune Data**
     - **DVC**
     - Baked directly into model weights, so it must remain auditable.
   * - **Model Weights**
     - **DVC**
     - Answers which exact weights are deployed in production.
   * - **Vector Index**
     - **Maybe**
     - Large and deterministic; version in DVC only if index rebuilds are costly.
   * - **Params & Metrics**
     - **Git**
     - Small, diffable text files where line-by-line Git history is ideal.
   * - **Hub Base Models**
     - **No**
     - Already versioned upstream (Hugging Face, Ollama); pin by exact revision/tag.
   * - **Secrets & Keys**
     - **Never**
     - Environment variables or secret vaults only; never commit to Git or DVC.

Versioning a RAG Corpus in Practice
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In a Retrieval-Augmented Generation (:doc:`Production RAG <production_rag/index>`)
system, pairing a 5-stage ``dvc.yaml`` with ``dvc diff`` turns silent retrieval
regressions into a 10-second diagnosis:

.. code-block:: bash

   # Recall@5 dropped from 0.89 to 0.81 over the last 5 commits
   $ dvc diff HEAD~5 HEAD
   modified: data/raw_pdfs/   (+31 files)
   modified: data/chunks.jsonl
   modified: params.yaml      chunking.size 500 -> 400

Instead of guessing whether the regression came from new PDFs, chunking changes, or
prompt edits, ``dvc diff`` pinpoints the exact data and parameter deltas immediately.

Remotes, Deduplication, and Garbage Collection
----------------------------------------------

DVC stores files in a content-addressed cache (``.dvc/cache``) and remote store keyed
by MD5 hash. Identical files—or unchanged files inside a tracked directory—are stored
once and referenced by every version that contains them, providing automatic
deduplication.

.. code-block:: bash

   # Configure a primary team remote and a fast local/shared cache remote
   dvc remote add -d s3remote s3://ml-team-bucket/dvc
   dvc remote add local /mnt/shared/dvc-cache

   # Store credentials locally (.dvc/config.local, gitignored) or via env vars
   dvc remote modify --local s3remote access_key_id '${AWS_KEY_ID}'

   # Pull only a single file instead of the entire dataset
   dvc pull data/eval_set.csv.dvc

   # Pull everything needed by the current commit
   dvc pull

.. warning::

   ``dvc gc`` is **destructive and irreversible**: it deletes cached and remote data
   versions that are no longer referenced by the current workspace, branches, or tags.
   Always preview deletions with ``--dry`` first and avoid running ``--cloud`` casually
   on a shared team remote:

   .. code-block:: bash

      dvc gc --workspace --dry
      dvc gc --workspace           # clean local cache only
      dvc gc --workspace --cloud   # also prune unreferenced remote objects

Daily Team Workflows
--------------------

.. figure:: assets/ai-dvc-team-workflow.svg
   :alt: Workflow diagram showing how DVC experiments run outside Git branches until promoted to a commit, alongside the three daily team loops: onboarding, daily sync, and dataset updates.
   :align: center
   :width: 100%
   :class: topic-infographic

   Ephemeral experiment loops keep Git history clean, while dual-remote sync keeps code pointers and data bytes aligned.

1. **Onboarding (Three Commands):**

   .. code-block:: bash

      git clone <repo>
      dvc pull     # fetch the tracked datasets for HEAD
      dvc repro    # verify pipeline stages and metrics

2. **The Daily Loop:**

   .. code-block:: bash

      git pull && dvc pull          # sync code, pointers, and matching data
      # ... edit code or params.yaml ...
      dvc repro                     # rerun only changed stages
      dvc push                      # upload new/changed data bytes first
      git commit -am "feat: tune chunk overlap" && git push

3. **Updating a Dataset:**

   .. code-block:: bash

      # ... add or modify files inside data/raw/ ...
      dvc add data/raw              # recompute directory hash and .dvc pointer
      dvc repro                     # rebuild downstream pipeline outputs
      dvc push                      # upload new raw and derived bytes
      git add data/raw.dvc dvc.lock && git commit -m "data: add Q3 policy documents"

.. important::

   ``git push`` and ``dvc push`` are independent actions. Pushing a ``.dvc`` pointer or
   ``dvc.lock`` to Git without running ``dvc push`` leaves teammates with a pointer to
   bytes they cannot download.

Reproducible Pipelines in CI
----------------------------

Catch dataset drift, stale lockfiles, and metric regressions on the pull request before
they reach production.

.. figure:: assets/ai-dvc-ci-verification-pipeline.svg
   :alt: Six-step CI workflow on pull requests: checkout with full history, setup DVC, pull data from remote storage, run dvc repro, fail on dvc.lock drift, and post dvc metrics diff to the PR summary, catching lockfile drift, metric regressions, and broken stages before merge.
   :align: center
   :width: 100%
   :class: topic-infographic

   Pull-request CI verifies data availability, pipeline reproducibility, lockfile integrity, and metric deltas before merge.

.. code-block:: yaml

   # .github/workflows/ci.yml
   on: [pull_request]
   jobs:
     reproduce:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
           with:
             fetch-depth: 0   # needed for dvc diff against main
         - uses: iterative/setup-dvc@v1
         - name: Pull data
           env:
             AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
             AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET }}
           run: dvc pull
         - name: Reproduce the pipeline
           run: dvc repro
         - name: Fail if outputs drifted from the lock file
           run: git diff --exit-code dvc.lock
         - name: Compare metrics against main
           run: dvc metrics diff main --show-md >> $GITHUB_STEP_SUMMARY

This gate enforces three guarantees on every pull request:

* **Build fails on lockfile drift:** If someone edited data or parameters without
  running ``dvc repro``, ``git diff --exit-code dvc.lock`` fails immediately.
* **Metric regressions surface on the PR:** If a parameter change degraded recall
  (for example, from 0.842 to 0.798), ``dvc metrics diff`` posts the delta directly
  to the pull request summary.
* **Broken stages fail before shipping:** Any broken script or missing dependency is
  caught in a clean CI environment before reaching ``main``.

Choosing a Data Versioning Tool
-------------------------------

DVC is one option among several data and experiment versioning tools. Select the tool
by the shape of your data and engineering workflow rather than popularity:

.. figure:: assets/ai-data-versioning-tool-landscape.svg
   :alt: Comparison of six data and experiment versioning tools grouped by data shape: file-based Git workflows (DVC, Git LFS, Hugging Face Hub), object storage lakes and warehouse tables (lakeFS, Delta Lake and Iceberg), and experiment trackers (MLflow and Weights & Biases).
   :align: center
   :width: 100%
   :class: topic-infographic

   Match the versioning tool to your data shape: Git-native files, object storage lakes, warehouse tables, or experiment runs.

.. list-table:: Data and artifact versioning tools by data shape
   :header-rows: 1
   :widths: 24 76

   * - Tool
     - Where It Fits Best
   * - **DVC**
     - Git-native and file-based, with ``dvc.yaml`` pipelines and ``dvc exp`` built in.
       Best when your data is files and your team lives in Git.
   * - **Git LFS**
     - The simplest option for a few large files; no pipelines and no experiments.
   * - **lakeFS**
     - Git-like branching directly over object storage. Strong for very large data
       lakes and multi-team environments.
   * - **Delta Lake / Apache Iceberg**
     - Table-format versioning with SQL time travel. Best when your data lives in
       warehouse tables rather than files.
   * - **MLflow / Weights & Biases**
     - Experiment and artifact tracking UIs. Weaker on file-level dataset versioning,
       and commonly run alongside DVC.
   * - **Hugging Face Hub Repos**
     - Versioned hosting for shared or public datasets, backed by Git and LFS.

Common Mistakes and Symptom Diagnosis
-------------------------------------

Most data versioning incidents fall into two categories—daily workflow omissions and
initial setup/scope mistakes:

* **Daily use mistakes:**

  * Running ``git checkout`` without ``dvc checkout`` (unless ``dvc install`` hooks
    are active).
  * Running ``git push`` without ``dvc push``.
  * Committing raw data files instead of the ``.dvc`` pointer.
  * Editing data in place without re-running ``dvc add``.
  * Storing credentials in ``.dvc/config`` instead of ``--local`` or environment
    variables.
  * Running ``dvc gc`` on a shared remote without ``--dry`` first.

* **Setup and scope mistakes:**

  * Adding DVC for file tracking but never declaring ``dvc.yaml`` pipelines.
  * Adding ``dvc.lock`` to ``.gitignore`` as noise, which breaks lineage.
  * Omitting ``.dvcignore``, causing DVC to hash thousands of temporary or cache files.
  * Never versioning the evaluation / golden set.
  * Versioning cheap, deterministic, rebuildable intermediate artifacts unnecessarily.
  * Assuming CI pulls DVC data automatically without an explicit ``dvc pull`` step.

.. list-table:: Symptom-to-cause diagnostic table
   :header-rows: 1
   :widths: 45 55

   * - Symptom
     - Likely Cause and Fix
   * - *"Data does not match the code"*
     - Forgot ``dvc checkout`` after switching branches; run ``dvc checkout`` and
       ``dvc install``.
   * - *"Teammate cannot pull data"*
     - Author ran ``git push`` without ``dvc push``; run ``dvc push`` from the source
       machine.
   * - *"The repo is huge again"*
     - Raw file was committed instead of the ``.dvc`` pointer; unstage with
       ``git rm --cached`` and track via ``dvc add``.
   * - *"Results changed, nothing in Git did"*
     - Data was edited in place without running ``dvc add`` or ``dvc repro``.
   * - *"CI cannot find the dataset"*
     - Missing ``dvc pull`` step or remote credentials in the CI workflow.
   * - *"repro reruns everything"*
     - Dependencies in ``dvc.yaml`` ``deps:`` were declared too broadly (for example,
       pointing to an entire directory of unrelated scripts).

Operational Readiness Checklist
-------------------------------

Use this five-group checklist before considering an AI project's data versioning
production-ready:

1. **Setup:** ``dvc init`` committed and remote configured; credentials stored in
   environment variables or ``--local`` only; ``.dvcignore`` excludes caches and scratch
   files; ``dvc install`` run so Git hooks fire.
2. **What Is Tracked:** Raw source data; processed and chunked artifacts; **evaluation
   set (non-negotiable—fix this first, because an unversioned eval set silently
   invalidates every comparison)**; produced model weights or adapters; ``params.yaml``,
   metrics, and plots in Git.
3. **Pipeline:** ``dvc.yaml`` declares ``deps`` and ``outs`` per stage; tunable knobs
   live in ``params.yaml``, not hardcoded in scripts; ``dvc.lock`` is committed and
   never gitignored; ``dvc dag`` matches the architecture.
4. **Team:** Every contributor knows ``git push`` and ``dvc push`` are separate; new
   joiners onboard with ``git clone``, ``dvc pull``, ``dvc repro``; dataset updates
   get dedicated commits.
5. **CI:** ``dvc pull`` runs in the pipeline; ``dvc repro`` verifies reproducibility;
   ``dvc.lock`` drift fails the build; metrics are diffed against ``main`` on every PR.

Reproducibility as a System Property
------------------------------------

A Git commit hash alone tells you what code ran, and nothing about the data. True
reproducibility emerges when all eight practices work together as a system:

.. list-table:: How each practice contributes to system-wide reproducibility
   :header-rows: 1
   :widths: 30 70

   * - Practice
     - System Guarantee
   * - **Pointer in Git**
     - Data is versioned without bloating repository history.
   * - **Remote storage**
     - Your own bucket, your own costs, any object or network backend.
   * - **Git + DVC checkout**
     - Code and data can be restored together to any historical point in time.
   * - **``dvc.yaml``**
     - The pipeline is declared in code, not remembered informally.
   * - **``dvc repro``**
     - Only the stages whose inputs, code, or parameters changed are rerun.
   * - **``dvc.lock``**
     - Every result is cryptographically traceable to exact inputs and parameters.
   * - **``dvc exp``**
     - Twenty parameter sweeps produce one clean commit for the winning run.
   * - **Versioned eval set**
     - Model and retrieval comparisons remain valid and auditable over time.

Related Topics
--------------

* :doc:`production_rag/index` — Production RAG ingestion, chunking, retrieval, and evaluation pipelines.
* :doc:`evaluation_and_observability` — Automated evaluation suites, LLM-as-a-judge rubrics, and regression testing.
* :doc:`production_deployment` — Containerized model serving, decoupled APIs, and proof-of-work standards.
* :doc:`../devops/machine_learning_for_devops` — Batch GPU training, checkpointing, and MLOps infrastructure.
* :doc:`../data_analytics/machine_learning/data_and_model_training` — Reproducible ML training pipelines and schema validation.
