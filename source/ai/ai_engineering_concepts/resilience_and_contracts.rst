.. _ai-resilience-and-contracts:

Network Resilience, Data Contracts, and Secrets Hygiene
=======================================================

Production AI applications continuously interact with remote inference endpoints,
relational databases, and external tool APIs. Default client libraries often lack
safeguards against timeouts, network jitter, rate limiting, and credential leaks.

Engineering reliable AI software requires three baseline practices: explicit network
resilience, strict typed data contracts, and uncompromising secrets isolation.

.. figure:: ../assets/llm-api-token-unit-economics.svg
   :alt: Diagram illustrating client secret injection, tokenization, and per-call request handling.
   :align: center
   :width: 100%
   :class: topic-infographic

   Inference requests require secure secret injection, explicit timeouts, and structured token telemetry.

Overview
--------

Unlike internal database queries that complete in single-digit milliseconds, model
inference requests often take hundreds of milliseconds or several seconds. Without
defensive networking, a slow model response or transient network blip will cascade
into thread pool exhaustion and service crashes.

Network Resilience Patterns
---------------------------

When communicating with external model APIs, adopt three defensive patterns:

1. **Explicit Timeouts:** Never issue an unbounded HTTP request. Always specify both
   connect and read timeouts (for example, ``timeout=(3.05, 15.0)``).
2. **Exponential Backoff and Jitter:** Handle HTTP 429 (Rate Limit Exceeded) and HTTP 5xx
   errors by retrying with exponential delays randomized with jitter to avoid synchronizing
   traffic spikes.
3. **Connection Pooling:** Reuse TCP connections with persistent client sessions
   (``requests.Session()`` or ``httpx.AsyncClient()``) to eliminate repeated TLS handshake
   penalties.

Pydantic Data Contracts for Model APIs
--------------------------------------

Use Pydantic to enforce strict data contracts on both outgoing prompts and incoming completions:

.. code-block:: python

   import os
   from typing import Optional
   import requests
   from pydantic import BaseModel, Field
   from dotenv import load_dotenv

   # Load secrets securely from .env vault (never commit .env to Git)
   load_dotenv()

   class ModelRequest(BaseModel):
       model: str = "gemini-2.5-flash"
       prompt: str = Field(..., min_length=1)
       temperature: float = Field(default=0.2, ge=0.0, le=2.0)
       max_tokens: int = Field(default=512, gt=0)

   class TokenUsage(BaseModel):
       prompt_tokens: int
       completion_tokens: int
       total_tokens: int

   class ModelResponse(BaseModel):
       content: str
       usage: TokenUsage
       finish_reason: Optional[str] = None

   def execute_resilient_request(payload: ModelRequest) -> ModelResponse:
       api_key = os.getenv("LLM_API_KEY")
       if not api_key:
           raise ValueError("Missing LLM_API_KEY in environment variables.")

       url = os.getenv("LLM_API_URL", "https://api.example.com/v1/chat/completions")
       headers = {
           "Authorization": f"Bearer {api_key}",
           "Content-Type": "application/json",
       }

       try:
           response = requests.post(
               url,
               headers=headers,
               json=payload.model_dump(),
               timeout=(3.05, 15.0),  # (connect timeout, read timeout)
           )
           response.raise_for_status()
           data = response.json()

           return ModelResponse(
               content=data["choices"][0]["message"]["content"],
               usage=TokenUsage(**data["usage"]),
               finish_reason=data["choices"][0].get("finish_reason"),
           )
       except requests.exceptions.Timeout:
           raise RuntimeError("Inference request timed out after 15 seconds.")
       except requests.exceptions.HTTPError as exc:
           raise RuntimeError(f"HTTP error from model provider: {exc.response.status_code}")

Secrets Hygiene: The .env Vault
-------------------------------

Leaking API keys in source control is one of the most common security mistakes in
software engineering. Automated scrapers monitor public repositories, leading to
compromised accounts and runaway billing within seconds.

1. Store credentials locally in a ``.env`` file:

   .. code-block:: bash

      LLM_API_KEY="sk-proj-your-actual-secret-key"
      DATABASE_URL="postgresql://user:password@localhost:5432/app"

2. Ensure ``.env`` is present in your repository's ``.gitignore`` file:

   .. code-block:: text

      # Version control ignore list
      .env
      .env.local
      *.key
      __pycache__/

3. Commit a sanitized ``.env.example`` template to guide collaborators:

   .. code-block:: bash

      # Template: copy to .env and supply actual values
      LLM_API_KEY="your-api-key-here"
      DATABASE_URL="postgresql://user:password@localhost:5432/dbname"

Related Topics
--------------

* :doc:`output_reliability` — Structured outputs and hallucination mitigation.
* :doc:`../production_rag/llm_gateway` — LLM gateway caching, rate limiting, and token economics.
* :doc:`prompt_injection_security` — Securing applications against adversarial inputs.
* :doc:`../../backend/web_security_threats` — Web application security and threat defenses.
* :doc:`../../authentication/index` — Token management and API authentication architecture.
