.. _latency-throughput-bandwidth:

Network Performance: Latency, Throughput, and Bandwidth
=======================================================

Network performance and system capacity depend on three distinct metrics:
**latency**, **throughput**, and **bandwidth**. While frequently conflated or
used interchangeably in casual conversation, each measures a fundamentally
different physical property of a communications channel or software system.

.. figure:: assets/latency-throughput-bandwidth.svg
   :alt: Comparative animated infographic detailing Latency (round-trip time for a single packet), Throughput (processed requests per unit time), and Bandwidth (maximum carrying capacity of the network link).
   :align: center
   :width: 100%
   :class: topic-infographic

   Latency measures round-trip delay, throughput measures delivered work per unit of time, and bandwidth defines the theoretical capacity of the transmission link.

Overview
--------

To reason about system performance, distinguish between speed of travel,
volume of delivery, and pipe capacity:

* **Latency (Delay):** The time required for a packet or request to travel
  from its source to its destination and return. Measured in **milliseconds (ms)**.
* **Throughput (Delivery Rate):** The actual volume of successfully processed
  work or payload data transferred per unit of time. Measured in **requests per
  second (req/s)** or **Megabits per second (Mbps)**.
* **Bandwidth (Maximum Capacity):** The maximum theoretical carrying capacity
  of the communication channel under ideal conditions. Measured in **bits per
  second (bps, Gbps)**.

.. note::

   **The Highway Analogy:**

   * **Bandwidth** is the number of lanes on the highway. A 10-lane highway has
     a higher capacity than a 2-lane road.
   * **Latency** is the time it takes for a single sports car to drive from
     city A to city B at top legal speed. Adding more lanes does not make the car
     drive faster than the speed limit.
   * **Throughput** is the actual number of vehicles passing the toll plaza per
     hour. If an accident blocks lanes or the toll booth has a slow clerk,
     realized throughput drops regardless of highway width.

---

Pillar 1: Latency (Delay and RTT)
---------------------------------

What is Latency?
~~~~~~~~~~~~~~~~

Latency is the elapsed time between initiating an action and observing its
result. In network engineering, latency is typically measured as **Round-Trip
Time (RTT)**: the total duration from when a client transmits a request packet
until it receives the corresponding response from the server.

The Four Physical Delay Components
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Total network latency is the sum of four discrete physical delays:

.. math::

   \text{Latency} = T_{\text{propagation}} + T_{\text{transmission}} + T_{\text{queuing}} + T_{\text{processing}}

1. **Propagation Delay (:math:`T_{\text{propagation}} = d / s`):**
   The time required for a signal to traverse the physical medium over distance
   :math:`d` at propagation speed :math:`s`. Light in a fiber-optic cable travels
   at approximately :math:`2 \times 10^8\text{ m/s}` (~200 km per millisecond).
   A packet traveling from London to New York (~5,500 km) requires a minimum of
   27.5 ms of one-way physical travel, yielding an absolute theoretical floor of
   55 ms RTT regardless of hardware upgrades.

2. **Transmission Delay (:math:`T_{\text{transmission}} = L / R`):**
   The time needed to push all bits of a packet of size :math:`L` onto a wire of
   link rate :math:`R`. For a 1,500-byte Ethernet frame on a 1 Gbps interface,
   transmission delay is:

   .. math::

      T_{\text{transmission}} = \frac{1500 \times 8\text{ bits}}{10^9\text{ bps}} = 12\text{ microseconds}

3. **Queuing Delay (:math:`T_{\text{queuing}}`):**
   The time a packet waits in router, switch, or OS kernel buffers before being
   scheduled for transmission. When incoming traffic exceeds egress link rate,
   buffers fill and queuing delay escalates. Persistent buffer accumulation
   causes **bufferbloat**, drastically spiking latency.

4. **Processing Delay (:math:`T_{\text{processing}}`):**
   The time network interfaces, middleboxes, and operating systems take to
   examine packet headers, perform routing table lookups, compute checksums,
   apply NAT rules, decrypt TLS records, and route data to user-space sockets.

Percentiles vs. Averages
~~~~~~~~~~~~~~~~~~~~~~~~

