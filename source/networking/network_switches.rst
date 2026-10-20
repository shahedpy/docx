.. _network-switches:

Types of Network Switches and Architecture
==========================================

.. figure:: assets/network-switch-types.svg
   :alt: Visual comparison of 5 network switch types: unmanaged switches for plug-and-play local networks, smart web-managed switches for SMBs, fully managed enterprise switches with CLI control, Power over Ethernet (PoE) switches powering endpoint devices, and Layer 3 multilayer switches for line-rate inter-VLAN routing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Network switches connect devices within a LAN; models vary by configurability, power delivery, and Layer 3 routing capability.

Overview
--------

A **network switch** is a foundational hardware device that connects endpoints—such
as workstations, servers, network printers, access points, and surveillance
cameras—within a Local Area Network (LAN). Unlike a legacy hub that blindly
broadcasts incoming frames to every port, a switch operates intelligently by
inspecting the destination **Media Access Control (MAC) address** of incoming
Layer 2 Ethernet frames and forwarding them only to the specific physical port
connected to the target device.

Key Switching Characteristics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Microsegmentation**: Every individual switch port constitutes its own
  independent **collision domain**, eliminating packet collisions that occurred on
  shared bus hubs.
* **MAC Address Table (CAM Table)**: The switch automatically learns which MAC
  addresses reside on which ports by inspecting the source MAC address of incoming
  traffic, storing them in Content-Addressable Memory (CAM).
* **Broadcast Domains**: By default, all ports on a standard switch belong to the
  same broadcast domain. Network engineers partition broadcast domains by
  configuring **Virtual LANs (VLANs)**.

The Five Primary Types of Switches
----------------------------------

1. Unmanaged Switches
~~~~~~~~~~~~~~~~~~~~~

An **unmanaged switch** is a plug-and-play device designed to expand port
capacity without any user configuration. It functions purely in hardware with
factory-default switching logic.

* **Configuration**: None. It has no IP address, no web interface, and no
  console port.
* **Functionality**: Automatically negotiates port speed (10/100/1000 Mbps) and
  duplex (half/full). Forwards frames based on learned MAC addresses.
* **Strengths**: Low cost, zero setup time, simple operation.
* **Limitations**: No traffic prioritization (QoS), no VLAN segmentation, no
  monitoring, and no remote management.
* **Typical Deployment**: Home networks, small home offices (SOHO), conference
  room desks, and simple bench-testing environments.

2. Managed Switches
~~~~~~~~~~~~~~~~~~~

A **fully managed switch** provides complete administrative control, deep
monitoring, and advanced security features. It is the backbone of enterprise,
datacenter, and campus networks.

* **Configuration & Interfaces**: Managed via Command Line Interface (CLI) over
  **SSHv2** or serial console, SNMP network management systems, REST APIs, or
  secure HTTPS web portals.
* **Advanced Features**:

  * **VLANs & 802.1Q Trunking**: Segregates users, departments, and guest networks
    into isolated broadcast domains.
  * **Spanning Tree Protocol (STP / RSTP / MSTP)**: Prevents dangerous switching
    loops while maintaining redundant physical uplinks.
  * **Quality of Service (QoS)**: Prioritizes latency-sensitive traffic (VoIP,
    video conferencing) over bulk downloads.
  * **Port Security & 802.1X**: Restricts access by allowable MAC addresses or
    requires enterprise RADIUS/TACACS+ authentication before admitting a device.
  * **Port Mirroring (SPAN)**: Copies packet traffic from selected ports to an
    analyzer or intrusion detection system (IDS).
  * **Link Aggregation (LACP / EtherChannel)**: Bundles multiple physical ports
    into one logical link for increased throughput and fault tolerance.

* **Typical Deployment**: Enterprise headquarters, hospital networks, university
  campuses, and cloud datacenter racks.

3. Smart (Web-Managed) Switches
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **smart switch** (often called a web-managed or "smart-managed" switch) occupies
the middle tier between unmanaged and fully managed hardware. It provides essential
management capabilities through a browser-based graphic interface without the cost
or complexity of an enterprise CLI.

* **Configuration**: Accessible through a local web browser GUI using an assigned
  management IP address.
* **Feature Scope**: Supports foundational Layer 2 features, including basic
  802.1Q VLANs, port bandwidth limits, simple QoS prioritization, and basic
  loop detection.
* **Strengths**: Affordable, user-friendly administration, sufficient control for
  small networks without dedicated network engineers.
* **Limitations**: Lacks full CLI automation, advanced dynamic routing, complex
  security policies, and detailed SNMP traps.
* **Typical Deployment**: Small-to-medium businesses (SMBs), retail stores,
  medical clinics, and branch branch offices.

4. Power over Ethernet (PoE) Switches
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **PoE switch** delivers both high-speed data and direct current (DC) electrical
power over standard twisted-pair Ethernet cables (Cat5e, Cat6, Cat6a). This
eliminates the requirement to install dedicated AC electrical outlets near
networked endpoints.

.. list-table:: Power over Ethernet (PoE) Standards
   :header-rows: 1
   :widths: 22 18 20 40

   * - Standard
     - Name
     - Max Port Power
     - Common Powered Devices
   * - **IEEE 802.3af**
     - Type 1 (PoE)
     - 15.4 W
     - Basic VoIP phones, static IP cameras, sensors
   * - **IEEE 802.3at**
     - Type 2 (PoE+)
     - 30 W
     - Pan-Tilt-Zoom (PTZ) cameras, dual-band Wi-Fi 6 APs, video phones
   * - **IEEE 802.3bt**
     - Type 3 (4PPoE)
     - 60 W
     - Wi-Fi 6E/7 APs, video conferencing displays, PTZ heaters
   * - **IEEE 802.3bt**
     - Type 4 (PoE++)
     - 90 W – 100 W
     - Smart LED lighting, digital signage, thin clients, small IoT switches

