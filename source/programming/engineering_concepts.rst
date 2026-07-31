57 Engineering Concepts Every Developer Should Know
===================================================

Visual Summary
--------------

.. figure:: assets/57-engineering-concepts-every-developer-should-know-topic-map.svg
   :alt: One Request Connects Many Engineering Concepts showing Network and identity, Application, Data and async work, Operations and intelligence
   :align: center
   :width: 100%
   :class: topic-infographic

   Engineering concepts become useful when their relationships in a real request are
   understood.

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

6. **API** - A way for software applications to communicate with each other. See :doc:`../backend/api`.
7. **REST** - An architectural style for designing web APIs. See :doc:`../backend/api`.
8. **GraphQL** - Lets clients request exactly the data they need. See :doc:`../backend/api`.
9. **WebSocket** - Enables persistent, real-time communication. See :doc:`../backend/api`.
10. **Webhook** - Automatically sends data when an event occurs. See :doc:`../backend/api`.

Databases
---------

11. **Primary Key** - Uniquely identifies each row in a table. See :doc:`../sql/index`.
12. **Foreign Key** - Links related data between tables. See :doc:`../sql/index`.
13. **Index** - Speeds up database queries. See :doc:`../sql/index`.
14. **Transaction** - A group of database operations that succeed or fail together. See :doc:`../sql/index`.
15. **ACID** - Keeps database transactions reliable. See :doc:`../sql/index`.

Caching
-------

16. **Cache** - Stores frequently accessed data for faster retrieval. See :doc:`../backend/caching`.
17. **Cache Invalidation** - Removes outdated data from the cache. See :doc:`../backend/caching`.
18. **Redis** - An in-memory database commonly used for caching. See :doc:`../backend/caching`.
19. **TTL** - Controls how long cached data stays valid. See :doc:`../backend/caching`.
20. **Cache Miss** - Occurs when requested data is not found in the cache. See :doc:`../backend/caching`.

Authentication
--------------

21. **Authentication** - Verifies who a user is. See :doc:`../authentication/index`.
22. **Authorization** - Determines what a user can access. See :doc:`../authentication/index`.
23. **JWT** - A token format used for securely sharing user information. See :doc:`../authentication/index`.
24. **OAuth** - Lets users grant access through existing accounts. See :doc:`../authentication/index`.
25. **Session** - Stores user state between requests. See :doc:`../authentication/index`.

System Design
-------------

26. **Horizontal Scaling** - Adds more servers to handle increased traffic. See :doc:`../backend/system_design`.
27. **Vertical Scaling** - Increases the resources of a single server. See :doc:`../backend/system_design`.
28. **Replication** - Maintains copies of data across multiple servers. See :doc:`../backend/system_design`.
29. **Sharding** - Splits a database across multiple machines. See :doc:`../backend/system_design`.
30. **Rate Limiting** - Restricts how many requests a client can make. See :doc:`../backend/system_design`.

Event-Driven Systems
--------------------

31. **Queue** - Stores tasks to be processed asynchronously. See :doc:`../backend/event_driven_systems`.
32. **Pub/Sub** - Allows publishers and subscribers to communicate. See :doc:`../backend/event_driven_systems`.
33. **Event** - Represents something that happened in the system. See :doc:`../backend/event_driven_systems`.
34. **Worker** - Processes background jobs. See :doc:`../backend/event_driven_systems`.
35. **Cron Job** - Runs scheduled tasks automatically. See :doc:`../backend/event_driven_systems`.

Architecture
------------

36. **Microservices** - An application split into independent services. See :doc:`../backend/architecture_patterns`.
37. **Monolith** - An application where everything runs together. See :doc:`../backend/architecture_patterns`.
38. **Feature Flag** - Enables or disables features without deploying new code. See :doc:`../backend/architecture_patterns`.
39. **Circuit Breaker** - Prevents repeated failures from cascading. See :doc:`../backend/architecture_patterns`.
40. **Idempotency** - Ensures repeated requests produce the same result. See :doc:`../backend/architecture_patterns`.

AI Engineering
--------------

41. **Tokens** - The text units a language model reads and generates. See :doc:`../ai/ai_engineering_concepts`.
42. **Embedding** - A numerical representation of data for similarity search. See :doc:`../ai/ai_engineering_concepts`.
43. **Vector Database** - Stores and searches embeddings efficiently. See :doc:`../ai/vector_database`.
44. **RAG** - Combines retrieval with an LLM to improve answers. See :doc:`../ai/ai_engineering_concepts`.
45. **Fine-Tuning** - Further trains a model on examples for stable behavior. See :doc:`../ai/ai_engineering_concepts`.
46. **Prompt Engineering** - Improves model output with better instructions, examples, and context. See :doc:`../ai/ai_engineering_concepts`.
47. **Context Window** - The amount of information an LLM can process at once. See :doc:`../ai/ai_engineering_concepts`.
48. **Hallucination** - An incorrect or unsupported model output stated confidently. See :doc:`../ai/ai_engineering_concepts`.
49. **MCP** - A standard for connecting AI models with external tools and data sources. See :doc:`../ai/ai_engineering_concepts`.
50. **AI Agent** - A system that uses models, tools, memory, and control logic to work toward a goal. See :doc:`../ai/ai_engineering_concepts`.
51. **Large Language Model (LLM)** - A model that learns language patterns and generates token sequences. See :doc:`../ai/ai_engineering_concepts`.
52. **Reusable AI Skill** - Packaged instructions and resources for performing a repeated agent task. See :doc:`../ai/ai_engineering_concepts`.

Development
-----------

53. **CI/CD** - Automates testing and deployment. See :doc:`../devops/development_workflow`.
54. **Docker** - Packages applications into portable containers. See :doc:`../devops/docker`.
55. **Kubernetes** - Manages containerized applications at scale. See :doc:`../devops/development_workflow`.
56. **Git Rebase** - Moves or combines commits to create a cleaner Git history. See :doc:`../git/index`.
57. **Semantic Versioning** - Uses ``MAJOR.MINOR.PATCH`` to communicate changes. See :doc:`../devops/development_workflow`.