Never evaluate production latency using the arithmetic mean alone. An average
obscures catastrophic delays experienced by tail users:

* **p50 (Median):** 50% of requests are faster than this threshold.
* **p95 / p99 (Tail Latency):** 95% or 99% of requests complete within this
  window.

In distributed microservice architectures, tail latency compounds rapidly. If a
user-facing API initiates 100 backend service calls in parallel to compose a
single page, and each backend call has a 99% success rate under 100 ms (:math:`p = 0.99`),
the probability that the page finishes without encountering a 99th-percentile
delay is:

.. math::

   P(\text{no delay}) = 0.99^{100} \approx 36.6\%

Nearly 63.4% of composite page loads will experience tail latency.

---

Pillar 2: Throughput (Delivered Work Rate)
------------------------------------------

What is Throughput?
~~~~~~~~~~~~~~~~~~~

Throughput represents the actual rate of successful data delivery or request
completion over a transmission channel or through an application system.

Depending on the engineering context, throughput is measured as:

* **Application Throughput:** Requests per second (req/s), queries per second
  (QPS), or transactions per second (TPS).
* **Network Throughput:** Bits or bytes transferred per second (Mbps, Gbps).

Throughput vs. Goodput
~~~~~~~~~~~~~~~~~~~~~~

A transmission channel moves both useful data and protocol overhead:

* **Bandwidth:** The nominal capacity of the physical link (e.g., a 10 Gbps
  Ethernet port).
* **Throughput:** The actual data rate across the link, including IP headers,
  TCP acknowledgments, TLS session records, framing bytes, and retransmitted
  lost packets.
* **Goodput:** The rate at which **useful application-level payload** is
  delivered, strictly excluding all protocol overhead, retransmissions, and
  framing metadata.

.. code-block:: text

   +---------------------------------------------------------------+
   | Bandwidth: 1,000 Mbps (Maximum theoretical line capacity)      |
   +---------------------------------------------------------------+
   | Throughput: 850 Mbps (Actual bytes traversing interface)       |
   | [ Ethernet (14B) | IP (20B) | TCP (20B) | TLS (29B) | Payload ]|
   +---------------------------------------------------------------+
   | Goodput: 790 Mbps (Useful application payload delivered)      |
   +---------------------------------------------------------------+

Little's Law and System Concurrency
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Throughput in software systems is governed by **Little's Law**, a foundational
theorem in queuing theory:

.. math::

   L = \lambda \times W

Where:

* :math:`L` = Average number of concurrent requests in the system (concurrency).
* :math:`\lambda` = Average arrival and departure rate (throughput).
* :math:`W` = Average response time per request (latency).

Rearranging for throughput demonstrates the direct mathematical linkage
between latency and system capacity:

.. math::

   \text{Throughput } (\lambda) = \frac{\text{Concurrency } (L)}{\text{Latency } (W)}

If an application worker pool supports :math:`L = 100` concurrent requests, and
average request latency :math:`W = 200\text{ ms}` (0.2 s):

.. math::

   \lambda = \frac{100}{0.2\text{ s}} = 500\text{ req/s}

If an unindexed database query causes latency to jump to :math:`1.0\text{ s}`,
achievable throughput collapses from 500 req/s to :math:`100 / 1.0 = 100\text{ req/s}`,
causing incoming request queues to back up and servers to return HTTP 504 Gateway
Timeouts.

---

Pillar 3: Bandwidth (Maximum Link Capacity)
-------------------------------------------

What is Bandwidth?
~~~~~~~~~~~~~~~~~~

Bandwidth is the maximum theoretical rate at which data can be transferred
across a communications path under ideal conditions. It is determined by the
physical properties of the medium (copper wire, fiber optics, radio frequencies)
and the modulation scheme employed by the physical network layer.

The Bandwidth vs. Latency Fallacy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A common misconception is that increasing bandwidth automatically reduces
latency.

* Higher bandwidth decreases **transmission delay** (:math:`L/R`), which
  benefits large file downloads (e.g., transferring a 10 GB container image).
* Higher bandwidth does **not** alter **propagation delay** (:math:`d/s`), which
  is bounded by the speed of light in fiber optics.

