Network Types by Geographic Scope
==================================

A computer network connects two or more devices so they can exchange data and
share resources or services. Networks are often grouped by the geographic area
they cover. These labels describe approximate scope; they do not prescribe a
particular speed, topology, technology, or owner. Boundaries vary between
organizations and providers.

Common Area Network Types
-------------------------

.. list-table:: Network types by typical reach
   :header-rows: 1
   :widths: 12 28 60

   * - Type
     - Typical reach
     - Example
   * - **PAN** — Personal Area Network
     - A person and nearby personal devices.
     - A phone connected to wireless earbuds or a watch over Bluetooth.
   * - **LAN** — Local Area Network
     - A home, office, building, or other limited site.
     - Computers and printers connected by Ethernet or Wi-Fi in a school lab.
   * - **CAN** — Campus Area Network
     - Multiple buildings within a campus or organization site.
     - A university linking the networks in its library, offices, and classrooms.
   * - **MAN** — Metropolitan Area Network
     - A city or metropolitan region.
     - A service connecting an organization's offices across one city.
   * - **WAN** — Wide Area Network
     - Large regions, countries, or continents.
     - A company connecting branch networks across countries. The Internet is a
       global network of networks and is often used as a WAN-scale example; it
       is not one organization's private WAN.

The rough progression from smaller to larger scope is **PAN → LAN → CAN → MAN
→ WAN**. It is a useful learning guide, not a set of strict size thresholds.
The meaning of **CAN** here is *Campus Area Network*; in vehicle and industrial
contexts, CAN commonly means *Controller Area Network* instead.

.. legacy-anchor:: how-the-scopes-fit-together

Relationships Between Network Scopes
------------------------------------

One environment can contain several of these scopes. Personal devices may form
a PAN, connect through a home LAN, and reach a company's WAN over the Internet.
A campus can connect several building LANs as a CAN, while a provider can link
sites across a city or country using MAN or WAN services.

These labels classify geographic reach. They do not tell you whether a network
is wired or wireless, public or private, or how it is divided logically. For
example, a VLAN separates traffic within a local switching environment; it is
not another geographic area type.

Related Topics
--------------

- :doc:`Internet Request Lifecycle <how_the_internet_works>`
- :doc:`IP Addressing and Routing <ip>`
- :doc:`Network Switch Types <network_switches>`
