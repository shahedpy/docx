Amazon Bedrock
==============

Amazon Bedrock is a managed AWS service for running foundation models and
building generative AI features. Use it to add capabilities such as chat,
summarization, content generation, document classification, or semantic search
to an existing application. AWS operates the managed model runtime, while your
application owns user authorization, conversation state, validation, and the
business logic that acts on model output. Review
:doc:`Generative AI and LLM Foundations <llm_foundations>` before building a
model-backed feature.

Architecture and Service Boundaries
-----------------------------------

.. container:: infographic-desktop-layout

   .. figure:: assets/amazon-bedrock-architecture.svg
      :alt: An application calls Bedrock Runtime, which invokes the selected foundation model. IAM authorizes the workload, Lambda runs code, S3 stores source files, and CloudWatch collects metrics and logs.
      :align: center
      :width: 100%
      :class: topic-infographic

      The inference path runs through Bedrock, with AWS services supporting the workload.

.. container:: infographic-mobile-layout

   .. figure:: assets/amazon-bedrock-architecture-mobile.svg
      :alt: An application calls Bedrock Runtime, which invokes the selected foundation model. IAM authorizes the workload, Lambda runs code, S3 stores source files, and CloudWatch collects metrics and logs.
      :align: center
      :width: 100%
      :class: topic-infographic

      The inference path runs through Bedrock, with AWS services supporting the workload.

The ``bedrock`` client handles management operations such as listing foundation
models and looking up inference profiles. The ``bedrock-runtime`` client sends
inference requests to the selected model. The SDK signs requests with your
configured credentials. For a workload running on AWS, assign its IAM role
permission to invoke the model or inference profile it needs.

The catalog includes Amazon Nova and Anthropic Claude for language tasks, and
models such as Stability AI's Stable Image Core for image generation. Check the
selected model's supported modalities, operations, and Regions in the
`AWS model catalog <https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html>`__.

.. list-table:: Bedrock Runtime Inference Operations
   :header-rows: 1
   :widths: 32 38 30

   * - Operation
     - Use
     - IAM action
   * - ``Converse``
     - Send messages to a compatible model and receive the completed response.
     - ``bedrock:InvokeModel``
   * - ``ConverseStream``
     - Receive events as a compatible model generates a response.
     - ``bedrock:InvokeModelWithResponseStream``
   * - ``InvokeModel``
     - Send a payload defined by the selected model, such as an embedding request.
     - ``bedrock:InvokeModel``

With ``Converse``, send the relevant earlier messages again on each turn. The
response includes content blocks, a stop reason, token usage, and runtime
metrics. Use the `Converse API guide
<https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html>`__
to check message formats and model-specific feature support.

Run a First Model Request
-------------------------

Use Python 3, Boto3, and AWS credentials available to the SDK. If you use a
local AWS CLI profile, set ``AWS_PROFILE`` to its name and confirm the identity
with ``aws sts get-caller-identity``. The role needs ``bedrock:InvokeModel`` on
the target resource. For some third-party models, an administrator must also
complete account-level Marketplace or provider setup. See
`AWS model access requirements
<https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html>`__.

Install the SDK in your project's virtual environment. A successful model
invocation can incur usage charges. See `Amazon Bedrock pricing
<https://aws.amazon.com/bedrock/pricing/>`__.

.. code-block:: bash

   python -m pip install boto3

Save the script as ``bedrock_demo.py`` and run ``python bedrock_demo.py``. The
example uses `Amazon Nova Lite
<https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-lite.html>`__
with in-Region inference in ``us-east-1``.

.. code-block:: python

   import boto3

   runtime = boto3.client("bedrock-runtime", region_name="us-east-1")
   response = runtime.converse(
       modelId="amazon.nova-lite-v1:0",
       messages=[
           {
               "role": "user",
               "content": [{"text": "Explain HTTP 429 in one sentence."}],
           }
       ],
       inferenceConfig={"maxTokens": 80, "temperature": 0},
   )

   for block in response["output"]["message"]["content"]:
       if "text" in block:
           print(block["text"])

   print("Stop reason:", response["stopReason"])
   print("Token usage:", response["usage"])
   print("Request ID:", response["ResponseMetadata"]["RequestId"])