.. note::

   **The Sneakernet (Truck Full of Hard Drives) Paradox:**

   Consider transporting 1 Petabyte (8,000,000 Gigabits) of data across 4,000 km
   via a cargo truck carrying NVMe storage arrays in 48 hours:

   .. math::

      \text{Bandwidth} = \frac{8 \times 10^{15}\text{ bits}}{172,800\text{ seconds}} \approx 46.3\text{ Gbps}

   While this truck provides exceptional sustained bandwidth (46.3 Gbps), its
   one-way latency is 48 hours (172,800,000 ms). It is ideal for massive data
   warehouse replication, but completely incapable of supporting an interactive
   web session or SSH terminal.

Bandwidth-Delay Product (BDP)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Bandwidth-Delay Product (BDP)** dictates how much unacknowledged data can
be "in flight" across the network link at any single point in time:

.. math::

   \text{BDP} = \text{Bandwidth (bits/sec)} \times \text{Round-Trip Time (sec)}

For a 10 Gbps link connecting data centers between Frankfurt and Singapore
with an RTT of 160 ms (0.16 s):

.. math::

   \text{BDP} = 10 \times 10^9\text{ bps} \times 0.16\text{ s} = 1.6 \times 10^9\text{ bits} = 200\text{ Megabytes}

In TCP communication, the sender cannot transmit more bytes than the receiver's
advertised receive window (TCP Window Size). If the operating system's TCP socket
buffer is configured with a default limit of 4 MB, the sender will stall after
transmitting 4 MB, waiting for an acknowledgment packet to arrive across the 160 ms
RTT path. The connection will only utilize:

.. math::

   \text{Realized Throughput} = \frac{4\text{ MB}}{0.16\text{ s}} = 25\text{ MB/s} = 200\text{ Mbps}

Despite paying for a 10 Gbps link, the connection achieves only 2% of available
bandwidth due to improper TCP window tuning on a high-latency link (a **Long Fat
Network** or LFN).

---

Comparative Matrix
------------------

The table below summarizes the core distinctions between the three metrics:

.. list-table:: Latency vs. Throughput vs. Bandwidth Comparison
   :header-rows: 1
   :widths: 18 26 28 28

   * - Dimension
     - Latency
     - Throughput
     - Bandwidth

   * - **Core Question**
     - "How long does a single request take to return?"
     - "How much work or data is completed per second?"
     - "What is the maximum theoretical capacity of the link?"

   * - **Measurement Unit**
     - Milliseconds (ms), microseconds (:math:`\mu\text{s}`)
     - Requests/sec (req/s), queries/sec (QPS), Mbps
     - Bits per second (bps, Mbps, Gbps)

   * - **Ideal Target**
     - As low as possible (e.g., p95 < 50 ms)
     - As high as possible (matched to demand)
     - Adequate to prevent link saturation

   * - **Governing Law / Formula**
     - :math:`\sum (T_{\text{prop}} + T_{\text{trans}} + T_{\text{queue}} + T_{\text{proc}})`
     - Little's Law: :math:`\lambda = L / W`
     - Nyquist / Shannon-Hartley theorem

   * - **Primary Bottlenecks**
     - Physical distance, bufferbloat, serialized locks
     - CPU limits, DB connection pools, slow queries
     - Physical medium, cable category, transceiver limits

   * - **Optimization Tactics**
     - Edge CDNs, TLS 1.3 0-RTT, connection pooling
     - Asynchronous I/O, horizontal scaling, caching
     - Link aggregation (LACP), fiber upgrades, compression

---

Diagnostics and Verification
----------------------------

1. Measuring HTTP Latency Breakdown with curl
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``curl`` with format variables to isolate DNS, TCP handshake, TLS
negotiation, server processing (TTFB), and transfer duration:

.. code-block:: console

   $ curl -w "@curl-format.txt" -o /dev/null -s https://api.example.com/health

Create the format definition file:

.. code-block:: text

   time_namelookup:  %{time_namelookup}s\n
   time_connect:     %{time_connect}s\n
   time_appconnect:  %{time_appconnect}s\n
   time_pretransfer: %{time_pretransfer}s\n
   time_starttransfer: %{time_starttransfer}s\n
   ----------\n
   time_total:       %{time_total}s\n

