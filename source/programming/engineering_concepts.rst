Engineering Concepts Every Developer Should Know
===================================================

.. figure:: assets/57-engineering-concepts-every-developer-should-know-topic-map.svg
   :alt: A browser request uses DNS, HTTPS, and identity to reach an application API. The
         application accesses data/cache, publishes asynchronous work, and can call AI or external
         services. Deployment and monitoring surround the complete workload. These concepts connect
         through actual request and dependency relationships.
   :align: center
   :width: 100%
   :class: topic-infographic

   A request connects protocol, application, data, and operational concerns.

This guide collects the engineering concepts that form a practical foundation
for backend, infrastructure, data, AI, and development workflows.

Networking
----------

1. **DNS** - Converts a domain name into an IP address. See :doc:`../networking/dns`.
2. **CDN** - Delivers content from servers closer to users for lower latency. See :doc:`../networking/cdn`.
3. **Load Balancer** - Distributes incoming traffic across multiple servers. See :doc:`../networking/load_balancing`.
4. **Reverse Proxy** - Receives client requests and forwards them to backend servers. See :doc:`../networking/load_balancing`.
5. **HTTPS** - Encrypts communication between the client and the server. See :doc:`../networking/http`.

Backend
-------

6. **API** - A way for software applications to communicate with each other. See :ref:`api-what-is-an-api`.
7. **REST** - An architectural style for designing web APIs. See :ref:`api-how-rest-works`.
8. **GraphQL** - Lets clients request exactly the data they need. See :ref:`api-graphql`.
9. **WebSocket** - Enables persistent, real-time communication. See :ref:`api-websocket`.
10. **Webhook** - Automatically sends data when an event occurs. See :ref:`api-webhooks`.

Databases
---------

11. **Primary Key** - Uniquely identifies each row in a table. See :ref:`sql-keys`.
12. **Foreign Key** - Links related data between tables. See :ref:`sql-keys`.
13. **Index** - Speeds up database queries. See :ref:`sql-indexes`.
14. **Transaction** - A group of database operations that succeed or fail together. See :ref:`sql-transaction`.
15. **ACID** - Keeps database transactions reliable. See :ref:`sql-acid`.

Caching
-------

16. **Cache** - Stores frequently accessed data for faster retrieval. See :ref:`backend-cache`.
17. **Cache Invalidation** - Removes outdated data from the cache. See :ref:`backend-cache-invalidation`.
18. **Redis** - An in-memory database commonly used for caching. See :ref:`backend-redis`.
19. **TTL** - Controls how long cached data stays valid. See :ref:`backend-ttl`.
20. **Cache Miss** - Occurs when requested data is not found in the cache. See :ref:`backend-cache-miss`.

Authentication
--------------

21. **Authentication** - Verifies who a user is. See :ref:`authentication-authentication`.
22. **Authorization** - Determines what a user can access. See :ref:`authentication-authorization`.
23. **JWT** - A token format used for securely sharing user information. See :ref:`authentication-jwt`.
24. **OAuth** - Lets users grant access through existing accounts. See :ref:`authentication-oauth`.
25. **Session** - Stores user state between requests. See :ref:`authentication-session`.

System Design
-------------

26. **Horizontal Scaling** - Adds more servers to handle increased traffic. See :ref:`system-design-horizontal-scaling`.
27. **Vertical Scaling** - Increases the resources of a single server. See :ref:`system-design-vertical-scaling`.
28. **Replication** - Maintains copies of data across multiple servers. See :ref:`system-design-replication`.
29. **Sharding** - Splits a database across multiple machines. See :ref:`system-design-sharding`.
30. **Rate Limiting** - Restricts how many requests a client can make. See :ref:`system-design-rate-limiting`.

Event-Driven Systems
--------------------

31. **Queue** - Stores tasks to be processed asynchronously. See :ref:`event-driven-queue`.
32. **Pub/Sub** - Allows publishers and subscribers to communicate. See :ref:`event-driven-pub-sub`.
33. **Event** - Represents something that happened in the system. See :ref:`event-driven-event`.
34. **Worker** - Processes background jobs. See :ref:`event-driven-worker`.
35. **Cron Job** - Runs scheduled tasks automatically. See :ref:`event-driven-cron-job`.

Architecture
------------

36. **Microservices** - An application split into independent services. See :ref:`architecture-microservices`.
37. **Monolith** - An application where everything runs together. See :ref:`architecture-monolith`.
38. **Feature Flag** - Enables or disables features without deploying new code. See :ref:`architecture-feature-flag`.
39. **Circuit Breaker** - Prevents repeated failures from cascading. See :ref:`architecture-circuit-breaker`.
40. **Idempotency** - Ensures repeated requests produce the same result. See :ref:`architecture-idempotency`.

AI Engineering
--------------

41. **Tokens** - The text units a language model reads and generates. See :ref:`ai-tokens`.
42. **Embedding** - A numerical representation of data for similarity search. See :ref:`ai-embedding`.
43. **Vector Database** - Stores and searches embeddings efficiently. See :ref:`ai-vector-database`.
44. **RAG** - Combines retrieval with an LLM to improve answers. See :ref:`ai-rag`.
45. **Fine-Tuning** - Further trains a model on examples for stable behavior. See :ref:`ai-fine-tuning-prompt-engineering`.
46. **Prompt Engineering** - Improves model output with better instructions, examples, and context. See :ref:`ai-fine-tuning-prompt-engineering`.
47. **Context Window** - The amount of information an LLM can process at once. See :ref:`ai-context-window`.
48. **Hallucination** - An incorrect or unsupported model output stated confidently. See :ref:`ai-hallucinations`.
49. **MCP** - A standard for connecting AI models with external tools and data sources. See :ref:`ai-mcp`.
50. **AI Agent** - A system that uses models, tools, memory, and control logic to work toward a goal. See :ref:`ai-agents`.
51. **Large Language Model (LLM)** - A model that learns language patterns and generates token sequences. See :ref:`ai-large-language-model`.
52. **Reusable AI Skill** - Packaged instructions and resources for performing a repeated agent task. See :ref:`ai-reusable-skills`.

Development
-----------

53. **CI/CD** - Automates testing and deployment. See :ref:`development-workflow-ci-cd`.
54. **Docker** - Packages applications into portable containers. See :ref:`devops-docker`.
55. **Kubernetes** - Manages containerized applications at scale. See :ref:`development-workflow-kubernetes`.
56. **Git Rebase** - Moves or combines commits to create a cleaner Git history. See :ref:`development-workflow-git-rebase`.
57. **Semantic Versioning** - Uses ``MAJOR.MINOR.PATCH`` to communicate changes. See :ref:`development-workflow-semantic-versioning`.