Expect a short explanation that HTTP 429 indicates too many requests, an
``end_turn`` stop reason, and input and output token counts. Exact wording can
vary. A ``max_tokens`` stop reason means generation reached the configured
output limit. Validate content and stop reasons before treating a model reply
as a successful business result.

Inference Regions and Routing
-----------------------------

.. container:: infographic-desktop-layout

   .. figure:: assets/amazon-bedrock-inference-routing.svg
      :alt: A nested diagram compares the source AWS Region, eligible Regions within a geography, and eligible commercial Regions worldwide.
      :align: center
      :width: 100%
      :class: topic-infographic

      The invocation target sets the eligible processing scope for a request.

.. container:: infographic-mobile-layout

   .. figure:: assets/amazon-bedrock-inference-routing-mobile.svg
      :alt: A nested diagram compares the source AWS Region, eligible Regions within a geography, and eligible commercial Regions worldwide.
      :align: center
      :width: 100%
      :class: topic-infographic

      The invocation target sets the eligible processing scope for a request.

Use a direct foundation model ID for supported in-Region on-demand inference.
For cross-Region inference, pass a supported geographic or global inference
profile ID or ARN as ``modelId``. The client still calls an endpoint in its
source Region. Bedrock chooses one eligible destination Region for processing.
Support depends on the model and source Region. When processing location
matters, check the profile from each source Region with
``aws bedrock get-inference-profile`` and examine the Regions in its returned
model ARNs. Check IAM and AWS Organizations service control policies for the
chosen profile and its destinations. See `AWS inference profile support
<https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html>`__.

Grounding and Guardrails
------------------------

* **Knowledge Bases.** Ground answers in indexed documents such as policies
  stored in :doc:`Amazon S3 <../devops/aws/s3>`. ``Retrieve`` returns source
  material for an application-managed generation step. ``RetrieveAndGenerate``
  combines retrieval and generation with source citations for compatible
  knowledge bases. Apply document access rules in the retrieval design and
  check citation quality with representative queries. See `AWS Knowledge Bases
  retrieval <https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-retrieval.html>`__
  and :doc:`Production RAG <production_rag/index>`.
* **Guardrails.** Attach a versioned guardrail through ``guardrailConfig`` in
  ``Converse`` to apply policies such as content filters or sensitive-information
  handling. Handle ``guardrail_intervened`` as a separate outcome. Continue to
  enforce application permissions and schema validation. For Knowledge Bases,
  AWS applies the guardrail to the request input and generated answer. Check
  retrieved source material separately. See `Guardrails with Converse
  <https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-use-converse-api.html>`__
  and `Knowledge Bases guardrail behavior
  <https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-retrieve-generate.html>`__.

Production Operation and Troubleshooting
-----------------------------------------

Track request IDs, latency, throttling, and input and output tokens by model or
profile. Use `Bedrock runtime metrics in CloudWatch
<https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-runtime-metrics.html>`__
to detect quota pressure or rising usage. Optional `model invocation logging
<https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html>`__
can capture raw prompts and responses. Set log access and retention before
enabling payload capture. See :doc:`evaluation_and_observability` for
application-level quality checks.

.. list-table:: Common First-Request Failures
   :header-rows: 1
   :widths: 34 66

   * - Symptom
     - Checks
   * - ``AccessDeniedException``
     - Confirm the active IAM identity, model or profile permissions,
       account-level model access, and applicable organization policies.
   * - ``ValidationException``
     - Check the model ID, source Region, API compatibility, and message
       format. Some models require an inference profile for on-demand calls.
   * - ``ThrottlingException``
     - Inspect request and token quotas for the model or profile. Bound retries
       with exponential backoff and jitter, and cap application concurrency.
   * - Slow or costly responses
     - Compare input and output tokens, model selection, and latency on a fixed
       evaluation set. Reduce unnecessary conversation history and cap output.

Related Topics
--------------

* :doc:`Practical AI Workflows <practical_ai_workflows>`
* :doc:`Production AI Architecture and Deployment <production_deployment>`
* :doc:`AWS <../devops/aws/index>`