* If ``time_namelookup`` is high: DNS resolver latency is the bottleneck.
* If ``time_connect`` minus ``time_namelookup`` is high: Network RTT or routing
  distance is high.
* If ``time_starttransfer`` (Time to First Byte, TTFB) minus ``time_pretransfer``
  is high: Server application processing or database execution is slow.

2. Measuring Raw Network Bandwidth and Throughput with iperf3
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Run an ``iperf3`` server on target machine:

.. code-block:: console

   iperf3 -s

Initiate a 10-second client benchmark with 4 parallel streams:

.. code-block:: console

   iperf3 -c 192.0.2.10 -P 4 -t 10

Verify the reported bitrate:

.. code-block:: text

   [SUM]   0.00-10.00  sec  1.12 GBytes   962 Mbits/sec                  sender
   [SUM]   0.00-10.00  sec  1.11 GBytes   954 Mbits/sec                  receiver

3. Measuring HTTP Request Throughput and Latency Distribution with wrk
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Benchmarking an API endpoint with 8 worker threads and 100 concurrent connections
over 30 seconds:

.. code-block:: console

   wrk -t8 -c100 -d30s --latency https://api.example.com/v1/items

Sample output:

.. code-block:: text

   Running 30s test @ https://api.example.com/v1/items
     8 threads and 100 connections
     Thread Stats   Avg      Stdev     Max   +/- Stdev
       Latency    21.45ms    8.12ms  142.10ms   88.40%
       Req/Sec   582.14     74.20    750.00     71.20%
     Latency Distribution
        50%   19.82ms
        75%   24.10ms
        90%   31.50ms
        99%   58.20ms
     139412 requests in 30.05s, 42.15MB read
   Requests/sec:   4639.33
   Transfer/sec:      1.40MB

---

Optimization Playbook
---------------------

High Latency, Underutilized Bandwidth
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Root Cause:** Geographical distance or excessive round trips during
  handshakes.
* **Remediation:**

  1. Terminate TLS closer to users with a :doc:`Content Delivery Network (CDN) <cdn>`
     or Anycast routing.
  2. Use HTTP/2 or HTTP/3 to multiplex requests over a single connection,
     eliminating head-of-line blocking and repeated handshakes.
  3. Enable TCP Fast Open (RFC 7413) and TLS 1.3 0-RTT session resumption.

High Bandwidth, Saturated Server Throughput
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Root Cause:** Application CPU exhaustion, thread pool saturation, or
  synchronous blocking on external services.
* **Remediation:**

  1. Distribute traffic across stateless backend nodes using a :doc:`load balancer <load_balancing>`.
  2. Introduce caching with Redis or Memcached for frequently requested data; see
     :doc:`Caching Strategies <../system_analysis_and_design/caching>`.
  3. Migrate blocking endpoints to asynchronous worker queues; see
     :doc:`Event-Driven Systems <../system_analysis_and_design/event_driven_systems>`.

Saturated Bandwidth with Elevated Packet Loss
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Root Cause:** Transfer volume exceeds link capacity, triggering buffer drops.
* **Remediation:**

  1. Enable Brotli or Gzip compression on HTTP responses to minimize payload
     size.
  2. Adopt efficient binary serialization (e.g., Protocol Buffers, FlatBuffers)
     in place of verbose JSON payloads for internal RPC calls.
  3. Enforce strict API pagination limits (:doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`).

---

Related Topics
--------------

- :doc:`tcp_ip` — TCP/IP protocol suite, packet encapsulation, and segmentation.
- :doc:`ports` — Network ports, sockets, and connection 5-tuples.
- :doc:`ping_vs_curl` — Diagnostic comparison between ICMP reachability and Layer 7 HTTP health.
- :doc:`load_balancing` — Distributing traffic across server pools to scale throughput.
- :doc:`cdn` — Reducing latency by caching static and dynamic content at the network edge.
- :ref:`system-design-capacity-planning` — Sizing throughput, storage, and latency targets in system architecture.
