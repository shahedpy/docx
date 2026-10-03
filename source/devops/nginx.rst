=====
Nginx
=====

.. figure:: assets/nginx-topic-map.svg
   :alt: A browser connects to Nginx. Nginx proxies a request to one selected application upstream;
         two servers show traffic distribution. A separate response path returns through Nginx to
         the client. Upstream selection and failure handling depend on the configured balancing
         policy and checks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Nginx selects an upstream; the selected upstream returns the response.

Load Balancer
--------------

A load balance is a network device that distributes incoming network traffic accross multiple servers to ensure no single server becomes overhelmed. This improves performance, maximizes resource use, and ensures reliability.