* **Power Budget**: When choosing a PoE switch, ensure the aggregate wattage
  consumed by all connected devices does not exceed the switch's total power
  budget (e.g., a 24-port PoE switch with a 370W total power supply).
* **Typical Deployment**: Modern office VoIP telephone systems, smart security
  camera networks, ceiling-mounted enterprise Wi-Fi access points, and building
  automation.

5. Layer 3 (Multilayer) Switches
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While traditional switches operate exclusively at Layer 2 (Data Link layer), a
**Layer 3 switch** integrates routing capabilities, operating at both Layer 2 and
Layer 3 (Network layer).

* **Hardware-Based Wire-Speed Routing**: Unlike conventional routers that use
  software-based routing engines, Layer 3 switches perform IP packet routing using
  specialized **Application-Specific Integrated Circuits (ASICs)**, achieving
  gigabit or multi-gigabit forwarding speeds with minimal latency.
* **Inter-VLAN Routing**: Routes traffic between different subnets and VLANs
  locally within the switch via **Switched Virtual Interfaces (SVIs)** without
  sending packets through an external router ("router-on-a-stick").
* **Routing Protocols**: Supports static routes and dynamic enterprise routing
  protocols such as OSPF and EIGRP.
* **Routed Ports**: Individual physical ports can be configured as pure Layer 3
  routed interfaces (using the Cisco IOS command ``no switchport``) rather than
  standard switched switchports.
* **Typical Deployment**: Enterprise core and distribution layers, collapsed
  core architectures, and high-density datacenter server fabrics.

Switch Comparison Matrix
------------------------

.. list-table::
   :header-rows: 1
   :widths: 18 16 16 16 16 18

   * - Feature
     - Unmanaged
     - Smart (Web)
     - Managed (L2)
     - PoE Switch
     - Layer 3 Switch
   * - **Primary Layer**
     - Layer 2
     - Layer 2
     - Layer 2
     - Layer 2 (or L3)
     - **Layer 2 + Layer 3**
   * - **Management**
     - None
     - Web GUI
     - CLI / SSH / SNMP
     - Web or CLI
     - Full CLI / API
   * - **VLAN Support**
     - No
     - Basic
     - Advanced 802.1Q
     - Depends on model
     - Advanced + SVIs
   * - **IP Routing**
     - No
     - No
     - No
     - Model-dependent
     - **Yes (Line-rate)**
   * - **Power Delivery**
     - No
     - Optional
     - Optional
     - **Yes (802.3af/at/bt)**
     - Optional
   * - **Relative Cost**
     - Lowest
     - Moderate
     - High
     - Moderate to High
     - Highest

Switch Selection Guidelines
---------------------------

When planning or provisioning network switches, evaluate:

1. **Port Density & Form Factor**: Calculate required ports (8, 16, 24, or 48
   ports) plus 20–30% capacity for future growth. Consider 1U rackmount vs.
   fanless desktop models.
2. **Uplink Speeds**: Ensure backbone uplink ports match downstream traffic (e.g.,
   1 Gbps access ports with 10 Gbps SFP+ uplinks to distribution or core
   switches).
3. **Power Budget**: If powering IP cameras, phones, or Wi-Fi APs, verify the
   required PoE standard (802.3af, at, or bt) and aggregate wattage.
4. **Network Segmentation**: If separating guest traffic, accounting, and servers
   is required, select at least a Smart or Managed switch supporting 802.1Q VLANs.
5. **Inter-VLAN Performance**: If significant traffic traverses between subnets,
   deploy a Layer 3 switch to prevent saturation of upstream firewall or router
   links.

Common Verification Commands
----------------------------

On managed switches (such as Cisco IOS or compatible enterprise platforms), use
these commands to verify switching state:

* **Inspect MAC Address Learning (CAM Table)**:

  .. code-block:: text

     Switch# show mac address-table
     Vlan    Mac Address       Type        Ports
     ----    -----------       --------    -----
       10    0014.2201.2345    DYNAMIC     Gi0/1
       20    0018.ba44.9812    DYNAMIC     Gi0/2

* **Verify VLAN Allocations**:

  .. code-block:: text

     Switch# show vlan brief

* **Verify Power over Ethernet Delivery**:

  .. code-block:: text

     Switch# show power inline
     Available: 370.0(w)  Used: 45.4(w)  Remaining: 324.6(w)
     Interface Admin  Oper       Power(Watts) Device              Class
     --------- ------ ---------- ------------ ------------------- -----
     Gi0/1     auto   on         15.4         IP Phone 8841       3
     Gi0/2     auto   on         30.0         AIR-AP3802I         4

* **Verify Layer 3 Switched Virtual Interfaces (SVIs)**:

  .. code-block:: text

     Switch# show ip interface brief
     Interface              IP-Address      OK? Method Status                Protocol
     Vlan10                 10.10.10.1      YES manual up                    up
     Vlan20                 10.10.20.1      YES manual up                    up

Related Topics
--------------

* :doc:`OSI Model <osi_model>`
* :doc:`IP Addressing and Subnetting <ip>`
* :doc:`TCP/IP Protocol Suite and Data Transmission <tcp_ip>`
* :doc:`Networking Quick Reference <quick_reference>`
* :doc:`Secure Shell (SSH) and Network Device Management <ssh>`
* :doc:`MikroTik RouterOS Basics <mikrotik>`
* :doc:`Network Automation and a Python Lab <network_automation>`
