.. _network-types:

Network Types by Geographic Scope
==================================

.. figure:: assets/network-types-and-geographic-scope.svg
   :alt: Architectural classification of computer networks by geographic reach, from Personal Area Networks (PAN) and Local Area Networks (LAN) to Campus (CAN), Metropolitan (MAN), Wide Area Networks (WAN), and submarine SONET optical carrier backbones.
   :align: center
   :width: 100%
   :class: topic-infographic

   Networks scale geographically from personal body-area devices to global intercontinental submarine optical backbones.

Computer Network Definition and Purpose
---------------------------------------

A **computer network** is formed when two or more computing devices (such as
servers, workstations, laptops, smartphones, routers, and switches) are
interconnected through physical communication channels (copper Ethernet cables,
fiber-optic strands) or wireless transmission media (Wi-Fi, Bluetooth, cellular
radio) to exchange data and share hardware, software, and data resources.

A network enables organizations and individuals to:

* **Facilitate Inter-Device Communication**: Allow distributed devices,
  applications, and microservices to exchange messages, stream real-time media,
  and invoke remote APIs seamlessly.
* **Share High-Value Hardware and Peripherals**: Consolidate expensive hardware
  resources across hundreds of users on the local network—including high-speed
  network printers, multi-function document scanners, and Network-Attached Storage
  (NAS) systems.
* **Centralize Data and Service Hosting**: Host databases, application servers,
  authentication directories (LDAP/Active Directory), and media streaming
  services centrally rather than duplicating storage on every endpoint.
* **Form the Global Internet**: The Internet represents the largest network in
  existence—a global *"network of networks"* interconnecting millions of public,
  private, academic, and governmental networks across the planet.

Network Classifications by Geographic Scope
-------------------------------------------

Networks are traditionally categorized by their geographic reach. These classifications
describe approximate physical scale; they do not prescribe a specific transmission
speed, physical topology, protocol standard, or organizational ownership boundary.

.. list-table:: Network Types by Typical Reach and Technology
   :header-rows: 1
   :widths: 14 26 60

   * - Network Type
     - Typical Reach
     - Characteristics & Real-World Examples
   * - **PAN** — Personal Area Network
     - ~1 to 10 meters (Personal workspace)
     - Interconnects personal computing devices centered around an individual.
       Commonly uses short-range wireless protocols such as Bluetooth, BLE, Zigbee,
       or USB cables. Examples include a smartphone paired with wireless earbuds,
       a smartwatch, or a wireless mouse and keyboard.
   * - **LAN** — Local Area Network
     - ~10 to 100 meters (Single building/residence)
     - Interconnects workstations, printers, and smart TVs within a limited area
       such as a home, school computer laboratory, office floor, or small business.
       Primarily uses high-speed copper twisted-pair Ethernet (Cat6/Cat6a) and
       wireless Wi-Fi (IEEE 802.11ax/be).
   * - **CAN** — Campus Area Network
     - ~1 to 5 kilometers (Contiguous property)
     - Interconnects multiple localized building LANs across a contiguous geographic
       site, such as a university campus, corporate headquarters, hospital complex,
       or military installation. Commonly relies on private multi-strand optical
       fiber rings managed by a single organization.
   * - **MAN** — Metropolitan Area Network
     - ~5 to 50 kilometers (City or municipal area)
     - Spans an entire city, municipality, or regional metropolitan area. Typically
       links an enterprise's dispersed branch offices, government facilities, or
       data centers using high-bandwidth Metro Ethernet, dark fiber, or regional
       cable television networks.
   * - **WAN** — Wide Area Network
     - Regional, national, to global (> 50 km)
     - Connects networks across large geographic areas, across countries, and
       between continents. WANs use long-distance telecommunications links,
       point-to-point leased lines, multiprotocol label switching (MPLS), satellite
       links, and public internet transit.
   * - **SONET / SDH** — Optical Transport Network
     - Continental to trans-oceanic (Submarine backbones)
     - **SONET** (Synchronous Optical Network, ANSI standard) and **SDH**
       (Synchronous Digital Hierarchy, ITU-T standard) are specialized optical
       carrier transmission technologies. They deliver high-capacity, timing-synchronized
       data pipelines across long-haul carrier rings and undersea submarine optical
       fiber cables that carry over 99% of international internet traffic.

The rough progression from smaller to larger scope is **PAN → LAN → CAN → MAN → WAN**.
It is an educational taxonomy rather than a set of rigid physical thresholds.

.. note::

   In automotive and industrial automation engineering, the acronym **CAN**
   commonly refers to the **Controller Area Network** bus protocol (used for
   in-vehicle sensor and electronic control unit communication) rather than a
   Campus Area Network.

Relationships Between Network Scopes
------------------------------------

Modern enterprise architectures seamlessly blend these geographic tiers:

1. A remote employee pairs wireless headphones to their laptop via a **PAN**.
2. The laptop transmits data across the home or branch office **LAN** over Wi-Fi
   to a local switch and default gateway router.
3. The branch router routes corporate traffic across a regional **MAN** or private
   **WAN** directly to headquarters.
4. If accessing global cloud services or foreign offices, packets travel across
   upstream Tier 1 internet service providers and undersea **SONET / submarine optical
   fiber cables** to reach the destination continent.

These scope labels classify geographic reach. They do not dictate whether a network
is wired or wireless, public or private, or how traffic is logically segmented. For
example, a **Virtual Local Area Network (VLAN)** partitions one physical switch into
isolated broadcast domains; it is a logical Layer 2 segmentation technique, not a
distinct geographic network type.

On a home router, the LAN-facing interfaces serve local devices and the
WAN-facing interface leads toward the provider. A laptop can still reach
a printer on the same LAN when the provider link is down. See
:ref:`ipv4-default-gateway` for the difference between local and routed delivery.

Related Topics
--------------

* :doc:`Network Components and Infrastructure Devices <network_components>`
* :doc:`Internet Request Lifecycle <how_the_internet_works>`
* :doc:`IP Addressing and Routing <ip>`
* :doc:`Network Switch Types <network_switches>`
* :doc:`Essential Network Troubleshooting Tools <network_troubleshooting_tools>`
